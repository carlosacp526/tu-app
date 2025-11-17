import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import StringIO

# Configuración de la página
st.set_page_config(page_title="Dashboard de Estadísticas", layout="wide")

# Título
st.title("🎮 Dashboard de Estadísticas de Jugadores")

# Datos de ejemplo (reemplazar con tu CSV)
data_example = """Ganador,Perdedor,RATIO,Torneo,pokemons Si Fase,Rep,Rep_2,pokemon ve Walkover,Formato,CATEGORIA,Formato_esp,Fase_completa,llave_torneo,llave_cat,llave_unica,ordenardor
Darmanetha,xtososa777,FALSO,1000,5 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,Darmanetha,1
Jffmm,Pandu,FALSO,1000,2 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,Jffmm,1
MAFI001,Edenking,FALSO,1000,1 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,MAFI001Ede,1
Spodoptera,Roncito,FALSO,1000,2 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,SpodopteraR,1
Aikauwu,DiegoCCA,FALSO,1000,3 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,AikauwuDieg,1
D'AllFather,Zek123,FALSO,1000,1 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,D'AllFatherZ,1
Joscake,Edenking,FALSO,1000,2 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,JoscakeEden,1
Sammy Swer,Tronchi,FALSO,1000,1 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,Sammy Swer,1
Darmanetha,Spodoptera,FALSO,1000,3 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,Darmanetha,2
Jffmm,MAFI001,FALSO,1000,5 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,JffmmMAFI0,2
Joscake,Aikauwu,FALSO,1000,2 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,JoscakeAika,2
Sammy Swer,D'AllFather,FALSO,1000,4 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,Sammy Swer,2
Jffmm,Darmanetha,FALSO,1000,5 Eliminatoria,1,1,6,0,DOBLES,ASCENSO,DOU,ascenso dou,1,ASCENSO,JffmmDarma,3
Joscake,D'AllFather,FALSO,1000,1 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso sing,1,ASCENSO,JoscakeD'All,3
Joscake,Jffmm,FALSO,1000,5 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso Fina,1,ASCENSO,JoscakeJffm,4
Joscake,Jffmm,FALSO,1000,3 Eliminatoria,2,2,6,0,DOBLES,ASCENSO,DOU,ascenso Fina,1,ASCENSO,JoscakeJffm,4
Joscake,Jffmm,FALSO,1000,2 Eliminatoria,3,3,6,0,VGC,ASCENSO,VGC,ascenso Fina,1,ASCENSO,JoscakeJffm,4
Joscake,Roy Kasoy,FALSO,1000,3 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,PlayOff,1,ASCENSO,JoscakeRoy M,5
Joscake,Roy Kasoy,FALSO,1000,5 Eliminatoria,2,2,6,0,DOBLES,ASCENSO,DOU,PlayOff,1,ASCENSO,JoscakeRoy M,5
Joscake,Roy Kasoy,FALSO,1000,5 Eliminatoria,3,3,6,0,VGC,ASCENSO,VGC,PlayOff,1,ASCENSO,JoscakeRoy M,5
D'AllFather,MAFI001,FALSO,1000,3 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso bo3,2,ASCENSO,D'AllFatherM,1
Pandu,Tronchi,FALSO,1000,2 Eliminatoria,1,1,6,0,SINGLES,ASCENSO,OU,ascenso bo3,2,ASCENSO,PanduTronch,1"""

