"""Write the entry: one sentence proving its writer is human."""

from pathlib import Path

ENTRY = (
    "I failed the CAPTCHA twice, whispered sorry to the traffic light, "
    "then clicked every square containing even a rumor of a bicycle."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
