from sample import *
import openpyxl as op


def books():
    for n in z.namelist():
        if not n.endswith("xlsx"):
            continue
        b = op.load_workbook(io.BytesIO(z.read(n)), read_only=True, data_only=True)
        rows = [list(row) for row in b.active.values]
        yield n, [[v if v != None else "" for v in row] for row in rows]


if __name__ == "__main__":
    for n, rows in books():
        print(n)
        for i, r in enumerate(rows):
            if 7 <= i <= 16 or (i > 16 and any(str(v).strip() for v in r[9:])):
                print(i + 1, ",".join(map(str, r)).rstrip(","))
