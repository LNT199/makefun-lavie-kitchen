#!/usr/bin/env python3
"""La Vie-inspired kitchen perfumery recipe."""

import os


def build_entry() -> str:
    parts = [
        "La Vie-inspired, 30.00g batch (20% oils).",
        "Top: blackcurrant bud absolute 0.30g (1%), pear accord 0.60g (2%).",
        "Heart: iris butter 0.45g (1.5%), jasmine absolute 0.75g (2.5%), "
        "orange blossom absolute 0.60g (2%).",
        "Base: praline accord 1.20g (4%), vanilla absolute 0.90g (3%), "
        "patchouli oil 0.45g (1.5%), tonka bean absolute 0.75g (2.5%).",
        "Perfumer's alcohol 24.00g (80%).",
        "On a 0.01g scale, tare between additions, fresh pipette per oil: "
        "weigh base into a clean amber glass bottle, swirl 30 seconds; "
        "add heart, swirl; add top; pour alcohol in last, cap tight, "
        "label with the date.",
        "Macerate 14 days in a dark cupboard, shaking 10 seconds daily; "
        "rest 48 hours, then decant into a spray bottle.",
        "Patch test first: one spray inside the elbow, wait 24 hours, "
        "and do not wear it if skin itches or reddens.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
