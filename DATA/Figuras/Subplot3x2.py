# -*- coding: utf-8 -*-
"""
Created on Fri Nov 16 11:29:09 2018

@author: Edier
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1 import make_axes_locatable, axes_size

#para leer una hoja de excel y formar un dataframe 
xlsx1= pd.read_excel('MenM.xlsx', sheet_name='mensual')
xlsx2= pd.read_excel('MenMvsLluvia_VdeA.xlsx', sheet_name="Lluvia mensual")
xlsx3= pd.read_excel('MenMvsLluvia_VdeA.xlsx', sheet_name='Lluvia interanual')
xlsx4= pd.read_excel('MenM.xlsx', sheet_name='Hoja4')
xlsx5= pd.read_excel('MenM.xlsx', sheet_name='Hoja5')
xlsx6= pd.read_excel('MenM.xlsx', sheet_name='Hoja6')

años=(xlsx4.iloc [:,0])
dias=(xlsx5.iloc [:,0])
meses=(xlsx6.iloc[:,0])

Meses=(xlsx2.iloc [:,0]) 
MenM=(xlsx2.iloc [:,1])
Lluvia = (xlsx2.iloc [:,2])   
Meses_num = np.arange(len(Meses))

tiempo=(xlsx3.iloc [:,0]) 
MenM = (xlsx3.iloc [:,1])   
Lluvia_Total=(xlsx3.iloc [:,2])

nullfmt = NullFormatter()         # no labels

# definitions for the axes
left, width = 0.1, 0.65
bottom, height = 0.1, 0.65
bottom_h = left_h = left + width + 0.02

anual_mensual = [left, bottom, width, height]
mensual = [left, bottom_h, width, 0.2]
anual = [left_h, bottom, 0.2, height]

# start with a rectangular Figure
plt.figure(1, figsize=(8, 8))

ax1 = plt.axes(anual_mensual)
ax2 = plt.axes(mensual)
ax3 = plt.axes(anual)

# no labels
#axHistx.xaxis.set_major_formatter(nullfmt)
#axHisty.yaxis.set_major_formatter(nullfmt)

# the scatter plot:
ax1.imshow(xlsx1, interpolation='gaussian', cmap='RdYlGn_r')
ax2.hist(MenM)
ax3.hist(MenM, orientation='horizontal')

plt.show()

