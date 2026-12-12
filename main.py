"""Entry for make.fun competition u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.

Writes one real-life error-message line to /output/entry.txt (gate: 25 words).
"""
import os

LINE = "Error 404: motivation not found. The file exists, it is just in the folder labelled Monday, which nobody has opened since March."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text.split()) > 25:
        raise ValueError("entry line is over the 25-word gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
