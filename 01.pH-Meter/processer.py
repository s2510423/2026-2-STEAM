import pandas
import scipy.interpolate
import numpy

def mLtoMol(dataframe, MoleConcentration):
    df = dataframe.copy().astype(float)
    df['Volume'] = df['Volume'] * 1e-3 * MoleConcentration
    return df
def spline(raw):
    
    df = pandas.DataFrame(raw)
    df_grouped = df.groupby('pH', as_index=False).mean()
    dataframe = df_grouped.sort_values(by="pH")
    x=dataframe["pH"]
    y=dataframe["Volume"]
    return scipy.interpolate.UnivariateSpline(x,y,k=2,s=0)
def differentation(raw):
    return spline(raw).derivative(n=1)
def sample(data,func):
    df = mLtoMol(data,0.1)
    x_sp = numpy.linspace(data['pH'].min(), data['pH'].max(), 300)
    return pandas.DataFrame({'Volume':func(pandas.DataFrame(df))(x_sp), 'pH': x_sp})

    return pandas.DataFrame({})
