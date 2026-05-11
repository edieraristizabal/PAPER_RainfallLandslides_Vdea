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
xlsx= pd.read_excel('MenM.xlsx', sheetname='diario')

xlsx1= pd.read_excel('MenM.xlsx', sheetname='Hoja4')
xlsx2= pd.read_excel('MenM.xlsx', sheetname='Hoja5')
xlsx3= pd.read_excel('MenM.xlsx', sheetname='Hoja6')
años=(xlsx1.iloc [:,0])
dias=(xlsx2.iloc [:,0])
años1=str(años)

fig, ax = plt.subplots(figsize=(16, 4))
fig1=ax.imshow(xlsx,  interpolation='gaussian', cmap='RdYlGn_r')

# We want to show all ticks...
ax.tick_params('x', colors='k', labelsize= 12)
#ax.tick_params('y', colors='k', labelsize= 12)

# ... and label them with the respective list entries
ax.set_ylabel('Year', color='k', size=20)
ax.set_xlabel('Days', color='k', size=20)
#plt.xticks(np.arange(0,361,30))
ax.set_xticks([0,31,59,90,120,151,181,212,243,273,304,334])
ax.set_xticklabels(['Jan',"Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
ax.tick_params(axis='x', labelsize=16)
ax.tick_params(axis='y', labelsize=14)
ax.set_yticks([0,10,20,30,40,50,60])
ax.set_yticklabels(['1950',"1960","1970","1980","1990","2000","2010"])
plt.xlim(0,365)

# Create colorbar

divider=make_axes_locatable(ax)
cax=divider.append_axes('right', size='1%', pad=0.05)
cbar=fig.colorbar(fig1, cax=cax)
cbar.ax.set_ylabel('% Landslides', labelpad=0, rotation=-90, va="bottom", size=16)
cbar.ax.tick_params(axis='y', labelsize=16)
fig.tight_layout()

fig.savefig("MenM_diario_anual_gaussian.jpg", dpi=600, transparent='true')
plt.show()