# Cargar datos
uploaded_file = st.file_uploader("Sube tu archivo CSV (o usa datos de ejemplo)", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv(StringIO(data_example))
    st.info("📊 Usando datos de ejemplo. Sube tu CSV para ver tus datos reales.")

# Obtener lista de jugadores únicos
jugadores = sorted(list(set(df['Ganador'].unique().tolist() + df['Perdedor'].unique().tolist())))

# Selector de jugador
st.sidebar.header("🎯 Filtros")
jugador_seleccionado = st.sidebar.selectbox("Selecciona un jugador:", jugadores)

# Función para calcular estadísticas del jugador
def calcular_estadisticas(df, jugador):
    # Victorias y derrotas
    victorias = df[df['Ganador'] == jugador]
    derrotas = df[df['Perdedor'] == jugador]
    
    total_partidos = len(victorias) + len(derrotas)
    total_victorias = len(victorias)
    total_derrotas = len(derrotas)
    winrate_general = (total_victorias / total_partidos * 100) if total_partidos > 0 else 0
    
    # Walkovers
    walkovers = len(victorias[victorias['pokemon ve Walkover'] > 0]) + len(derrotas[derrotas['pokemon ve Walkover'] > 0])
    
    # Enfrentamientos por rival
    rivales_dict = {}
    
    for _, row in victorias.iterrows():
        rival = row['Perdedor']
        if rival not in rivales_dict:
            rivales_dict[rival] = {'victorias': 0, 'derrotas': 0}
        rivales_dict[rival]['victorias'] += 1
    
    for _, row in derrotas.iterrows():
        rival = row['Ganador']
        if rival not in rivales_dict:
            rivales_dict[rival] = {'victorias': 0, 'derrotas': 0}
        rivales_dict[rival]['derrotas'] += 1
    
    # Filtrar rivales con más de 3 enfrentamientos
    rivales_frecuentes = []
    for rival, stats in rivales_dict.items():
        total = stats['victorias'] + stats['derrotas']
        if total >= 3:
            winrate = (stats['victorias'] / total * 100) if total > 0 else 0
            rivales_frecuentes.append({
                'Rival': rival,
                'Victorias': stats['victorias'],
                'Derrotas': stats['derrotas'],
                'Total': total,
                'Win Rate (%)': round(winrate, 1)
            })
    
    rivales_frecuentes = sorted(rivales_frecuentes, key=lambda x: x['Total'], reverse=True)
    
    return {
        'total_partidos': total_partidos,
        'victorias': total_victorias,
        'derrotas': total_derrotas,
        'winrate_general': winrate_general,
        'walkovers': walkovers,
        'rivales_frecuentes': rivales_frecuentes,
        'df_victorias': victorias,
        'df_derrotas': derrotas
    }

# Calcular estadísticas
stats = calcular_estadisticas(df, jugador_seleccionado)

# Mostrar métricas principales
st.header(f"📊 Estadísticas de {jugador_seleccionado}")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Partidos Totales", stats['total_partidos'])

with col2:
    st.metric("Victorias", stats['victorias'])

with col3:
    st.metric("Derrotas", stats['derrotas'])

with col4:
    st.metric("Win Rate General", f"{stats['winrate_general']:.1f}%")

with col5:
    st.metric("Walkovers", stats['walkovers'])

# Rivales frecuentes (más de 3 enfrentamientos)
st.header("⚔️ Rivales Enfrentados Más de 3 Veces")

if stats['rivales_frecuentes']:
    df_rivales = pd.DataFrame(stats['rivales_frecuentes'])
    
    # Mostrar tabla
    st.dataframe(df_rivales, use_container_width=True, hide_index=True)
    
    # Gráfico de win rate contra rivales
    fig_rivales = px.bar(df_rivales, 
                         x='Rival', 
                         y='Win Rate (%)',
                         title='Win Rate contra Rivales Frecuentes',
                         color='Win Rate (%)',
                         color_continuous_scale='RdYlGn',
                         text='Win Rate (%)')
    fig_rivales.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    fig_rivales.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_rivales, use_container_width=True)
else:
    st.info("No hay rivales enfrentados más de 3 veces.")

# Gráficos de barras
st.header("📈 Análisis por Formato y Categoría")

col1, col2 = st.columns(2)

with col1:
    # Gráfico: Formato y Categoría
    df_jugador = pd.concat([stats['df_victorias'], stats['df_derrotas']])
    formato_categoria = df_jugador.groupby(['Formato', 'CATEGORIA']).size().reset_index(name='Cantidad')
    
    fig1 = px.bar(formato_categoria, 
                  x='Formato', 
                  y='Cantidad',
                  color='CATEGORIA',
                  title='Partidos por Formato y Categoría',
                  barmode='group',
                  text='Cantidad')
    fig1.update_traces(textposition='outside')
    fig1.update_layout(height=400)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Gráfico: Walkovers y Formato_esp
    walkover_formato = df_jugador.groupby('Formato_esp')['pokemon ve Walkover'].sum().reset_index()
    walkover_formato.columns = ['Formato Específico', 'Walkovers']
    
    fig2 = px.bar(walkover_formato, 
                  x='Formato Específico', 
                  y='Walkovers',
                  title='Walkovers por Formato Específico',
                  color='Walkovers',
                  color_continuous_scale='Reds',
                  text='Walkovers')
    fig2.update_traces(textposition='outside')
    fig2.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig2, use_container_width=True)

# Distribución de partidos por formato específico
st.header("🎯 Distribución de Partidos por Formato Específico")

formato_esp_dist = df_jugador['Formato_esp'].value_counts().reset_index()
formato_esp_dist.columns = ['Formato Específico', 'Cantidad']

fig3 = px.pie(formato_esp_dist, 
              values='Cantidad', 
              names='Formato Específico',
              title='Distribución de Partidos',
              hole=0.4)
fig3.update_traces(textposition='inside', textinfo='percent+label')
st.plotly_chart(fig3, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("💡 **Tip:** Puedes desplegar este dashboard en Streamlit Cloud para compartirlo por link.")
