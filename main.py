"""Write the one-line oversleeping excuse for the make.fun judge."""

import os

ENTRY = (
    "Rosa, 89, re-weds her late husband's photo through the wall "
    "at 5:10; I'm her witness — rising sounds like an objection."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
