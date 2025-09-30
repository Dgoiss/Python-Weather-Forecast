import streamlit as st
import requests

st.title('🌦️ Consulta de Clima - API Open-Meteo')
st.write('Digite o nome de uma cidade para ver o clima atual e previsão para os próximos dias.')

nome = st.text_input('🌍 Nome da cidade:')
btt = st.button('🔎 Buscar clima')
url = f'https://geocoding-api.open-meteo.com/v1/search?name={nome}'
response = requests.get(url)

if nome and btt:
    if response.status_code == 200:
        st.title(nome)
        dados = response.json()
        resultados = dados.get('results')

        if resultados:
            cidade = resultados[0]
            lat = cidade['latitude']
            lon = cidade['longitude']

            metUrl = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=America%2FBahia'
            metResponse = requests.get(metUrl)

            if metResponse.status_code == 200:
                metDados = metResponse.json()
                metResultados = metDados.get('daily')

                if metResultados:
                    st.subheader('Previsão:')
                    for i in range(len(metResultados['time'])):
                        st.subheader(f'📆 Previsão: {metResultados['time'][i]}')
                        st.write(f'🌞 Máx: {metResultados['temperature_2m_max'][i]}')
                        st.write(f'🧊 Min: {metResultados['temperature_2m_min'][i]}')
                        st.write(f'🌧️ Precipitação: {metResultados['precipitation_sum'][i]}')

                else: st.warning('Erro na busca dos dados metereológicos!')
            else: st.warning(f'Erro na requisição metereológica: {metResponse.status_code}')
        else: st.warning('Erro na busca dos resultados da cidade!')
    else: st.warning(f'Erro na requisição da cidade: {response.status_code}')