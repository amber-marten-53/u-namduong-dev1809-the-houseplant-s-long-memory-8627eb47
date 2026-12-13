from pathlib import Path

LINE = (
    "I would have asked you for water, but you seemed busy, "
    "and the drooping was going so well."
)

assert 0 < len(LINE) <= 199, len(LINE)
assert LINE == LINE.strip() and "\n" not in LINE, "the note is one line"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
print(LINE)
