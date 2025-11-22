import streamlit as st
import pandas as pd
from analysis import *
from forecasting import *

# configuración
st.set_page_config(page_title="Time Series Analytics", page_icon="📈", layout="wide")

st.title("📈 Análisis y Pronóstico de Series Temporales")
st.markdown("---")

# cargar datos
try:
    df = load_data()
    
    # barra lateral
    st.sidebar.header("⚙️ Configuración")
    
    # tabs principales
    tab1, tab2, tab3, tab4 = st.tabs(["📊 EDA", "🔍 Descomposición", "🔮 Pronóstico", "🚨 Anomalías"])
    
    # tab 1: análisis exploratorio
    with tab1:
        st.header("Análisis Exploratorio de Datos")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Serie Temporal")
            fig = plot_time_series(df)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Estadísticas Descriptivas")
            stats = get_statistics(df)
            for key, value in stats.items():
                st.metric(key, f"${value:.2f}")
        
        st.subheader("Test de Estacionariedad (Dickey-Fuller)")
        stationarity = test_stationarity(df['ventas'])
        
        col1, col2, col3 = st.columns(3)
        col1.metric("ADF Statistic", f"{stationarity['ADF Statistic']:.4f}")
        col2.metric("p-value", f"{stationarity['p-value']:.4f}")
        col3.metric("¿Estacionaria?", stationarity['Estacionaria'])
        
        if stationarity['p-value'] < 0.05:
            st.success("✅ La serie es estacionaria (p < 0.05)")
        else:
            st.warning("⚠️ La serie NO es estacionaria (p >= 0.05)")
    
    # tab 2: descomposición
    with tab2:
        st.header("Descomposición de la Serie")
        st.write("Separación de la serie en componentes: tendencia, estacionalidad y residuos.")
        
        fig_decomp, decomposition = decompose_series(df)
        st.plotly_chart(fig_decomp, use_container_width=True)
        
        st.info("💡 **Interpretación**: La tendencia muestra el patrón general a largo plazo, la estacionalidad revela patrones repetitivos, y los residuos son las variaciones aleatorias.")
    
    # tab 3: pronóstico
    with tab3:
        st.header("Modelos de Pronóstico")
        
        periods = st.sidebar.slider("Períodos a pronosticar", 3, 12, 6)
        
        model_type = st.selectbox("Elegí un modelo:", ["ARIMA", "Prophet", "Promedio Móvil"])
        
        if st.button("🚀 Generar Pronóstico"):
            with st.spinner("Entrenando modelo..."):
                if model_type == "ARIMA":
                    forecast_df, model = forecast_arima(df, periods)
                    if forecast_df is not None:
                        fig = plot_forecast(df, forecast_df, "ARIMA")
                        st.plotly_chart(fig, use_container_width=True)
                        
                        st.subheader("Valores Pronosticados")
                        st.dataframe(forecast_df.style.format({'pronostico': '${:.2f}'}))
                    else:
                        st.error("Error al generar pronóstico ARIMA")
                
                elif model_type == "Prophet":
                    forecast, model = forecast_prophet(df, periods)
                    if forecast is not None:
                        # Graficar
                        fig = go.Figure()
                        fig.add_trace(go.Scatter(x=df.index, y=df['ventas'], name='Histórico', line=dict(color='#3b82f6')))
                        fig.add_trace(go.Scatter(x=forecast['ds'], y=forecast['yhat'], name='Pronóstico', line=dict(color='#22c55e', dash='dash')))
                        fig.update_layout(title='Pronóstico - Prophet', template='plotly_dark')
                        st.plotly_chart(fig, use_container_width=True)
                        
                        st.subheader("Valores Pronosticados")
                        future_forecast = forecast[forecast['ds'] > df.index[-1]][['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
                        future_forecast.columns = ['Fecha', 'Pronóstico', 'Límite Inferior', 'Límite Superior']
                        st.dataframe(future_forecast.head(periods))
                    else:
                        st.error("Error al generar pronóstico Prophet")
                
                else:  # Promedio Móvil
                    window = st.sidebar.slider("Ventana del promedio", 2, 6, 3)
                    forecast_df, ma = forecast_moving_average(df, window, periods)
                    fig = plot_forecast(df, forecast_df, f"Promedio Móvil ({window} meses)")
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.subheader("Valores Pronosticados")
                    st.dataframe(forecast_df.style.format({'pronostico': '${:.2f}'}))
    
    # tab 4: anomalías
    with tab4:
        st.header("Detección de Anomalías")
        
        threshold = st.sidebar.slider("Umbral (desviaciones estándar)", 1.0, 3.0, 2.0, 0.5)
        
        fig_anomalies, df_anomalies = detect_anomalies(df, threshold)
        st.plotly_chart(fig_anomalies, use_container_width=True)
        
        anomalies = df_anomalies[df_anomalies['anomaly'] == 1]
        
        if len(anomalies) > 0:
            st.warning(f"⚠️ Se detectaron {len(anomalies)} anomalías")
            st.dataframe(anomalies[['ventas']].style.format({'ventas': '${:.2f}'}))
        else:
            st.success("✅ No se detectaron anomalías con el umbral actual")

except FileNotFoundError:
    st.error("❌ No se encontró el archivo de datos")
    st.info("Corré este comando primero:")
    st.code("python generate_data.py")
except Exception as e:
    st.error(f"❌ Error: {str(e)}")
