"""Write one grandpa-style one-liner to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Meant to text 'see you at church Sunday,' but my phone sent "
    "'see you at the casino.' Your grandma already has her purse "
    "and her good shoes on. \u2014 Grandpa"
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
