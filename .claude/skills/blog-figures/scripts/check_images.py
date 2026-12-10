"""Check a post's image folder before handing it over.

    python3 -I check_images.py <FIGURE_DIR>/<slug> [--hero hero.jpg]

Reports: inline figures without a phone sibling (<name>.mobile.<ext>), images at an unexpected
size, files over the size budget, and phone variants that are not 4:5. Exits 1 on any problem.
"""

import sys
from pathlib import Path

from PIL import Image

BUDGET = 500_000
WIDE = {(1600, 1000), (1600, 1400)}
PHONE = (1080, 1350)
HERO = (2400, 1050)


def main(argv):
    folder = Path(argv[1])
    hero = argv[argv.index("--hero") + 1] if "--hero" in argv else "hero"
    problems = []
    images = sorted(p for p in folder.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    for p in images:
        size = p.stat().st_size
        if size > BUDGET:
            problems.append(f"{p.name}: {size // 1024} KB, over {BUDGET // 1000} KB")
        dims = Image.open(p).size
        if ".mobile." in p.name:
            if dims != PHONE:
                problems.append(f"{p.name}: {dims[0]}x{dims[1]}, phone variants are {PHONE[0]}x{PHONE[1]}")
            continue
        if p.stem == Path(hero).stem:
            if dims != HERO:
                problems.append(f"{p.name}: hero is {dims[0]}x{dims[1]}, expected {HERO[0]}x{HERO[1]}")
            continue
        if dims not in WIDE:
            problems.append(f"{p.name}: {dims[0]}x{dims[1]}, wide figures are 1600x1000 or 1600x1400")
        sibling = p.with_name(f"{p.stem}.mobile{p.suffix}")
        if not sibling.exists():
            problems.append(f"{p.name}: no phone variant {sibling.name}")
    for line in problems:
        print(line)
    print(f"{len(images)} images, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
