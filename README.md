# Portfolio-FRM
# Shell plc — Evaluación Cuantitativa Integral de Riesgos

Proyecto de investigación independiente orientado al análisis,
modelización y validación de los riesgos financieros asociados
a Shell plc mediante técnicas matemáticas, estadísticas y computacionales.

**Autor:** José María López Espinosa  
**Formación:** Grado en Economía — Universidad de Sevilla  
**Inicio del proyecto:** diciembre de 2026  
**Estado:** en desarrollo

## 1. Objetivos

- Analizar los principales factores de riesgo financiero de Shell.
- Implementar modelos cuantitativos mediante Python.
- Contrastar estadísticamente los supuestos de los modelos.
- Evaluar su capacidad predictiva y sus limitaciones.
- Integrar progresivamente distintas metodologías de gestión de riesgos.

## 2. Primera investigación: medición del riesgo de mercado

La primera fase comprende:

- Estadística descriptiva de los rendimientos.
- Análisis distribucional y contraste de Jarque-Bera.
- Value at Risk (VaR).
- Expected Shortfall (ES).
- Evaluación de excepciones.
- Validación fuera de muestra mediante contrastes binomiales.
- Análisis de las limitaciones del modelo normal.

## 3. Datos

El análisis comprende 4.221 rendimientos históricos por instrumento,
obtenidos a través de Yahoo Finance:

| Instrumento | Ticker |
|---|---|
| Shell plc | SHEL |
| Petróleo Brent | BZ=F |
| Gas natural | NG=F |
| EUR/USD | EURUSD=X |
| S&P 500 | ^GSPC |

## 4. Resultados iniciales

Estimaciones paramétricas del riesgo diario de las acciones de Shell:

| Medida | 95% | 99% |
|---|---:|---:|
| Value at Risk | 2,8241% | 4,0127% |
| Expected Shortfall | 3,5529% | 4,6038% |

## 5. Herramientas utilizadas

- Python
- NumPy
- Pandas
- SciPy
- Matplotlib
- yfinance
- LaTeX

## 6. Próximas fases

- Simulación histórica y Monte Carlo.
- Modelización dinámica de la volatilidad.
- Riesgo de crédito y contraparte.
- Riesgo operacional.
- Stress testing.
- Valoración de instrumentos financieros y coberturas.

## 7. Alcance y limitaciones

El proyecto utiliza información pública y datos históricos de mercado.
Las estimaciones no representan la totalidad del riesgo corporativo de
Shell, debido a la ausencia de información sobre sus posiciones internas.

Esta investigación tiene carácter académico e independiente y no
constituye una recomendación de inversión.
