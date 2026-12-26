# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 18:00:54 2026

@author: jmloe
"""

import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
import scipy.stats as ss

ticker = '^GSPC', 'EURUSD=X', 'BZ=F', 'NG=F', 'SHEL'
start_date = '2010-01-01'
end_date = '2026-12-31'

def descargar_datos(ticker, start_date, end_date):
    datos = yf.download(ticker, start = start_date, end = end_date)['Close']
    datos = datos.dropna()
    return datos

datos = descargar_datos(ticker, start_date, end_date)

rendimientos = datos.pct_change(fill_method=None)

rendimientos.head()

media = rendimientos.mean()
varianza_muestral = rendimientos.var()
desv_tipica = rendimientos.std()
asimetria = rendimientos.skew()
curtosis = rendimientos.kurt()
n_observaciones = rendimientos.count()


tabla = pd.DataFrame ({
    'Media': media,
    'Varianza muestral': varianza_muestral,
    'Desviación típica': desv_tipica,
    'Asimetría': asimetria,
    'Curtosis': curtosis,
    'Número de observaciones': n_observaciones
    })

print(tabla.round(6))

print(tabla.to_latex(float_format="%.6f"))


# Analisis distribucional

x = x = np.linspace(rendimientos['SHEL'].min(), rendimientos['SHEL'].max(), len(rendimientos['SHEL']))
y = ss.norm.pdf(x, loc=media['SHEL'], scale=desv_tipica['SHEL'])





plt.hist(rendimientos['SHEL'], bins=100, density=True, alpha=0.5,
         label='Distribución empírica')

plt.plot(x, y, color='red',
         label='Distribución normal')

plt.xlabel('Rendimientos diarios')
plt.ylabel('Densidad de probabilidad')
plt.legend()
plt.grid(alpha=0.2)
plt.show()

plt.figure(figsize=(8, 5))

ss.probplot(rendimientos['SHEL'].dropna(),
            dist='norm', plot=plt)

plt.title('Gráfico Q-Q')
plt.xlabel('Cuantiles teóricos')
plt.ylabel('Cuantiles observados')
plt.grid(alpha=0.2)
plt.show()   #Cola izquierda por debajo de la recta -> rendimientos negativos más extremos
            # Cola derecha por encima de la recta -> rendimientos positivos más extremos

contrastes = {}
 
for i in ticker:
    
    contrastes[i] = ss.jarque_bera(rendimientos[i].dropna())
    pd.DataFrame.from_dict(contrastes, orient='index')

tabla_jb = pd.DataFrame.from_dict(contrastes, orient='index')
tabla_jb.columns = ['Estadístico JB', 'P-valor']

print(tabla_jb)
#print(tabla_jb.to_latex(float_format="%.6f"))

z_95 = ss.norm.ppf(0.95)
z_99 = ss.norm.ppf(0.99)

print(z_95)
print(z_99)

VaR_95 = z_95 * desv_tipica - media
VaR_99 = z_99 * desv_tipica - media

tabla_VaR = pd.DataFrame({
    'VaR 95%': VaR_95,
    'VaR 99%': VaR_99
})

print(tabla_VaR)
print(tabla_VaR.to_latex(float_format="%.6f"))


phi_95 = ss.norm.pdf(z_95)
phi_99 = ss.norm.pdf(z_99)

print(phi_95)
print(phi_99)

c_95 = 0.95 
c_99 = 0.99

ES_95 = desv_tipica * (phi_95 / (1-c_95)) - media
ES_99 = desv_tipica * (phi_99 / (1-c_99)) - media

print (ES_95)
print(ES_99)

tabla_ES = pd.DataFrame({
    'ES 95%': ES_95,
    'ES 99%': ES_99
})

print(tabla_ES)
print(tabla_ES.to_latex(float_format="%.6f"))

print((ES_95 >= VaR_95).all())
print((ES_99 >= VaR_99).all()) 
print((ES_99 >= ES_95).all()) 

#R = pd.Series([-0.03, 0.02, -0.05, 0.01, -0.01])


excepciones_VaR_95 = (rendimientos < -VaR_95).where(rendimientos.notna())

print(excepciones_VaR_95)
print(excepciones_VaR_95.mean())

excepciones_VaR_99 = (rendimientos < -VaR_99).where(rendimientos.notna())

print(excepciones_VaR_99)
print(excepciones_VaR_99.mean())

tabla_excepciones_VaR = pd.DataFrame({
    'Excepciones del VaR95%': excepciones_VaR_95.sum(),
    'Excepciones del VaR 99%': excepciones_VaR_99.sum()
})

print(tabla_excepciones_VaR)
print(tabla_excepciones_VaR.to_latex(float_format="%.6f"))


excepciones_ES_95 = (rendimientos < -ES_95).where(rendimientos.notna())

print(excepciones_ES_95)
print(excepciones_ES_95.mean())

excepciones_ES_99 = (rendimientos < -ES_99).where(rendimientos.notna())

print(excepciones_ES_99)
print(excepciones_ES_99.mean())

tabla_excepciones_ES = pd.DataFrame({
    'Excepciones del ES 95%': excepciones_ES_95.sum(),
    'Excepciones del ES 99%': excepciones_ES_95.sum()
})

print(tabla_excepciones_ES)
print(tabla_excepciones_ES.to_latex(float_format="%.6f"))


ES_observado_95 = -rendimientos.where(excepciones_VaR_95).mean() #resultado 123 es calcular la pérdida media cuando se supera el VaR y compararla con el ES paramétrico.
print(ES_observado_95)

ES_observado_99 = -rendimientos.where(excepciones_VaR_99).mean() #resultado 123 es calcular la pérdida media cuando se supera el VaR y compararla con el ES paramétrico.
print(ES_observado_99)


tabla_ES_comparacion = pd.DataFrame({
    'ES paramétrico 95 %': ES_95,
    'Pérdida media observada 95 %': ES_observado_95,
    'ES paramétrico 99 %': 	ES_99,
    'Pérdida media observada 99 %': ES_observado_99
    })

print(tabla_ES_comparacion)

print(tabla_ES_comparacion.to_latex(float_format="%.6f"))

# %% VALIDACIÓN FUERA DE MUESTRA
porcentaje_entrenamiento = 0.8
porcentaje_fuera_de_muestra = 0.2
n = len(rendimientos)
corte = int(n * porcentaje_entrenamiento)

entrenamiento = rendimientos.iloc[:corte]
validacion = rendimientos.iloc[corte:]
print(len(entrenamiento))
print(len(validacion))



media_entrenamiento = entrenamiento.mean()
desv_tipica_entrenamiento = entrenamiento.std()


VaR_95_entrenamiento = z_95 * desv_tipica_entrenamiento - media_entrenamiento
VaR_99_entrenamiento = z_99 * desv_tipica_entrenamiento - media_entrenamiento

ES_95_entrenamiento = desv_tipica_entrenamiento * (phi_95 / (1-c_95)) - media_entrenamiento
ES_99_entrenamiento = desv_tipica_entrenamiento * (phi_99 / (1-c_99)) - media_entrenamiento
        
excepciones_95_validacion = (validacion < -VaR_95_entrenamiento).where(validacion.notna())

excepciones_99_validacion = (validacion < -VaR_99_entrenamiento).where(validacion.notna())

ES_observado_95_validacion = -validacion.where(excepciones_95_validacion).mean()
ES_observado_99_validacion = -validacion.where(excepciones_99_validacion).mean()


k_95 = excepciones_95_validacion[i].sum()
k_99 = excepciones_99_validacion[i].sum()
n_test = validacion[i].count()


resultados_95 = []
resultados_99 = []
resultados_ES_fuera_de_muestra = []

for i in ticker:
    k_95 = excepciones_95_validacion[i].sum()
    n_test = validacion[i].count()
    k_99 = excepciones_99_validacion[i].sum()
    
    contraste = ss.binomtest(
    k= k_95,
    n= n_test,
    p=0.05, #0.01 para el 99%
    alternative='two-sided'
)
    contraste_99 = ss.binomtest(
        k = k_99,
        n = n_test,
        p = 0.01,
        alternative = 'two-sided'
)    
    print(i, contraste.pvalue, contraste_99.pvalue)
    
    IC_95 = contraste.proportion_ci(confidence_level=0.95)
    IC_99 = contraste_99.proportion_ci(confidence_level=0.95)
    
    resultados_95.append({
        'Activo': i,
        'Observaciones': n_test,
        'Excepciones': k_95,
        'Frecuencia observada': k_95/ n_test,
        'Frecuencia teórica': 0.05,
        'P-Valor': contraste.pvalue,
        'IC inferior': IC_95.low,
        'IC superior': IC_95.high
    })
    resultados_99.append({
        'Activo': i,
        'Observaciones': n_test,
        'Excepciones': k_99,
        'Frecuencia observada': k_99/ n_test,
        'Frecuencia teórica': 0.01,
        'P-Valor': contraste_99.pvalue,
        'IC inferior': IC_99.low,
        'IC superior': IC_99.high
    })
    
    print(i, IC_95, IC_99)

resultados_ES_fuera_de_muestra =({
    'ES estimado 95%': ES_95_entrenamiento,
    'Pérdida media observada 95%': ES_observado_95_validacion,
    'ES estimado 99%':ES_99_entrenamiento,
    'Pérdida media observada 99%': ES_observado_99_validacion
    })


tabla_validacion_95 = pd.DataFrame(resultados_95)
tabla_validacion_99 = pd.DataFrame(resultados_99)
tabla_ES_FDM = pd.DataFrame(resultados_ES_fuera_de_muestra
                            )

print(tabla_validacion_95)
print(tabla_validacion_99)
print (tabla_ES_FDM)

print(tabla_validacion_95.to_latex(index=False, float_format="%.6g"))
print(tabla_validacion_99.to_latex(index=False, float_format="%.6g"))
print(tabla_ES_FDM.to_latex(index=False, float_format="%.6g"))







