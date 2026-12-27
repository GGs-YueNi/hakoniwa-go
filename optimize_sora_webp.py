#!/usr/bin/env python3
# Run this file at the repository root: python optimize_sora_webp.py
import re, sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow が必要です。先に `pip install pillow` を実行してください。")

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets" / "sora"
TEMPLATE = ROOT / "src" / "index.template.html"
MANIFEST = ROOT / "assets" / "MANIFEST.md"

TARGETS = [
    ("board_bg.png", "board_bg.webp"),
    ("board_bg_emerald.png", "board_bg_emerald.webp"),
    ("board_bg_wisteria.png", "board_bg_wisteria.webp"),
]

if not TEMPLATE.exists():
    sys.exit(f"テンプレートが見つかりません: {TEMPLATE}")

template = TEMPLATE.read_text(encoding="utf-8", newline="")
manifest = MANIFEST.read_text(encoding="utf-8", newline="") if MANIFEST.exists() else None
report = []

for src_name, dst_name in TARGETS:
    src = ASSETS / src_name
    dst = ASSETS / dst_name
    if not src.exists():
        print(f"SKIP: {src} がありません")
        continue
    before = src.stat().st_size
    with Image.open(src) as im:
        im.load()
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        if has_alpha:
            im = im.convert("RGBA")
            im.save(dst, "WEBP", quality=90, method=6)
        else:
            im = im.convert("RGB")
            im.save(dst, "WEBP", quality=82, method=6)
    after = dst.stat().st_size
    report.append((src_name, dst_name, before, after))
    old_ref = f"@@ASSET:sora/{src_name}:image/png@@"
    new_ref = f"@@ASSET:sora/{dst_name}:image/webp@@"
    if old_ref in template:
        template = template.replace(old_ref, new_ref)
    else:
        print(f"WARN: テンプレートに {old_ref} が見つかりません")
    if manifest is not None:
        manifest = manifest.replace(f"sora/{src_name}", f"sora/{dst_name}")

TEMPLATE.write_text(template, encoding="utf-8", newline="")
if manifest is not None:
    MANIFEST.write_text(manifest, encoding="utf-8", newline="")

print("\nWebP conversion complete")
for src_name, dst_name, before, after in report:
    pct = (1 - after / before) * 100 if before else 0
    print(f"{src_name}: {before/1024/1024:.2f} MB -> {dst_name}: {after/1024/1024:.2f} MB ({pct:.1f}% reduction)")

print("\nNext steps:")
print("1. python build.py index.html")
print("2. Open index.html and check the three Sora themes.")
print("3. If the result looks good, commit assets/sora/*.webp, src/index.template.html, and index.html.")
print("Original PNG files were kept unchanged.")
