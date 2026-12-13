# AI coworker one-liner entry.
# Greg does not exist. Finance, HR and payroll never got that memo,
# and somehow the org chart now reports to him.
import os
import stat

LINE = (
    "My AI coworker hallucinated Greg in Finance. HR onboarded Greg, "
    "payroll paid Greg, and Greg now manages us."
)
ENTRY_FILENAME = "entry.txt"
# Sealed gate: UTF-8 text, 1 to 120 characters. This line is 107.
MAX_CHARS = 120
assert 1 <= len(LINE) <= MAX_CHARS


def entry_path():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main():
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
