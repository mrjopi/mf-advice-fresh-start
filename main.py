import os

# make.fun entry: one line of advice for someone starting over.
# Gate: /output/entry.txt must be UTF-8 text of 1-120 characters.
ENTRY = "At 7 a.m. I emptied one drawer, made one call, told one true thing \u2014 and the day I dreaded finally let me in."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
