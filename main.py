"""One Line: The Funniest Excuse for Being Late to Work entry."""
from pathlib import Path

LINE = (
    "My train was on time, my alarm was on time, and I was the only "
    "component running an unpatched version of morning."
)


def main() -> int:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
