# 📈 Time Series Forecasting & Analytics

Un proyecto completo de análisis y pronóstico de series temporales usando Python. Incluye análisis exploratorio, descomposición, múltiples modelos de pronóstico y detección de anomalías.

## 🎯 Objetivo

Demostrar habilidades avanzadas de análisis de datos mediante el análisis completo de una serie temporal, aplicando técnicas estadísticas y modelos de pronóstico para predecir valores futuros.

## ✨ Características

### 📊 Análisis Exploratorio (EDA)
- Visualización de la serie temporal
- Estadísticas descriptivas completas
- Test de estacionariedad (Dickey-Fuller)
- Análisis de autocorrelación

### 🔍 Descomposición
- Separación en componentes:
  - **Tendencia**: Patrón a largo plazo
  - **Estacionalidad**: Patrones repetitivos
  - **Residuos**: Variaciones aleatorias

### 🔮 Modelos de Pronóstico
- **ARIMA**: Modelo autorregresivo integrado de media móvil
- **Prophet**: Modelo de Facebook para series temporales
- **Promedio Móvil**: Método simple pero efectivo

### 🚨 Detección de Anomalías
- Identificación de valores atípicos
- Umbral configurable basado en desviación estándar
- Visualización de anomalías detectadas

## 🛠️ Tech Stack

- **Python 3.8+**
- **Pandas**: Manipulación de datos
- **NumPy**: Operaciones numéricas
- **Statsmodels**: Modelos estadísticos y tests
- **Prophet**: Pronóstico de Facebook
- **Plotly**: Visualizaciones interactivas
- **Streamlit**: Dashboard web interactivo

## 📦 Instalación

### 1. Clonar el repositorio
```bash
cd data-proyects/time-series-forecasting
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

**Nota**: Prophet puede requerir dependencias adicionales. En Windows, podés necesitar:
```bash
pip install pystan
pip install prophet
```

## 🚀 Uso

### Paso 1: Generar datos de ejemplo
```bash
python generate_data.py
```

Esto crea un archivo `ventas_mensuales.csv` con 36 meses de datos sintéticos que incluyen:
- Tendencia de crecimiento
- Estacionalidad anual
- Ruido aleatorio
- Eventos especiales (picos y caídas)

### Paso 2: Ejecutar el dashboard
```bash
streamlit run app.py
```

El dashboard se abrirá en tu navegador en `http://localhost:8501`

## 📊 Estructura del Proyecto

```
time-series-forecasting/
├── README.md                    # Este archivo
├── requirements.txt             # Dependencias
├── generate_data.py            # Generador de datos sintéticos
├── analysis.py                 # Funciones de análisis estadístico
├── forecasting.py              # Modelos de pronóstico
├── app.py                      # Dashboard Streamlit
└── ventas_mensuales.csv        # Datos (generado)
```

## 📖 Uso del Dashboard

El dashboard tiene 4 pestañas principales:

### 1. 📊 EDA (Análisis Exploratorio)
- Visualiza la serie temporal completa
- Muestra estadísticas descriptivas (media, mediana, desviación estándar, etc.)
- Ejecuta el test de Dickey-Fuller para verificar estacionariedad

### 2. 🔍 Descomposición
- Descompone la serie en sus componentes
- Visualiza tendencia, estacionalidad y residuos por separado
- Ayuda a entender los patrones subyacentes

### 3. 🔮 Pronóstico
- Elegí entre 3 modelos: ARIMA, Prophet o Promedio Móvil
- Configurá el número de períodos a pronosticar (3-12 meses)
- Visualiza el pronóstico junto con los datos históricos
- Descargá los valores pronosticados

### 4. 🚨 Anomalías
- Detecta valores atípicos en la serie
- Configurá el umbral de sensibilidad
- Visualiza las anomalías detectadas

## 🧪 Metodología

### Test de Estacionariedad
El test de Dickey-Fuller verifica si la serie es estacionaria (media y varianza constantes en el tiempo). Una serie estacionaria es más fácil de modelar.

- **H0 (Hipótesis nula)**: La serie tiene raíz unitaria (NO es estacionaria)
- **H1 (Hipótesis alternativa)**: La serie es estacionaria
- **Criterio**: Si p-value < 0.05, rechazamos H0 (la serie es estacionaria)

### Modelos de Pronóstico

#### ARIMA (p, d, q)
- **p**: Orden autorregresivo
- **d**: Grado de diferenciación
- **q**: Orden de media móvil

En este proyecto usamos ARIMA(1,1,1) como configuración base.

#### Prophet
Modelo desarrollado por Facebook que maneja bien:
- Tendencias no lineales
- Estacionalidad múltiple
- Días festivos y eventos especiales

#### Promedio Móvil
Método simple que promedia los últimos N valores para predecir el siguiente.

## 📈 Interpretación de Resultados

### Descomposición
- **Tendencia creciente**: El negocio está en crecimiento
- **Estacionalidad marcada**: Hay patrones repetitivos (ej: diciembre alto, julio bajo)
- **Residuos pequeños**: El modelo captura bien los patrones

### Pronóstico
- **Intervalo de confianza**: Prophet proporciona límites superior e inferior
- **Comparación de modelos**: Probá varios modelos y compará resultados
- **Validación**: Idealmente, validar con datos reales no vistos

## 🎓 Conceptos Clave

- **Serie Temporal**: Secuencia de datos ordenados en el tiempo
- **Estacionariedad**: Propiedad estadística donde media y varianza son constantes
- **Autocorrelación**: Correlación de la serie consigo misma en diferentes lags
- **Tendencia**: Dirección general a largo plazo
- **Estacionalidad**: Patrones que se repiten en intervalos fijos
- **Anomalía**: Valor que se desvía significativamente del patrón esperado

## 🔧 Personalización

### Usar tus propios datos
Reemplazá `ventas_mensuales.csv` con tu archivo CSV que tenga:
- Una columna `fecha` (formato: YYYY-MM-DD)
- Una columna `ventas` (valores numéricos)

### Ajustar modelos
En `forecasting.py` podés modificar:
- Parámetros de ARIMA: `order=(p, d, q)`
- Configuración de Prophet: estacionalidad, días festivos, etc.
- Ventana del promedio móvil

## 📝 Próximos Pasos

Posibles mejoras para el proyecto:
- [ ] Agregar más modelos (SARIMA, LSTM)
- [ ] Implementar validación cruzada temporal
- [ ] Calcular métricas de error (MAE, RMSE, MAPE)
- [ ] Exportar pronósticos a Excel/CSV
- [ ] Agregar comparación automática de modelos

## 🤝 Contribuciones

Este es un proyecto de portfolio, pero sugerencias y mejoras son bienvenidas.

## 📄 Licencia

MIT License - Usalo como quieras para aprender y mejorar.

---

**Desarrollado con ❤️ para demostrar habilidades de análisis de datos**
