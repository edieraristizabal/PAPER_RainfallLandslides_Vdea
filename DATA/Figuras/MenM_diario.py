# -*- coding: utf-8 -*-
"""
Created on Tue Nov 27 09:48:38 2018

@author: Edier
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#para leer una hoja de excel y formar un dataframe 
xlsx= pd.read_excel('MenM.xlsx', sheet_name='Hoja1')
dia=(xlsx.iloc[:,0])
MenM_diario=(xlsx.iloc[:,1])
mes=(xlsx.iloc[:,2])
MenM_mensual=(xlsx.iloc[:,3])
Dias_num= np.arange(len(dia))

fig, ax = plt.subplots(figsize=(14, 12))
ax.bar(dia, MenM_diario, align = "center", color="black", alpha=0.9, label='MenM')
ax.set_ylabel('Movimientos en masa (%)',color='k', size=16)
ax.tick_params('y', colors='k', labelsize= 12)
plt.yticks(np.arange(0,max(MenM_diario),10))
#plt.yticks(np.arange(0,5,1))
ax.set_xlabel('Dí­as', color='k', size=16)
#plt.xticks(np.arange(0,365,60))
#ax.set_ylim(0,5)
ax.legend(loc=1, fontsize='x-large')
#fig.savefig("MenM_diario.jpg", dpi=80, transparent='true')
plt.show()