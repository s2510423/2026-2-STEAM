import matplotlib.pyplot as plt
import numpy
import pandas
import os
def type_check(obj,obj_type):
    if not isinstance(obj,obj_type): raise TypeError(f'{obj} is required to be {obj_type}')

def plotter(data,color,title='',x_label='Solution pH',y_label='Hydrochloric Acid Input Amount (mol)',LineStyle='-',Marker=''):
    # Argument Check
    if not (data and color): 
        raise ValueError('from 01.pH-Meter/plotter.py plotter: not enough arguments')
    args = {
        'data' :   pandas.DataFrame,
        'color'     :   str,
        'title'     :   str,
        'LineStyle' :   str,
        'Marker'    :   str
    }
    for arg in args : 
        type_check(locals()[arg], args[arg])
    
    # Build Graph
    x = data[1]
    y = data[0]
    colors = {
        'black'     :   (0.0,0.0,0.0,1.0),
        'gray'      :   (0.0,0.0,0.0,0.5),
        'blue'      :   (0.0,0.0,1.0,1.0),
        'cyan'      :   (0.0,1.0,1.0,1.0),
    }
    plt.plot(x, y, color = colors[color], linestyle=LineStyle, marker=Marker)
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    if xticks == False:
        plt.xticks([])
    if yticks == False:
        plt.yticks([])

    plt.savefig(os.path.join("result",f"{title}.png"), dpi=300, bbox_inches='tight')
    plt.close()