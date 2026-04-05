import pandas as pd
import plotly.express as px
import streamlit as st

# título
st.header('Dashboard de veículos')

# carregar dados
car_data = pd.read_csv('vehicles.csv')

# botão histograma
if st.button('Criar histograma'):
    st.write('Histograma da quilometragem')

    fig = px.histogram(
        car_data,
        x='odometer',
        title='Distribuição da quilometragem'
    )

    fig.update_layout(
        xaxis_title='Quilometragem',
        yaxis_title='Quantidade de carros'
    )

    st.plotly_chart(fig)

# botão dispersão
if st.button('Criar gráfico de dispersão'):
    st.write('Preço vs Quilometragem')

    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Relação entre preço e quilometragem'
    )

    fig.update_layout(
        xaxis_title='Quilometragem',
        yaxis_title='Preço'
    )

    st.plotly_chart(fig)