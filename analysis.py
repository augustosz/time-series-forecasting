import pandas as pd
import numpy as np
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import plotly.graph_objects as go
import plotly.express as px

def load_data(filepath='ventas_mensuales.csv'):
    """Carga la serie temporal"""
    df = pd.read_csv(filepath)
    df['fecha'] = pd.to_datetime(df['fecha'])
    df = df.set_index('fecha')
    return df

def plot_time_series(df):
    """Grafica la serie temporal original"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['ventas'],
        mode='lines+markers',
        name='Ventas',
        line=dict(color='#3b82f6', width=2)
    ))
    fig.update_layout(
        title='Serie Temporal - Ventas Mensuales',
        xaxis_title='Fecha',
        yaxis_title='Ventas ($)',
        template='plotly_dark',
        hovermode='x unified'
    )
    return fig

def decompose_series(df):
    """Descompone la serie en tendencia, estacionalidad y residuos"""
    decomposition = seasonal_decompose(df['ventas'], model='additive', period=12)
    
    # crear subplots
    fig = go.Figure()
    
    # original
    fig.add_trace(go.Scatter(x=df.index, y=df['ventas'], name='Original', line=dict(color='#3b82f6')))
    
    # tendencia
    fig.add_trace(go.Scatter(x=df.index, y=decomposition.trend, name='Tendencia', line=dict(color='#22c55e')))
    
    # estacionalidad
    fig.add_trace(go.Scatter(x=df.index, y=decomposition.seasonal, name='Estacionalidad', line=dict(color='#f59e0b')))
    
    # residuos
    fig.add_trace(go.Scatter(x=df.index, y=decomposition.resid, name='Residuos', line=dict(color='#ef4444')))
    
    fig.update_layout(
        title='Descomposición de la Serie Temporal',
        xaxis_title='Fecha',
        yaxis_title='Valor',
        template='plotly_dark',
        hovermode='x unified'
    )
    
    return fig, decomposition

def test_stationarity(series):
    """Test de Dickey-Fuller para estacionariedad"""
    result = adfuller(series.dropna())
    
    output = {
        'ADF Statistic': result[0],
        'p-value': result[1],
        'Lags Used': result[2],
        'Observations': result[3],
        'Estacionaria': 'Sí' if result[1] < 0.05 else 'No'
    }
    
    return output

def detect_anomalies(df, threshold=2):
    """Detecta anomalías usando desviación estándar"""
    mean = df['ventas'].mean()
    std = df['ventas'].std()
    
    df['anomaly'] = ((df['ventas'] - mean).abs() > threshold * std).astype(int)
    
    fig = go.Figure()
    
    # datos normales
    normal = df[df['anomaly'] == 0]
    fig.add_trace(go.Scatter(
        x=normal.index,
        y=normal['ventas'],
        mode='lines+markers',
        name='Normal',
        line=dict(color='#3b82f6')
    ))
    
    # anomalías
    anomalies = df[df['anomaly'] == 1]
    if len(anomalies) > 0:
        fig.add_trace(go.Scatter(
            x=anomalies.index,
            y=anomalies['ventas'],
            mode='markers',
            name='Anomalías',
            marker=dict(color='#ef4444', size=12, symbol='x')
        ))
    
    fig.update_layout(
        title='Detección de Anomalías',
        xaxis_title='Fecha',
        yaxis_title='Ventas ($)',
        template='plotly_dark'
    )
    
    return fig, df

def get_statistics(df):
    """Calcula estadísticas descriptivas"""
    stats = {
        'Media': df['ventas'].mean(),
        'Mediana': df['ventas'].median(),
        'Desv. Estándar': df['ventas'].std(),
        'Mínimo': df['ventas'].min(),
        'Máximo': df['ventas'].max(),
        'Rango': df['ventas'].max() - df['ventas'].min()
    }
    return stats
