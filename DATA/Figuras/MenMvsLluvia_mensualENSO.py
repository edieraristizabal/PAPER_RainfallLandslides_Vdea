###############################################################################

import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np
import matplotlib.ticker as ticker
###############################################################################
xlsx= pd.read_excel('MenMvsLluvia_VdeA.xlsx', sheet_name="Enso mensual")

Meses=(xlsx.iloc [:,0]) 
MenM_Niño = (xlsx.iloc [:,4]) 
MenM_Niña = (xlsx.iloc [:,5])   
MenM_Normal = (xlsx.iloc [:,6])   
Lluvia_Niño=(xlsx.iloc [:,1])
Lluvia_Niña=(xlsx.iloc [:,2])
Lluvia_Normal=(xlsx.iloc [:,3])
Meses_num= np.arange(len(Meses))
width = 0.25

fig, ax1 = plt.subplots(figsize=(10,6), dpi=80)
ax1.bar(Meses, MenM_Niño, width, color="red", alpha=0.9, label='El Niño')
ax1.bar(Meses_num+width, MenM_Niña, width, color="blue", alpha=0.9, label='La Niña')
ax1.bar(Meses_num+width+width, MenM_Normal, width, color="green", alpha=0.9, label='Normal')
ax1.set_ylabel('Landslides',color='k', size=22)
ax1.tick_params('y', colors='k', labelsize= 16)
plt.yticks(np.arange(0,2.5*max(MenM_Normal),5))
ax1.set_xlabel('Month', color='k', size=22)
ax1.set_xlim(-0.5,12)
ax1.legend(bbox_to_anchor=(0,1), loc=2, fontsize=14)

ax2 = ax1.twinx()
ax2.plot(Meses_num, Lluvia_Niño, 'r--d', markersize=5, label='lluvia El Niño')
ax2.plot(Meses_num, Lluvia_Niña, 'b-.o',markersize=5, label='Lluvia La Niña')
ax2.plot(Meses_num, Lluvia_Normal, 'g-s',markersize=5, label='Lluvia Normal')
ax2.set_ylabel('Rainfall (mm)', color='k', size=22)
ax2.tick_params('y', colors='k', labelsize= 16)
plt.yticks(np.arange(0, 1.2*max(Lluvia_Niña), 50))
ax1.set_xticklabels(['Jan',"Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
ax1.tick_params(axis='x', labelsize=16)
#ax2.legend(fontsize='large')

fig.savefig("MenMvsLluvia_mensual_ENSO.jpg", dpi=900, transparent='true')
