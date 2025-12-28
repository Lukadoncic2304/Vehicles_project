import pandas as pd 
import plotly.express as px 
import streamlit as st 

st.title('Venta de Vehículos')

car_data = pd.read_csv('vehicles_us.csv')

st.header('Carros disponibles a la venta')

car_data['manufacturer'] = car_data['model'].str.split().str[0]

include_small_manufacturers = st.checkbox(
"Incluye marcas con menos de 1000 anuncios",
    value=True
)

manufacturer_counts = car_data["manufacturer"].value_counts()

if not include_small_manufacturers:
    valid_manufacturers = manufacturer_counts[
        manufacturer_counts >= 1000
    ].index
    df = car_data[car_data["manufacturer"].isin(valid_manufacturers)]

st.dataframe(car_data)

st.header('Relación entre kilometraje y precio')
scatter_button = st.button('Gráfico de Dispersión en Relación con el kilometraje y el precio')

if scatter_button:
    st.write('Gráfico de dispersión (Kilometraje vs Precio)')
    fig = px.scatter(car_data, x = 'odometer', y='price', labels={'odometer':'Kilometraje','price':'Precio'})
    st.plotly_chart(fig, use_container_width=True)
    
st.header('Tipos de vehículos por cada marca')

fig = px.histogram(car_data, x='manufacturer',color='type', labels={'manufacturer':'Marca','count':'Número de Vehículos','type':'Tipo'})
st.plotly_chart(fig, use_container_width=True)

st.header('Relación entre la condición y módelo del vehículo')

fig_2 = px.histogram(car_data, x='model_year', color='condition', labels={'model_year':'Modelo del Vehículo','count':'Número de vehículos','condition':'Condición'})
st.plotly_chart(fig_2, use_container_width=True)

st.header('Comparación de precios entre 2 marcas de vehículos')

manufacturer_1 = st.selectbox('Selecciona la marca', sorted(car_data['manufacturer'].unique()))
manufacturer_2 = st.selectbox('Selecciona la marca', sorted(car_data['manufacturer'].unique()), index=1)

histogram = st.checkbox('Generar histograma')


df_filtered = car_data[car_data["manufacturer"].isin([manufacturer_1, manufacturer_2])]

if histogram:
    st.write('Comparación de Precios entre ambas marcas')
    fig_3 = px.histogram(
    df_filtered,
    x="price",
    color="manufacturer",
    barmode="overlay",
    histnorm="percent" if histogram else None,
    labels={
        "price": "Precio (USD)",
        "count": "Número de Vehículos",
        "manufacturer": "Marca"
    },
    title="Comparación de Precios")
    st.plotly_chart(fig_3)

st.header('Explorador de Vehículos')


st.header('Filtros')

#Slider de precios 
min_price = int(car_data['price'].min())
max_price = int(car_data['price'].max())

price_range = st.slider('Selecciona el rango de precios', min_value=min_price, max_value=max_price, value=(min_price,max_price), step=500)

#Selector de marca de carros 
manufacturer_selector = st.multiselect('Selecciona marca(s)', options=sorted(car_data['manufacturer'].unique()), default=['chevrolet','ford'])

#Filtrado
df_filtered = car_data[(car_data["price"].between(price_range[0], price_range[1])) & (car_data["manufacturer"].isin(manufacturer_selector))]

explorer_button = st.button('Generar')
#Tabla
if explorer_button:
    st.subheader("Vehículos disponibles")
    st.dataframe(
        df_filtered[
        [
            "price",
            "model_year",
            "manufacturer",
            "model",
            "condition",
            "cylinders",
            "fuel",
            "odometer",
            "transmission",
            "type"
        ]
    ],
    use_container_width=True
)