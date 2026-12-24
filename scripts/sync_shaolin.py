#!/usr/bin/env python3
"""Đồng bộ dữ liệu Thiếu Lâm từ cây đã giải nén; không thay luật Lua.

python3 scripts/sync_shaolin.py CLIENT_SHXT SERVER_60 --output data --check
--check chỉ kiểm tra/lập danh sách. Bỏ --check để bổ sung file còn thiếu.
File đích đã có luôn được giữ nguyên (bản dịch/bản vá do task khác quản lý).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import tempfile

from sync_thuy_yen import BOM, SyncError, find

MANIFEST = Path(__file__).with_name("shaolin_data_manifest.json")
INCLUDE = re.compile(r'''(?im)^\s*Include\s*\(\s*["']([^"']+)["']''')


def check_worldset(raw: bytes, ids: list[int]) -> list[int]:
    counts = re.findall(rb"(?mi)^Count\s*=\s*(\d+)\s*$", raw)
    entries = [(int(k), int(v)) for k, v in re.findall(rb"(?mi)^World(\d+)\s*=\s*(\d+)\s*$", raw)]
    if len(counts) != 1 or sorted(k for k, _ in entries) != list(range(int(counts[0]))):
        raise SyncError("WorldSet: Count/index không khớp hoặc trùng index")
    for mid in ids:
        if sum(v == mid for _, v in entries) > 1:
            raise SyncError(f"WorldSet: map {mid} trùng")
    return [mid for mid in ids if not any(v == mid for _, v in entries)]


def register_worlds(raw: bytes, ids: list[int]) -> bytes:
    missing = check_worldset(raw, ids)
    if not missing:
        return raw
    entries = list(re.finditer(rb"(?mi)^World\d+\s*=[^\r\n]*", raw))
    if not entries:
        raise SyncError("WorldSet rỗng: cần cấu hình runtime cơ bản trước")
    count = len(entries)
    eol = b"\r\n" if b"\r\n" in raw else b"\n"
    extra = b"".join(eol + f"World{count+i:02}={mid}".encode() for i, mid in enumerate(missing))
    end = entries[-1].end()
    result = raw[:end] + extra + raw[end:]
    return re.sub(rb"(?mi)^Count\s*=\s*\d+", f"Count={count+len(missing)}".encode(), result, count=1)


def safe(root: Path, rel: str) -> Path:
    parts = PurePosixPath(rel).parts
    if not parts or rel.startswith("/") or ".." in parts or "\\" in rel:
        raise SyncError(f"Đường dẫn không hợp lệ: {rel}")
    path = find(root, rel) or root.joinpath(*parts)
    if not path.resolve().is_relative_to(root.resolve()):
        raise SyncError(f"Đường dẫn thoát khỏi thư mục: {rel}")
    return path


def script_bytes(raw: bytes) -> bytes:
    if not raw.removeprefix(BOM).strip():
        raise SyncError("Script rỗng")
    if b"\0" in raw:
        raise SyncError("Script có byte NUL")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = raw.decode("gbk")
        except UnicodeDecodeError as err:
            raise SyncError("Script không phải UTF-8/GBK hợp lệ") from err
    return BOM + text.encode("utf-8")


def validate_wor(raw: bytes) -> None:
    rect = re.search(rb"(?mi)^rect\s*=\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*$", raw)
    if not re.search(rb"(?mi)^\[MAIN\]\s*$", raw) or rect is None:
        raise SyncError(".wor thiếu MAIN/rect")
    left, top, right, bottom = map(int, rect.groups())
    if left > right or top > bottom:
        raise SyncError(".wor có rect đảo ngược")


def plan(client: Path, server: Path, output: Path, manifest: dict) -> tuple[dict, dict]:
    """Đọc/kiểm tra toàn bộ nguồn trước; không sửa bất kỳ file đích nào."""
    writes: dict[Path, bytes] = {}
    report = {"files": [], "external_includes": [], "maps": list(manifest["maps"]), "client_only_maps": []}

    def add(rel: str, candidates: list[tuple[Path, str]], lua: bool = False) -> None:
        dest = safe(output, rel)
        if dest.is_file():
            raw = dest.read_bytes()
            if not raw:
                raise SyncError(f"File đích rỗng: {rel}")
            # Validate retained scripts as well, without rewriting translation/patches.
            if lua:
                script_bytes(raw)
            source = "giữ nguyên đích"
        else:
            chosen = next(((p, label) for p, label in candidates if p.is_file()), None)
            if chosen is None:
                raise SyncError(f"Thiếu nguồn: {rel}")
            src, source = chosen
            raw = src.read_bytes()
            if lua:
                raw = script_bytes(raw)
            if not raw:
                raise SyncError(f"Nguồn rỗng: {rel}")
            writes[dest] = raw
        report["files"].append({"path": rel, "source": source, "sha256": hashlib.sha256(raw).hexdigest()})
        if rel.lower().endswith(".wor"):
            validate_wor(raw)
        if lua:
            text = script_bytes(raw).decode("utf-8-sig")
            for ref in INCLUDE.findall(text):
                path = "/".join(p for p in ref.replace("\\", "/").split("/") if p)
                if path.lower() not in {p.lower() for p in manifest["scripts"]}:
                    report["external_includes"].append({"script": rel, "include": path})

    for rel in manifest["scripts"]:
        add("server/" + rel, [(safe(client, rel), "client SHXT"), (safe(server, rel), "server 6.0: client thiếu")], True)
    for mid, map_path in manifest["maps"].items():
        rel = "maps/" + map_path
        # .wor is beside the region directory, not inside it.
        for side in ("client", "server"):
            add(f"{side}/{rel}.wor", [(safe(client, rel + ".wor"), "client SHXT"), (safe(server, rel + ".wor"), "server 6.0: client thiếu")])
        for side, suffix, source in (("client", "_region_c.dat", client), ("server", "_region_s.dat", server)):
            directory = safe(source, rel)
            # Server region data is not present in the client tree in this edition.
            preferred = safe(client, rel) if side == "server" else directory
            files = {}
            for base in (directory, preferred):
                if base.is_dir():
                    for path in base.rglob("*"):
                        if path.is_file() and path.name.lower().endswith(suffix):
                            key = path.relative_to(base).as_posix().lower()
                            files[key] = path
            if not files and side == "server":
                # The existing loader accepts client geometry when a room has
                # no server region. Report that this does NOT supply NPC/traps.
                base = safe(client, rel)
                if base.is_dir():
                    files = {p.relative_to(base).as_posix().lower(): p for p in base.rglob("*") if p.is_file() and p.name.lower().endswith("_region_c.dat")}
                if files:
                    report["client_only_maps"].append(mid)
            if not files:
                raise SyncError(f"Map {mid}: thiếu vùng {suffix}")
            for name, path in sorted(files.items()):
                if path.is_symlink() or not path.resolve().is_relative_to(source.resolve()) and not path.resolve().is_relative_to(client.resolve()):
                    raise SyncError(f"Nguồn vùng không hợp lệ: {path}")
                label = "client SHXT" if path.resolve().is_relative_to(client.resolve()) else "server 6.0: client thiếu"
                add(f"{side}/{rel}/{name}", [(path, label)])
    # External files are required in the prepared runtime, never copied wholesale
    # from server (some references are explicitly post-SHXT).
    report["missing_includes"] = sorted({x["include"] for x in report["external_includes"] if not safe(output, "server/" + x["include"]).is_file()})
    return writes, report


def commit_files(writes: dict[Path, bytes], expected: dict[Path, bytes] | None = None) -> None:
    """Stage all bytes, then publish; rollback newly added files on any exception."""
    expected = expected or {}
    staged = []
    published = []
    try:
        for dest, content in writes.items():
            dest.parent.mkdir(parents=True, exist_ok=True)
            fd, name = tempfile.mkstemp(prefix=".shaolin-", dir=dest.parent)
            staged.append((Path(name), dest))
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
        for tmp, dest in staged:
            if dest in expected:
                if dest.read_bytes() != expected[dest]:
                    raise SyncError(f"File thay đổi sau khi kiểm tra: {dest}")
                os.replace(tmp, dest)
                published.append(dest)
                continue
            # Exclusive creation also protects edits made after planning.
            with dest.open("xb") as stream:
                published.append(dest)
                stream.write(tmp.read_bytes())
    except BaseException:
        for dest in reversed(published):
            if dest in expected:
                dest.write_bytes(expected[dest])
            else:
                dest.unlink()
        raise
    finally:
        for tmp, _ in staged:
            tmp.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", type=Path)
    parser.add_argument("server", type=Path)
    parser.add_argument("--output", type=Path, default=Path("data"))
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--report", type=Path, help="JSON provenance ngoài repo dữ liệu")
    args = parser.parse_args()
    try:
        if args.report and any(args.report.resolve().is_relative_to(root.resolve()) for root in (args.output, args.client, args.server)):
            raise SyncError("Báo cáo phải nằm ngoài cây dữ liệu nguồn/đích")
        manifest = json.loads(MANIFEST.read_text())
        registry = safe(args.output, "server/maps/worldset.ini")
        old_registry = registry.read_bytes()
        new_registry = register_worlds(old_registry, [int(mid) for mid in manifest["maps"]])
        writes, report = plan(args.client, args.server, args.output, manifest)
        report["register_maps"] = check_worldset(old_registry, [int(mid) for mid in manifest["maps"]])
        if old_registry != new_registry:
            writes[registry] = new_registry
        if args.report:
            args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        print(f"{len(report['files'])} file đã kiểm tra; {len(writes)} file cần bổ sung")
        if report["missing_includes"]:
            raise SyncError("Chưa có Include ngoài manifest: " + ", ".join(report["missing_includes"]))
        if not args.check:
            commit_files(writes, {registry: old_registry})
        return 0
    except (SyncError, OSError, ValueError) as err:
        print(f"LỖI: {err}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
