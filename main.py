import os, sys
# Revision: warning label kept to one sentence inside the length gate.
ENTRY = 'WARNING: This human runs on 4% battery, dismisses every low-power alert, then blames the nearest machine when it shuts down mid-sentence — do not shake, feed, or ask it to decide anything.'
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
