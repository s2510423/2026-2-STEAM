import pandas
import scipy.interpolate
import numpy

def mLtoMol(dataframe, MoleConcentration):
    df = dataframe.copy()
    df[1] = df[1] * 1e-3 * MoleConcentration
    return df
def spline(raw):
    dataframe = raw.sort_values(by=1)
    x=dataframe[1]
    y=dataframe[0]
    return scipy.interpolate.UnivariateSpline(x,y,k=3,s=0)
def differentation(raw):
    return spline(raw).derivative(n=1)
def sample(data,func):
    x_sp = numpy.linspace(data[1].min(), data[1].max(), 300)
    y_sp = func(x_sp)
    return pandas.DataFrame({
        0: y_sp,
        1: x_sp
        })
