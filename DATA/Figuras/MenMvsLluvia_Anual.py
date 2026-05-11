# 
"""
Created on Fri Nov 23 15:45:58 2018
Codigo para graficar con dos escalas MenM (en barras) vs Lluvia (en linea) diferenciando 
años El Niño y La Niña
@author: USUARIO
"""
##############################################################################

import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np
import matplotlib.ticker as ticker
import matplotlib.patches as mpatches

#############################################################################
#para leer una hoja de excel y formar un dataframe 
  
xlsx= pd.read_excel('MenMvsLluvia_VdeA.xlsx', sheet_name='Lluvia interanual')

tiempo=(xlsx.iloc [:,0]) 
MenM = (xlsx.iloc [:,1])   
Lluvia_Total=(xlsx.iloc [:,2])
lluvia_ElNiño=(xlsx.iloc [:,3])
lluvia_LaNiña=(xlsx.iloc [:,4]) 
lluvia_Neutro=(xlsx.iloc [:,5]) 

#############################################################################
#funcion para insertar recuadro en la figura
def add_titlebox(ax, text):
     ax.text(.15, .9, text,
         horizontalalignment='center',
         transform=ax.transAxes,
         #bbox=dict(facecolor='white', alpha=0.6),
         fontsize=12.5,style='italic',fontweight='bold')
     return ax
 ###########################################################################

fig, ax1 = plt.subplots(figsize=(10, 6),dpi=80)
ax1.bar(tiempo, MenM, width=0.8, align = "center", color="gray", alpha=0.8, label='Landslides')
ax1.set_ylabel('No. Landslides',color='k', size=24)
ax1.tick_params('y', colors='k', labelsize= 16)
ax1.tick_params('x', colors='k', labelsize= 16)
ax1.set_xlim(min(tiempo)-1, max(tiempo)+1)
ax1.set_xlabel('Year', color='k', size=24)
#ax1.set_ylim(0,50) # Limite superior e inferior
plt.yticks(np.arange(0,2*max(MenM),100))
#plt.grid(True)
#plt.text(1985,45, r'Bajo Cauca')
ax1.legend(fontsize=16)

ax2 = ax1.twinx()
ax2.plot(tiempo,Lluvia_Total, color='blue', alpha=1, label='Lluvia')
ax2.scatter(tiempo, lluvia_LaNiña, marker= 'd',color='blue', s=60, label='EL Niño')
ax2.scatter(tiempo, lluvia_ElNiño, marker= 'd',color='red',s=60, label='La Niña')
ax2.scatter(tiempo, lluvia_Neutro,marker= 'd', color='darkgreen',s=60, label='Normal')
ax2.set_ylabel('Rainfall (mm)',color='black', size=24)
#ax2.set_ylim(0,6000) # Limite superior e inferior
plt.yticks(np.arange(0,3001,500))
ax2.tick_params('y', colors='k', labelsize= 16)
#para poner la leyenda original de los datos
#ax2.legend(bbox_to_anchor=(1,1), loc=1, ncol=4)
#para incorporar una leyenda nueva ajena a los datos
Line=mpatches.Patch(color='blue', label='Rainfall')
plt.legend(handles=[Line], bbox_to_anchor=(0,1), loc=2, fontsize=16)

fig.savefig("MenMvsLluvia_anual.jpg", dpi=1000, transparent='true')

#add_titlebox(ax2,'BAJO CAUCA')
