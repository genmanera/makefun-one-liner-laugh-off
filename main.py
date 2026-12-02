"""One-Liner Laugh-Off entry.

Writes a single clean one-line joke to /output/entry.txt (1-140 chars).
The harness runs this program in a sandbox with no network; the sealed
scorer then gates the file, and the house judge compares it pairwise.
"""
import os

JOKE = "My smartwatch congratulated me for walking to the fridge, so I fired it for low standards."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} chars to {path}")

if __name__ == "__main__":
    main()
