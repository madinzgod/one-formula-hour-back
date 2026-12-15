import os

ENTRY = """MONTH-END TOTALS WITHOUT A PIVOT (Google Sheets)

Paste in E2. Reads A2:C1001 (Date | Category | Amount), spills each
category once, sorted, with its total; new rows update it:

=LET(d,FILTER(A2:C1001,A2:A1001<>""),c,INDEX(d,,2),u,SORT(UNIQUE(c)),HSTACK(u,MAP(u,LAMBDA(x,SUMIF(c,x,INDEX(d,,3))))))

When to use: month-end expenses, sales by rep, stock by warehouse --
anywhere you rebuild category totals by hand every week.

Example input            Result spilled from E2
Date       Cat    Amt    Cat    Total
2026-12-01 Food   12     Food   42
2026-12-02 Travel 80     Travel 80
2026-12-09 Food   30

Error checklist:
- #REF!: something blocks the spill area right/below E2; clear it.
- Category splits in two: trailing spaces, "Food" vs "food" -- clean
  column B; UNIQUE treats them as different labels.
- Total too low: text amounts are skipped by SUMIF; reformat column C
  as numbers. A blank date drops its row via FILTER.
- Past row 1001 is ignored; widen all three ranges together.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
