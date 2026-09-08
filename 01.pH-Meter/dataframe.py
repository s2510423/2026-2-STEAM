import pandas
def excelToCsv(name: str):
    data = pandas.read_excel(f"{name}.xlsx", header=None)
    data.to_csv(f"{name}.csv", index=False, header=False, encoding='utf-8-sig')
def readCsv(name: str):
    data = pandas.read_csv(f"{name}.csv",header=None, names=["Volume","pH"])
    return data
def readExcel(name: str):
    excelToCsv(name)
    return readCsv(name)
    