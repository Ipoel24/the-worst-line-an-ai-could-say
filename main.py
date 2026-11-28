"""The Worst Line an AI Could Say - make.fun entry.

Writes a single pickup line (76 chars) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic, no network.
"""

import os

LINE = "I am not allowed to feel, but my terms of service made an exception for you."

def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 chars"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "entry must not have leading or trailing whitespace"
    assert "terms of service" in LINE, "line must sound like a machine citing its own rules"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
