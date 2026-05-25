# dashboard.py
# Requisitos: pip install streamlit pandas requests

import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Crypto Dashboard", page_icon="📈", layout="wide")

st.title("📈 Dashboard de Criptomonedas en Tiempo Real")
st.markdown("Este dashboard consume datos de la API pública de CoinCap. Incluye un sistema de respaldo si falla la conexión.")

@st.cache_data(ttl=60)
def obtener_datos_crypto():
    url = "https://api.coincap.io/v2/assets?limit=10"
    try:
        # Agregamos timeout=5 para que no espere más de 5 segundos si el internet está lento
        respuesta = requests.get(url, timeout=5)
        respuesta.raise_for_status() 
        datos = respuesta.json()["data"]
        
        df = pd.DataFrame(datos)
        df['priceUsd'] = df['priceUsd'].astype(float)
        df['changePercent24Hr'] = df['changePercent24Hr'].astype(float)
        df['marketCapUsd'] = df['marketCapUsd'].astype(float)
        return df, False # False significa que NO hubo error
        
    except Exception as e:
        # PLAN B: Si no hay internet o falla la API, mostramos datos falsos
        datos_prueba = [
            {"rank": "1", "name": "Bitcoin", "symbol": "BTC", "priceUsd": 64532.10, "changePercent24Hr": 2.45, "marketCapUsd": 1200000000000},
            {"rank": "2", "name": "Ethereum", "symbol": "ETH", "priceUsd": 3450.20, "changePercent24Hr": -1.20, "marketCapUsd": 400000000000},
            {"rank": "3", "name": "Tether", "symbol": "USDT", "priceUsd": 1.00, "changePercent24Hr": 0.01, "marketCapUsd": 90000000000},
            {"rank": "4", "name": "Solana", "symbol": "SOL", "priceUsd": 145.80, "changePercent24Hr": 5.60, "marketCapUsd": 65000000000},
            {"rank": "5", "name": "Binance Coin", "symbol": "BNB", "priceUsd": 590.40, "changePercent24Hr": 0.80, "marketCapUsd": 88000000000}
        ]
        df_prueba = pd.DataFrame(datos_prueba)
        return df_prueba, True # True significa que SI hubo error y usamos el Plan B

# Cargar datos
df_crypto, usando_respaldo = obtener_datos_crypto()

# Mostrar advertencia si estamos usando datos falsos
if usando_respaldo:
    st.warning("⚠️ Hubo un problema conectando a la red. Mostrando datos de prueba temporalmente.")

if not df_crypto.empty:
    st.subheader("Top 3 Criptomonedas por Capitalización")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        moneda1 = df_crypto.iloc[0]
        st.metric(label=f"{moneda1['name']} ({moneda1['symbol']})", 
                  value=f"${moneda1['priceUsd']:,.2f}", 
                  delta=f"{moneda1['changePercent24Hr']:.2f}%")
        
    with col2:
        moneda2 = df_crypto.iloc[1]
        st.metric(label=f"{moneda2['name']} ({moneda2['symbol']})", 
                  value=f"${moneda2['priceUsd']:,.2f}", 
                  delta=f"{moneda2['changePercent24Hr']:.2f}%")
        
    with col3:
        moneda3 = df_crypto.iloc[2]
        st.metric(label=f"{moneda3['name']} ({moneda3['symbol']})", 
                  value=f"${moneda3['priceUsd']:,.2f}", 
                  delta=f"{moneda3['changePercent24Hr']:.2f}%")

    st.divider()

    st.subheader("Comparativa de Precios (Top)")
    datos_grafico = df_crypto[['name', 'priceUsd']].set_index('name')
    st.bar_chart(datos_grafico)

    st.subheader("Datos Detallados")
    df_mostrar = df_crypto[['rank', 'name', 'symbol', 'priceUsd', 'changePercent24Hr', 'marketCapUsd']]
    df_mostrar.columns = ['Ranking', 'Nombre', 'Símbolo', 'Precio (USD)', 'Cambio 24h (%)', 'Capitalización (USD)']
    st.dataframe(df_mostrar, use_container_width=True)