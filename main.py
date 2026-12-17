import os

ALERT = "Rollback needs rollback"
REASON = (
    "We shipped the fix for the fix at 16:58 Friday; support is now "
    "apologizing to people who were fine an hour ago."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = ALERT + "\n" + REASON + "\n"
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(target, 0o644)
    print(entry, end="")


if __name__ == "__main__":
    main()
