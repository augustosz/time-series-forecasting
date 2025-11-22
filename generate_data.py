import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_time_series_data():
    """
    Genera una serie temporal realista con tendencia, estacionalidad y ruido.
    Simula ventas mensuales de un negocio.
    """
    np.random.seed(42)
    
    # generar fechas (3 años de datos mensuales)
    start_date = datetime(2021, 1, 1)
    periods = 36
    dates = pd.date_range(start=start_date, periods=periods, freq='M')
    
    # componentes de la serie temporal
    # 1. tendencia (crecimiento lineal)
    trend = np.linspace(100, 200, periods)
    
    # 2. estacionalidad (patrón anual)
    seasonality = 30 * np.sin(2 * np.pi * np.arange(periods) / 12)
    
    # 3. ruido aleatorio
    noise = np.random.normal(0, 10, periods)
    
    # 4. algunos picos y caídas (eventos especiales)
    events = np.zeros(periods)
    events[11] = 50  # Diciembre año 1 (temporada alta)
    events[23] = 55  # Diciembre año 2
    events[35] = 60  # Diciembre año 3
    events[6] = -20  # Julio año 1 (temporada baja)
    events[18] = -25 # Julio año 2
    
    # combinar todos los componentes
    values = trend + seasonality + noise + events
    
    # asegurar que no haya valores negativos
    values = np.maximum(values, 0)
    
    # crear dataframe
    df = pd.DataFrame({
        'fecha': dates,
        'ventas': values.round(2)
    })
    
    # guardar csv
    df.to_csv('ventas_mensuales.csv', index=False)
    
    print("✅ Serie temporal generada joya:")
    print(f"  - Período: {df['fecha'].min().strftime('%Y-%m')} a {df['fecha'].max().strftime('%Y-%m')}")
    print(f"  - Total de registros: {len(df)}")
    print(f"  - Promedio de ventas: ${df['ventas'].mean():.2f}")
    print(f"  - Archivo guardado: ventas_mensuales.csv")

if __name__ == "__main__":
    generate_time_series_data()
