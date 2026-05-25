Crypto Dashboard en Tiempo Real

Un panel de control interactivo construido puramente en Python con Streamlit. Este dashboard consume la API pública de CoinCap para mostrar información en tiempo real sobre el mercado de criptomonedas.

Es ideal para visualizar métricas, tablas de datos y gráficos sin necesidad de escribir código Frontend complejo. Además, cuenta con un sistema de resiliencia (fallback) que muestra datos de prueba si la API externa falla.

Tecnologías utilizadas

Python 3.x

Streamlit: Framework para crear aplicaciones web de datos al instante.

Pandas: Para manipulación y limpieza de los datos JSON.

Requests: Para consumir la API REST de CoinCap.

Características

Visualización de las Top 3 criptomonedas con métricas destacadas (precio y variación 24h).

Gráfico de barras interactivo comparando precios.

Tabla detallada con el Top de activos del mercado.

Sistema de Fallback: Si hay problemas de red o saturación de la API, la aplicación no se rompe, sino que muestra datos mockeados para mantener la funcionalidad visual.

Refresco de datos almacenados en caché para optimizar las peticiones.