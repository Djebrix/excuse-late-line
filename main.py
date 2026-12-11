"""Write one line: the funniest excuse for being late.

Stdlib only, deterministic. Writes the line to
<ENTRY_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

LINE = "My cat sat on my car keys and refused to negotiate until 9:40."

def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
