"""Codigo para graficar la lluvia a escala diaria versus la ocurrencia de movimientos en
masa diaria para un año"""
##############################################################################
import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np
import matplotlib.ticker as ticker
#############################################################################

xlsx= pd.read_excel('MenMvsLluvia_VdeA.xlsx', sheet_name="Lluvia diaria")

Dias=(xlsx.iloc [:,0]) 
MenM = (xlsx.iloc [:,1])   
Lluvia=(xlsx.iloc [:,2])
Lluvia_med=(xlsx.iloc [:,3])

Dias_num= np.arange(len(Dias))

fig, ax1 = plt.subplots(figsize=(10,6))
ax1.bar(Dias_num, MenM, align = "center", color="black", alpha=0.9, label='Landslides')
ax1.set_ylabel('Landslides',color='k', size=24)
ax1.tick_params('y', colors='k', labelsize= 18)
plt.yticks(np.arange(0,2*max(MenM)+0.1,10))
ax1.set_xlabel('Days', color='k', size=24)
plt.xticks(np.arange(0,365,60))
ax1.set_xlim(0,365)
ax1.legend(loc=1, fontsize=18)

ax2 = ax1.twinx()
ax2.plot(Dias_num, Lluvia, 'b-',markersize=2, alpha=0.5, label='Rainfall')
ax2.set_ylabel('Rainfall (%)', color='k', size=24)
ax2.tick_params('y', colors='k', labelsize= 18)
ax2.legend(loc=2, fontsize=18)
ax1.tick_params(axis='x', labelsize=18)

plt.plot(Dias_num, Lluvia_med, 'b-',linewidth = 3, color='blue', alpha=0.7)
plt.yticks(np.arange(0, max(Lluvia)+1, 2))

fig.savefig("MenMvsLluvia_diaria.jpg", dpi=600, transparent='true')