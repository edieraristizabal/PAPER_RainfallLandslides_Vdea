load Villahermosa;
A=Villahermosa; % Esta es la matriz de lluvias acumuladas y acumuladas antecedentes, si se va a cambiar de matriz solo se cambia el nombre en esta parte
X=MenM; % este es el vector que tiene los movimientos en masa, la fecha que reporta un MenM aparece un 1, cuando no se tiene reportado un MenM hay un cero (0)
C= emcabezado; %esta es la matriz cell array qeu carga lso encambezados de las series y adems el nombre de la estacion en la ultima casilla C(33)
R=726377; % este es el número del dia que empieza la serie el 0 es Enero,01 del 1900. Para saber el numero se utiliza la función datenum('24-oct-1990')

for n=1:size(X,1);
    if X(n)==0;
    X(n)=NaN; 
    end
end

for i=1:size(A,2)
Y(i)=max(A(:,i));
X=X*Y(i);
    if (Y(i)<200);
       Z=200;
    elseif (Y(i)>200) && (Y(i)<400);
        Z=400;
    elseif (Y(i)>400) && (Y(i)<600);
        Z=600;
    elseif (Y(i)>600) && (Y(i)<800);
        Z=800;
    elseif (Y(i)>800) && (Y(i)<1000);
        Z=1000;
    else 
        Z=1400;
    end
bar(A(:,i));
hold on;
stem(X,'fill','r--');
grid on;
hold off;
axis([0 size(A,1) 0 Z]);
title(C(33),'fontsize',16,'fontweight','bold'); 
%xlabel('Time','fontsize',14);
ylabel(strcat('Rainfall',C(i),' (mm)'),'fontsize',14); 
H=get(gca,'xtick');
H=H+R;;
J=datestr(H,12);
set(gca,'xticklabel', J);
options.Format = 'jpeg'; % se pude utlizar con cualqeur formato que permita MATLab
hgexport(gcf,['Villahermosa ' num2str(i) '.jpg'],options); % OJO No olvidar cambiar el nombre del archivo
clear Y(i);
X=X/Y(i);
end

clear C MenM X Y i n Z A F options H J R emcabezado;
close figure 1;



