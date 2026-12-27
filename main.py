import os

LINE = "One star: the chicken was dry, the smoke was the only thing with any depth, and the chef kept waving a towel at me like I was the problem."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as file:
        file.write(LINE + "\n")


if __name__ == "__main__":
    main()
