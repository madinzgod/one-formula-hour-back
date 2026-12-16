import os

ENTRY = """MONTH-END REPORT, ONE FORMULA (Excel/Sheets)
Paste E2; reads B2:C (Category|Amount):
=LET(r,FILTER(B2:C,(B2:B<>"")*ISNUMBER(C2:C)),c,MAP(INDEX(r,,1),LAMBDA(x,PROPER(TRIM(x)))),a,INDEX(r,,2),u,SORT(UNIQUE(c)),t,MAP(u,LAMBDA(x,SUMIF(c,x,a))),k,MAP(u,LAMBDA(x,COUNTIF(c,x))),d,MAP(u,LAMBDA(x,MEDIAN(FILTER(a,c=x)))),m,MAP(u,LAMBDA(x,MAX(FILTER(a,c=x)))),n,MAP(u,LAMBDA(x,MIN(FILTER(a,c=x)))),b,SORT(HSTACK(u,t,k,t/k,d,n,m,t/SUM(t)),2,-1),VSTACK({"Category","Total","Count","Avg","Median","Min","Max","Share","Cum"},HSTACK(b,SCAN(0,INDEX(b,,8),LAMBDA(p,x,p+x))),HSTACK("TOTAL",SUM(t),SUM(k),SUM(t)/SUM(k),MEDIAN(a),MIN(a),MAX(a),1,1)))
Merges " food "/"FOOD", drops blanks/text, biggest first;
Cum = Pareto reach. When: expenses, sales, stock.
In/out: Cat Total Count Avg Median Min Max Share Cum
 food 12 Travel 80 1 80 80 80 80 .53 .53
Travel 80 Food 42 2 21 21 12 30 .28 .80
FOOD 30 Books 30 2 15 15 10 20 .20 1
Books 20 TOTAL 152 5 30.4 20 10 80 1 1
books 10
Errors: #SPILL! clear E2 spill; #CALC! no valid row.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
