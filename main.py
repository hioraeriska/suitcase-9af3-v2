import os

LEDGER = "You sat on me to close 23 kilos of 'just in case,'"
ABANDONED = "then left me nine days by the door."
ACT = "I changed the lock."
MOLD = "The mold answers now."
CLOSE = "Knock."
LINE = " ".join([LEDGER, ABANDONED, ACT, MOLD, CLOSE])


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
