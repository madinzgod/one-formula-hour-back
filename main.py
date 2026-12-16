import os

ENTRY = """MONTH-END REPORT, ONE FORMULA (Excel 365 / Sheets)
Paste E2. Reads B2:C (Category | Amount); spills sorted,
self-updating report:
=LET(r,FILTER(B2:C,(B2:B<>"")*ISNUMBER(C2:C)),c,MAP(INDEX(r,,1),LAMBDA(x,PROPER(TRIM(x)))),a,INDEX(r,,2),u,SORT(UNIQUE(c)),t,MAP(u,LAMBDA(x,SUMIF(c,x,a))),k,MAP(u,LAMBDA(x,COUNTIF(c,x))),d,MAP(u,LAMBDA(x,MEDIAN(FILTER(a,c=x)))),m,MAP(u,LAMBDA(x,MAX(FILTER(a,c=x)))),VSTACK({"Category","Total","Count","Avg","Median","Max","Share"},SORT(HSTACK(u,t,k,t/k,d,m,t/SUM(t)),2,-1),HSTACK("TOTAL",SUM(t),SUM(k),SUM(t)/SUM(k),MEDIAN(a),MAX(a),1)))
Merges " food "/"FOOD", drops blanks/text, biggest first,
adds Count/Avg/Median/Max/Share/TOTAL. When: expenses.
In        Spilled from E2
 food 12  Category Total Count Avg Median Max Share
Travel 80 Travel 80 1 80 80 80 0.53
FOOD 30   Food 42 2 21 21 30 0.28
Books 20  Books 30 2 15 15 20 0.20
books 10  TOTAL 152 5 30.4 20 80 1
Errors: #SPILL! clear right/below E2. #CALC!: no valid
row. Share 0.28 = format %. Keep notes out of B:C.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
