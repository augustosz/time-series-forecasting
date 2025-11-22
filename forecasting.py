import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from prophet import Prophet
import plotly.graph_objects as go

def forecast_arima(df, periods=6):
    """Pronóstico usando modelo ARIMA"""
    try:
        # entrenar modelo arima
        model = ARIMA(df['ventas'], order=(1, 1, 1))
        fitted = model.fit()
        
        # hacer pronóstico
        forecast = fitted.forecast(steps=periods)
        
        # crear fechas futuras
        last_date = df.index[-1]
        future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), periods=periods, freq='M')
        
        # crear dataframe con pronóstico
        forecast_df = pd.DataFrame({
            'fecha': future_dates,
            'pronostico': forecast.values
        })
        
        return forecast_df, fitted
    except Exception as e:
        print(f"Error en ARIMA: {e}")
        return None, None

def forecast_prophet(df, periods=6):
    """Pronóstico usando Prophet de Facebook"""
    try:
        # preparar datos para prophet
        prophet_df = df.reset_index()
        prophet_df.columns = ['ds', 'y']
        
        # entrenar modelo
        model = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
        model.fit(prophet_df)
        
        # Crear fechas futuras
        future = model.make_future_dataframe(periods=periods, freq='M')
        
        # Hacer pronóstico
        forecast = model.predict(future)
        
        return forecast, model
    except Exception as e:
        print(f"Error en Prophet: {e}")
        return None, None

def forecast_moving_average(df, window=3, periods=6):
    """Pronóstico usando promedio móvil"""
    # calcular promedio móvil
    ma = df['ventas'].rolling(window=window).mean()
    
    # usar el último valor del promedio móvil para el pronóstico
    last_ma = ma.iloc[-1]
    
    # Crear fechas futuras
    last_date = df.index[-1]
    future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), periods=periods, freq='M')
    
    # pronóstico simple (mantener el último promedio)
    forecast_df = pd.DataFrame({
        'fecha': future_dates,
        'pronostico': [last_ma] * periods
    })
    
    return forecast_df, ma

def plot_forecast(df, forecast_df, model_name='Modelo'):
    """Grafica la serie original y el pronóstico"""
    fig = go.Figure()
    
    # serie original
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['ventas'],
        mode='lines+markers',
        name='Datos Históricos',
        line=dict(color='#3b82f6', width=2)
    ))
    
    # pronóstico
    fig.add_trace(go.Scatter(
        x=forecast_df['fecha'],
        y=forecast_df['pronostico'],
        mode='lines+markers',
        name=f'Pronóstico ({model_name})',
        line=dict(color='#22c55e', width=2, dash='dash')
    ))
    
    fig.update_layout(
        title=f'Pronóstico de Ventas - {model_name}',
        xaxis_title='Fecha',
        yaxis_title='Ventas ($)',
        template='plotly_dark',
        hovermode='x unified'
    )
    
    return fig
