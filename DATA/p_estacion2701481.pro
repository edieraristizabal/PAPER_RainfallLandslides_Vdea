Pro P_Estacion2701481
;__________________________________________________________________________________________________________________
;Lectura de archivos .txt
;__________________________________________________________________________________________________________________
path='C:\Users\Estefania\Dropbox\Umbrales de Precipitación\'
Archivo='2701481_PRECIP_M15.txt'
Res=15.;Resolución de la serie de datos.
X_h=60/Res; Datos en una hora.

ndatos=444142
año=intarr(ndatos)
mes=intarr(ndatos)
dia=intarr(ndatos)
hora=intarr(ndatos)
minuto=intarr(ndatos)
lamina=fltarr(ndatos)
close,1
openr,1,path+Archivo
for i=0L,ndatos-1 do begin
    readf,1,format='(I4,X,I2,X,I2,X,I2,X,I2,X,F7.3)',b,c,d,e,f,g
    año(i)=b
    mes(i)=c
    dia(i)=d
    hora(i)=e
    minuto(i)=f
    lamina(i)=g
endfor
tiempo=timegen(ndatos,start=julday(mes(0),dia(0),año(0)),units='minutes',step_size=15.)
close,1

;__________________________________________________________________________________________________________________
;Acumulados
;__________________________________________________________________________________________________________________
Horas=24; Horas que se desean acumular.
n_datacum=x_h*Horas; Datos necesarios para acumular el periodo de tiempo 'horas'.
L_acum=fltarr(ndatos); Lámina acumulada suma móvil.
For i=0L, ndatos-(x_h*Horas) do L_acum(i)=total(lamina(i:i+(X_h*Horas-1))) 
    
;__________________________________________________________________________________________________________________
;Resultados en .txt
;__________________________________________________________________________________________________________________                                     
close,2
openw,2,path+'P_Estacion2701481.TXT'
printf,2,'Precipitación_Estacion2701481 - Acumulados de '+strcompress(Horas)+' horas'
printf,2,'Lamina'
For i=0L,n_elements(L_Acum)-1 do begin
    printf,2,strcompress(L_Acum(i))
Endfor
close,2
Stop
End