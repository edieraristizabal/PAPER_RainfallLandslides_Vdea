# -*- coding: utf-8 -*-
"""
Created on Tue Nov 27 12:10:29 2018

@author: Edier
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1 import make_axes_locatable, axes_size

#para leer una hoja de excel y formar un dataframe 
xlsx= pd.read_excel('MenM.xlsx', sheet_name='mensual')

xlsx1= pd.read_excel('MenM.xlsx', sheetname='Hoja4')
xlsx2= pd.read_excel('MenM.xlsx', sheetname='Hoja5')
xlsx3= pd.read_excel('MenM.xlsx', sheetname='Hoja6')
años=(xlsx1.iloc [:,0])
dias=(xlsx2.iloc [:,0])
meses=(xlsx3.iloc[:,0])

fig, ax = plt.subplots(figsize=(14, 30), dpi=80)
fig1=ax.imshow(xlsx, interpolation='gaussian', cmap='RdYlGn_r')

# We want to show all ticks...
ax.set_xticks(np.arange(len(meses)))
ax.set_yticks(np.arange(len(años)))
ax.tick_params('x', colors='k', labelsize= 14)
ax.tick_params('y', colors='k', labelsize= 14)
#plt.yticks(np.arange(1950,2016,10))

# ... and label them with the respective list entries
ax.set_xticklabels(meses)
ax.set_yticklabels(años)
ax.set_xlabel('Month', color='k', size=22)
ax.set_ylabel('Year', color='k', size=22)
#ax.contour(xlsx)

# Create colorbar
divider = make_axes_locatable(ax)
cax = divider.append_axes("bottom", size='1%', pad=0.7)
cbar=plt.colorbar(fig1, cax=cax, cmap='RdYlGn_r', orientation='horizontal')
cbar.ax.set_xlabel('Landslides', va="top", size=20)
cbar.ax.tick_params('x', colors='k', labelsize= 12)

fig.tight_layout()

#fig.savefig("MenM_mensual_anual_gaussian.jpg", dpi=80, transparent='true')

plt.show()