import pandas
def excelToCsv(name: str):
    data = pandas.read_excel(f"{name}.xlsx", header=None)
    data.to_csv(f"{name}.csv", index=False, header=False, encoding='utf-8-sig')
def readCsv(name: str):
    meta = pandas.read_csv(f"{name}.csv",    nrows=1, header=None).iloc[0].tolist()
    meta = {
        "Solution"  : meta[0],
        "GraphTitle": meta[1]
    }
    data = pandas.read_csv(f"{name}.csv", skiprows=1, header=None, names=["Volume","pH"])
    return meta,data
def readExcel(name: str):
    excelToCsv(name)
    return readCsv(name)
    