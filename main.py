import pandas as pd
import plotly.express as px

tabela = pd.read_csv('top50.csv', encoding='latin1')

tabela = tabela.rename(columns={'Beats.Per.Minute' : 'BPM', 'Loudness..dB..' : 'Volume', 'Valence.' : 'Valence'})

tabela = tabela[['BPM', 'Volume', 'Energy', 'Danceability', 'Valence']]

#normalizar BPM e Volume

tabela['BPM'] = tabela['BPM'] / 2 #para todos os valores ficarem numa escala de 0 a 100
tabela['Volume'] = (tabela['Volume'] + 11 ) * 10 #para todos os valores ficarem positivos e numa escala de 0 a 100

tabela_media = tabela.mean()

#Criar gráfico de radar
grafico = px.line_polar(r=tabela_media.values, theta=tabela_media.index, range_r=[0, 100], 
                        line_close=True, title='Atributos das músicas mais tocadas no Spotify')

#Deixar o gráfico mais bonito

grafico.update_traces(fill='toself', line=dict(color='royalblue', width=3))

grafico.update_layout(
    polar=dict(
        radialaxis=dict(showline=False, linewidth=1, gridcolor="lightgray", gridwidth=0.5),
        angularaxis=dict(linewidth=1, gridcolor="lightgray", gridwidth=0.5)
    ),
    paper_bgcolor="white",
    font=dict(size=14)
)

grafico.update_traces(fill='toself', fillcolor='rgba(65,105,225,0.3)')

grafico.update_layout(
    title=dict(text="Radar de Atributos - Top 50 Spotify", x=0.5, xanchor='center', font=dict(size=20))
)

grafico.show()
