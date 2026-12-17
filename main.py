import os
import pathlib

LINE = (
    "In my defence, I held his head all night and not once did he say "
    "'wake me at seven' - he said 'five more minutes' forty-one times."
)


def main() -> None:
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
