import argparse
import os
import sys

LINE = "One star: the chicken was dry, the smoke was the only thing with any depth, and the chef kept waving a towel at me like I was the problem."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as file:
        file.write(LINE + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the make.fun review entry.")
    parser.add_argument(
        "--output-dir",
        help="Directory for entry.txt (overrides MAKEFUN_OUTPUT_DIR).",
    )
    args = parser.parse_args(argv)

    output_dir = args.output_dir
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    try:
        write_entry(output_dir)
    except OSError as exc:
        print(
            f"error: could not write entry.txt in '{output_dir}': {exc}",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
