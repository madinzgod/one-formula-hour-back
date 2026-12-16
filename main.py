import os

ENTRY = """MONTH-END REPORT, ONE FORMULA (Excel 365 / Sheets)
Paste in E2. Reads B2:C (Category | Amount); spills sorted,
self-updating report:
=LET(r,FILTER(B2:C,(B2:B<>"")*ISNUMBER(C2:C)),c,MAP(INDEX(r,,1),LAMBDA(x,PROPER(TRIM(x)))),a,INDEX(r,,2),u,SORT(UNIQUE(c)),t,MAP(u,LAMBDA(x,SUMIF(c,x,a))),k,MAP(u,LAMBDA(x,COUNTIF(c,x))),d,MAP(u,LAMBDA(x,MEDIAN(FILTER(a,c=x)))),VSTACK({"Category","Total","Count","Avg","Median","Share"},HSTACK(u,t,k,t/k,d,t/SUM(t)),HSTACK("TOTAL",SUM(t),SUM(k),SUM(t)/SUM(k),MEDIAN(a),1)))
Merges " food "/"FOOD", drops blank categories/text amounts,
adds Count, Avg, Median, Share, TOTAL. When: expenses, sales.
Rows in   Spilled from E2
 food 12  Category Total Count Avg Median Share
Travel 80 Books 30 2 15 15 0.20
FOOD 30   Food 42 2 21 21 0.28
Books 20  Travel 80 1 80 80 0.53
books 10  TOTAL 152 5 30.4 20 1
Errors: #SPILL!/#REF! clear right of/below E2. #CALC!/
#N/A: no valid row. Share 0.28 = format as percent.
Whole columns, no row limit: keep notes out of B:C.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
