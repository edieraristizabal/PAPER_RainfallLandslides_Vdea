
########################################################################
import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np
import matplotlib.ticker as ticker
#########################################################################

xlsx= pd.read_excel('MenMvsLluvia_VdeA.xlsx', sheet_name="Lluvia mensual")

Meses=(xlsx.iloc [:,0]) 
MenM=(xlsx.iloc [:,1])
Lluvia = (xlsx.iloc [:,2])   
Meses_num = np.arange(len(Meses))

fig, ax1 = plt.subplots(figsize=(10,6), dpi=80)
ax1.bar(Meses, MenM, align = "center", color="dimgrey", alpha=0.8, label='Landslides')
ax1.set_ylabel('No. Landslides',color='k', size=20)
plt.yticks(np.arange(0,2*max(MenM),100))
ax1.tick_params('y', colors='k', labelsize= 16)
ax1.legend(fontsize=18)
ax1.set_xlabel('Month', color='k', size=20)
ax1.set_xlim(-0.50,11.5)

ax2 = ax1.twinx()
ax2.plot(Meses_num, Lluvia, 'b-.o',markersize=1, linewidth=2.5, alpha=0.9, label='Lluvia')
plt.xticks(Meses_num)
#plt.plot(Meses_num[4], Lluvia[4], color= 'r', marker='o', label='Punto')
ax2.set_ylabel('Lluvia (%)', color='k', size=20)
plt.yticks(np.arange(0,1.2*max(Lluvia),3))
ax2.tick_params('y', colors='k', labelsize= 16)
ax2.legend(bbox_to_anchor=(0,1), loc=2, fontsize=18)
ax1.tick_params(axis='x', labelsize=18)
ax1.set_xticklabels(['Jan',"Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])


fig.savefig("MenMvsLluvia_mensual.jpg", dpi=900, transparent='true')
