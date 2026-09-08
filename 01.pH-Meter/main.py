import dataframe
import processer
import plotter
experiments = [
    {"Solution": "H2O"   , "Reagent": "HCl" },
    {"Solution": "H2O"   , "Reagent": "NaOH"},
    {"Solution": "Lotion", "Reagent": "HCl" },
    {"Solution": "Lotion", "Reagent": "NaOH"}
]
for i in experiments:
    i["Data"] = dataframe.readExcel(f'{i["Solution"]}-{i["Reagent"]}')
    i["Derivation"] = processer.sample(i["Data"], processer.differentation)
    plotter.plotter(i["Derivation"],"blue",i["Solution"],i["Reagent"])

