import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import sys

st.set_page_config(
    page_title="Dashboard IMDb Interactivo",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(180deg, #0f1419 0%, #1a1f2e 50%, #0f1419 100%);
        background-attachment: fixed;
    }
    
    .stApp {
        background: transparent;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em;
    }
    
    h1 {
        font-size: 3rem !important;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem !important;
    }
    
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        color: #667eea;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 0.9rem;
        color: #a0aec0 !important;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    div[data-testid="stMetric"] {
        background: rgba(102, 126, 234, 0.1);
        padding: 1.5rem;
        border-radius: 16px;
        border: 1px solid rgba(102, 126, 234, 0.2);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    
    .movie-card {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.8rem 0;
        border-left: 4px solid #667eea;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    .movie-card:hover {
        transform: translateX(8px);
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
        border-left-width: 6px;
    }
    
    .rank-badge {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: 700;
        display: inline-block;
        margin-right: 12px;
        font-size: 0.9rem;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    .movie-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0.5rem 0;
    }
    
    .movie-details {
        color: #a0aec0;
        font-size: 0.95rem;
        font-weight: 400;
    }
    
    .stSelectbox label, .stMultiSelect label, .stSlider label, .stRadio label, .stNumberInput label {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .stSelectbox, .stMultiSelect, .stSlider, .stRadio, .stNumberInput {
        background: rgba(26, 31, 46, 0.6);
        border-radius: 8px;
        padding: 0.5rem;
    }
    
    div[data-baseweb="select"] > div {
        background-color: rgba(26, 31, 46, 0.8) !important;
        border-color: rgba(102, 126, 234, 0.3) !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(26, 31, 46, 0.6);
        padding: 0.5rem;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        color: #a0aec0;
        font-weight: 600;
        border-radius: 8px;
        padding: 0.8rem 1.5rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
    }
    
    .caption-text {
        color: #718096;
        font-size: 0.9rem;
        font-style: italic;
        margin-top: 0.5rem;
    }
    
    hr {
        border-color: rgba(102, 126, 234, 0.2) !important;
        margin: 2rem 0 !important;
    }
    
    section[data-testid="stSidebar"] > div {
        background: rgba(15, 20, 25, 0.95);
        backdrop-filter: blur(10px);
    }
    
    .stMarkdown {
        color: #e2e8f0;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data(show_spinner=True)
def load_data():
    path = r"C:\Users\DAVIDOmenlap\Desktop\Blanquita_2\danu\imdb_clean.csv"
    df = pd.read_csv(path)
    return df

col_logo, col_titulo = st.columns([1, 5])

with col_logo:
    try:
        logo_path = r"C:\Users\DAVIDOmenlap\Desktop\Blanquita_2\danu\ccb8ca_3adf68162ca64b558fb26929c17f32d7~mv2.png"
        st.image(logo_path, width=120)
    except:
        st.markdown("**LOGO**")

with col_titulo:
    st.title("Dashboard IMDb Interactivo")
    st.markdown("### Análisis Cinematográfico de Alto Nivel - David Acuña")

df_clean = load_data()

year_column = None
if 'anio' in df_clean.columns:
    year_column = 'anio'
elif 'startYear' in df_clean.columns:
    year_column = 'startYear'
elif 'año' in df_clean.columns:
    year_column = 'año'
elif 'anio_estreno' in df_clean.columns:
    year_column = 'anio_estreno'

title_column = None
if 'titulo' in df_clean.columns:
    title_column = 'titulo'
elif 'primaryTitle' in df_clean.columns:
    title_column = 'primaryTitle'
elif 'title' in df_clean.columns:
    title_column = 'title'

required_columns = ['decada_label', 'genero_principal', 'average_rating', 'score_popularidad', 'tconst']
missing_columns = [col for col in required_columns if col not in df_clean.columns]

if missing_columns:
    st.error(f"Faltan columnas requeridas en el dataset: {', '.join(missing_columns)}")
    st.info(f"Columnas disponibles: {', '.join(df_clean.columns.tolist())}")
    st.stop()

if not title_column:
    st.error("No se encontró columna de título en el dataset")
    st.info(f"Columnas disponibles: {', '.join(df_clean.columns.tolist())}")
    st.stop()

st.sidebar.header("FILTROS DE BÚSQUEDA")
st.sidebar.markdown("---")

decadas_disponibles = sorted(df_clean["decada_label"].unique())
decadas_seleccionadas = st.sidebar.multiselect(
    "Décadas",
    options=decadas_disponibles,
    default=decadas_disponibles
)

generos_disponibles = sorted(df_clean["genero_principal"].dropna().unique())
generos_seleccionados = st.sidebar.multiselect(
    "Géneros",
    options=generos_disponibles,
    default=generos_disponibles[:10] if len(generos_disponibles) > 10 else generos_disponibles
)

rating_min, rating_max = st.sidebar.slider(
    "Rango de Rating",
    min_value=float(df_clean["average_rating"].min()),
    max_value=float(df_clean["average_rating"].max()),
    value=(float(df_clean["average_rating"].min()), float(df_clean["average_rating"].max())),
    step=0.1
)

st.sidebar.markdown("---")
st.sidebar.subheader("CONFIGURACIÓN DE DISPLAY")
display_options = st.sidebar.radio(
    "Películas a mostrar",
    options=["Top 50", "Top 100", "Personalizado"]
)

if display_options == "Personalizado":
    num_peliculas = st.sidebar.number_input(
        "Número de películas",
        min_value=1,
        max_value=500,
        value=50,
        step=10
    )
else:
    num_peliculas = 50 if display_options == "Top 50" else 100

df_filtrado = df_clean[
    (df_clean["decada_label"].isin(decadas_seleccionadas)) &
    (df_clean["genero_principal"].isin(generos_seleccionados)) &
    (df_clean["average_rating"] >= rating_min) &
    (df_clean["average_rating"] <= rating_max)
]

st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

total_peliculas = len(df_filtrado)
rating_prom = df_filtrado["average_rating"].mean()
rating_std = df_filtrado["average_rating"].std()
score_pop_total = df_filtrado["score_popularidad"].sum()

col1.metric("Total de Películas", f"{total_peliculas:,.0f}")
col2.metric("Rating Promedio", f"{rating_prom:,.2f}")
col3.metric("Desviación Estándar", f"{rating_std:,.2f}")
col4.metric("Score Popularidad", f"{score_pop_total:,.0f}")

st.markdown("---")

plt.style.use('dark_background')
plt.rcParams['figure.facecolor'] = '#1a1f2e'
plt.rcParams['axes.facecolor'] = '#0f1419'
plt.rcParams['axes.edgecolor'] = '#4a5568'
plt.rcParams['axes.labelcolor'] = '#e2e8f0'
plt.rcParams['text.color'] = '#e2e8f0'
plt.rcParams['xtick.color'] = '#a0aec0'
plt.rcParams['ytick.color'] = '#a0aec0'
plt.rcParams['grid.color'] = '#2d3748'
plt.rcParams['grid.alpha'] = 0.3

color_palette = ['#4a5568', '#718096', '#667eea', '#a0aec0', '#cbd5e0']

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Análisis General",
    "Top Películas Globales",
    "Top por Año",
    "Top por Género",
    "Visualizaciones Avanzadas"
])

with tab1:
    st.header("Análisis General de Películas")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("Películas por Década")
        decade_count = df_filtrado.groupby("decada_label")["tconst"].count().sort_index()
        
        fig1, ax1 = plt.subplots(figsize=(10, 6))
        bars = ax1.bar(decade_count.index, decade_count.values, 
                      color='#718096', edgecolor='#4a5568', linewidth=1.5, alpha=0.85)
        ax1.set_xlabel("Década", fontsize=12, fontweight='600', color='#e2e8f0')
        ax1.set_ylabel("Cantidad de películas", fontsize=12, fontweight='600', color='#e2e8f0')
        ax1.set_title("Número de Películas por Década", fontsize=14, fontweight='700', 
                     pad=20, color='#ffffff')
        ax1.grid(axis='y', alpha=0.2, linestyle='--', color='#4a5568')
        ax1.spines['top'].set_visible(False)
        ax1.spines['right'].set_visible(False)
        plt.xticks(rotation=45, ha='right')
        
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height):,}',
                    ha='center', va='bottom', fontsize=9, fontweight='600', color='#e2e8f0')
        
        plt.tight_layout()
        st.pyplot(fig1)
        st.markdown('<p class="caption-text">La producción cinematográfica aumenta en décadas recientes gracias al cine digital.</p>', 
                   unsafe_allow_html=True)
    
    with col_b:
        st.subheader("Rating Promedio por Década")
        rating_decade = df_filtrado.groupby("decada_label")["average_rating"].mean().sort_index()
        
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        bars2 = ax2.bar(rating_decade.index, rating_decade.values, 
                       color='#667eea', edgecolor='#4a5568', linewidth=1.5, alpha=0.85)
        ax2.set_xlabel("Década", fontsize=12, fontweight='600', color='#e2e8f0')
        ax2.set_ylabel("Rating promedio", fontsize=12, fontweight='600', color='#e2e8f0')
        ax2.set_title("Rating Promedio por Década", fontsize=14, fontweight='700', 
                     pad=20, color='#ffffff')
        ax2.set_ylim(0, 10)
        ax2.grid(axis='y', alpha=0.2, linestyle='--', color='#4a5568')
        ax2.spines['top'].set_visible(False)
        ax2.spines['right'].set_visible(False)
        plt.xticks(rotation=45, ha='right')
        
        for bar in bars2:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.2f}',
                    ha='center', va='bottom', fontsize=9, fontweight='600', color='#e2e8f0')
        
        plt.tight_layout()
        st.pyplot(fig2)
        st.markdown('<p class="caption-text">Estabilidad del rating alrededor de 6-7 puntos en todas las décadas.</p>', 
                   unsafe_allow_html=True)
    
    st.markdown("---")
    
    col_c, col_d = st.columns(2)
    
    with col_c:
        st.subheader("Top 10 Géneros por Rating")
        genre_rating = df_filtrado.groupby("genero_principal")["average_rating"].mean().sort_values(ascending=True).tail(10)
        
        fig3, ax3 = plt.subplots(figsize=(10, 6))
        bars3 = ax3.barh(genre_rating.index, genre_rating.values, 
                        color='#a0aec0', edgecolor='#4a5568', linewidth=1.5, alpha=0.85)
        ax3.set_xlabel("Rating promedio", fontsize=12, fontweight='600', color='#e2e8f0')
        ax3.set_ylabel("Género", fontsize=12, fontweight='600', color='#e2e8f0')
        ax3.set_title("Rating Promedio por Género (Top 10)", fontsize=14, fontweight='700', 
                     pad=20, color='#ffffff')
        ax3.set_xlim(0, 10)
        ax3.grid(axis='x', alpha=0.2, linestyle='--', color='#4a5568')
        ax3.spines['top'].set_visible(False)
        ax3.spines['right'].set_visible(False)
        
        for bar in bars3:
            width = bar.get_width()
            ax3.text(width + 0.1, bar.get_y() + bar.get_height()/2.,
                    f'{width:.2f}',
                    ha='left', va='center', fontsize=9, fontweight='600', color='#e2e8f0')
        
        plt.tight_layout()
        st.pyplot(fig3)
        st.markdown('<p class="caption-text">Los géneros narrativos tienden a recibir mejores evaluaciones.</p>', 
                   unsafe_allow_html=True)
    
    with col_d:
        st.subheader("Distribución de Ratings")
        bins = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        labels = ["1-2", "2-3", "3-4", "4-5", "5-6", "6-7", "7-8", "8-9", "9-10"]
        df_filtrado_copy = df_filtrado.copy()
        df_filtrado_copy["rating_rango"] = pd.cut(df_filtrado_copy["average_rating"], 
                                                   bins=bins, labels=labels, include_lowest=True)
        rating_dist = df_filtrado_copy.groupby("rating_rango")["tconst"].count().reindex(labels, fill_value=0)
        
        fig4, ax4 = plt.subplots(figsize=(10, 6))
        bars4 = ax4.barh(rating_dist.index, rating_dist.values, 
                        color='#cbd5e0', edgecolor='#4a5568', linewidth=1.5, alpha=0.85)
        ax4.set_xlabel("Número de películas", fontsize=12, fontweight='600', color='#e2e8f0')
        ax4.set_ylabel("Rango de rating", fontsize=12, fontweight='600', color='#e2e8f0')
        ax4.set_title("Distribución de Ratings", fontsize=14, fontweight='700', 
                     pad=20, color='#ffffff')
        ax4.grid(axis='x', alpha=0.2, linestyle='--', color='#4a5568')
        ax4.spines['top'].set_visible(False)
        ax4.spines['right'].set_visible(False)
        
        for bar in bars4:
            width = bar.get_width()
            if width > 0:
                ax4.text(width + 50, bar.get_y() + bar.get_height()/2.,
                        f'{int(width):,}',
                        ha='left', va='center', fontsize=9, fontweight='600', color='#e2e8f0')
        
        plt.tight_layout()
        st.pyplot(fig4)
        st.markdown('<p class="caption-text">La mayor parte del cine se concentra entre 5 y 7 puntos.</p>', 
                   unsafe_allow_html=True)

with tab2:
    st.header("Top Películas Globales")
    st.markdown(f"#### Mostrando las mejores {num_peliculas} películas por rating y popularidad")
    
    top_global = df_filtrado.nlargest(num_peliculas, ["average_rating", "score_popularidad"])
    
    for idx, (_, pelicula) in enumerate(top_global.iterrows(), 1):
        titulo = pelicula.get(title_column, 'Sin título')
        
        if year_column and pd.notna(pelicula.get(year_column)):
            año = int(pelicula.get(year_column))
        else:
            año = 'N/A'
        
        genero = pelicula.get('genero_principal', 'N/A')
        rating = pelicula.get('average_rating', 0)
        popularidad = pelicula.get('score_popularidad', 0)
        
        st.markdown(f"""
        <div class="movie-card">
            <span class="rank-badge">#{idx}</span>
            <div class="movie-title">{titulo}</div>
            <div class="movie-details">
                Año: {año} | Género: {genero} | Rating: {rating:.2f} | Popularidad: {popularidad:,.0f}
            </div>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.header("Top Películas por Año")
    
    if year_column:
        df_years = df_filtrado[df_filtrado[year_column].notna()].copy()
        años_disponibles = sorted(df_years[year_column].unique(), reverse=True)
        
        if len(años_disponibles) > 0:
            año_seleccionado = st.selectbox("Seleccionar Año", options=años_disponibles)
            
            st.markdown(f"#### Mejores {num_peliculas} películas del año {int(año_seleccionado)}")
            
            top_año = df_years[df_years[year_column] == año_seleccionado].nlargest(
                num_peliculas, ["average_rating", "score_popularidad"]
            )
            
            if len(top_año) > 0:
                for idx, (_, pelicula) in enumerate(top_año.iterrows(), 1):
                    titulo = pelicula.get(title_column, 'Sin título')
                    genero = pelicula.get('genero_principal', 'N/A')
                    rating = pelicula.get('average_rating', 0)
                    popularidad = pelicula.get('score_popularidad', 0)
                    
                    st.markdown(f"""
                    <div class="movie-card">
                        <span class="rank-badge">#{idx}</span>
                        <div class="movie-title">{titulo}</div>
                        <div class="movie-details">
                            Género: {genero} | Rating: {rating:.2f} | Popularidad: {popularidad:,.0f}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.warning(f"No hay películas disponibles para el año {int(año_seleccionado)} con los filtros actuales.")
        else:
            st.warning("No hay años disponibles con los filtros actuales.")
    else:
        st.error("No se encontró columna de año en el dataset.")
        st.info(f"Columnas disponibles: {', '.join(df_clean.columns.tolist())}")

with tab4:
    st.header("Top Películas por Género")
    
    if len(generos_seleccionados) > 0:
        genero_seleccionado = st.selectbox("Seleccionar Género", options=generos_seleccionados)
        
        st.markdown(f"#### Mejores {num_peliculas} películas de {genero_seleccionado}")
        
        top_genero = df_filtrado[df_filtrado["genero_principal"] == genero_seleccionado].nlargest(
            num_peliculas, ["average_rating", "score_popularidad"]
        )
        
        if len(top_genero) > 0:
            for idx, (_, pelicula) in enumerate(top_genero.iterrows(), 1):
                titulo = pelicula.get(title_column, 'Sin título')
                
                if year_column and pd.notna(pelicula.get(year_column)):
                    año = int(pelicula.get(year_column))
                else:
                    año = 'N/A'
                
                rating = pelicula.get('average_rating', 0)
                popularidad = pelicula.get('score_popularidad', 0)
                
                st.markdown(f"""
                <div class="movie-card">
                    <span class="rank-badge">#{idx}</span>
                    <div class="movie-title">{titulo}</div>
                    <div class="movie-details">
                        Año: {año} | Rating: {rating:.2f} | Popularidad: {popularidad:,.0f}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning(f"No hay películas disponibles para el género {genero_seleccionado} con los filtros actuales.")
    else:
        st.warning("No hay géneros seleccionados. Por favor selecciona al menos un género en los filtros.")

with tab5:
    st.header("Visualizaciones Avanzadas")
    
    col_e, col_f = st.columns(2)
    
    with col_e:
        st.subheader("Popularidad Total por Década")
        decade_pop = df_filtrado.groupby("decada_label")["score_popularidad"].sum().sort_index()
        
        fig5, ax5 = plt.subplots(figsize=(10, 6))
        bars5 = ax5.barh(decade_pop.index, decade_pop.values, 
                        color='#718096', edgecolor='#4a5568', linewidth=1.5, alpha=0.85)
        ax5.set_xlabel("Score de popularidad", fontsize=12, fontweight='600', color='#e2e8f0')
        ax5.set_ylabel("Década", fontsize=12, fontweight='600', color='#e2e8f0')
        ax5.set_title("Score de Popularidad por Década", fontsize=14, fontweight='700', 
                     pad=20, color='#ffffff')
        ax5.grid(axis='x', alpha=0.2, linestyle='--', color='#4a5568')
        ax5.spines['top'].set_visible(False)
        ax5.spines['right'].set_visible(False)
        
        for bar in bars5:
            width = bar.get_width()
            ax5.text(width + width*0.02, bar.get_y() + bar.get_height()/2.,
                    f'{int(width):,}',
                    ha='left', va='center', fontsize=9, fontweight='600', color='#e2e8f0')
        
        plt.tight_layout()
        st.pyplot(fig5)
        st.markdown('<p class="caption-text">La popularidad crece aceleradamente en la era digital.</p>', 
                   unsafe_allow_html=True)
    
    with col_f:
        st.subheader("Top 15 Géneros por Cantidad")
        genre_count = df_filtrado.groupby("genero_principal")["tconst"].count().sort_values(ascending=True).tail(15)
        
        fig6, ax6 = plt.subplots(figsize=(10, 6))
        bars6 = ax6.barh(genre_count.index, genre_count.values, 
                        color='#667eea', edgecolor='#4a5568', linewidth=1.5, alpha=0.85)
        ax6.set_xlabel("Número de películas", fontsize=12, fontweight='600', color='#e2e8f0')
        ax6.set_ylabel("Género", fontsize=12, fontweight='600', color='#e2e8f0')
        ax6.set_title("Top 15 Géneros más Populares", fontsize=14, fontweight='700', 
                     pad=20, color='#ffffff')
        ax6.grid(axis='x', alpha=0.2, linestyle='--', color='#4a5568')
        ax6.spines['top'].set_visible(False)
        ax6.spines['right'].set_visible(False)
        
        for bar in bars6:
            width = bar.get_width()
            ax6.text(width + width*0.02, bar.get_y() + bar.get_height()/2.,
                    f'{int(width):,}',
                    ha='left', va='center', fontsize=9, fontweight='600', color='#e2e8f0')
        
        plt.tight_layout()
        st.pyplot(fig6)
        st.markdown('<p class="caption-text">Distribución de películas por género.</p>', 
                   unsafe_allow_html=True)

st.markdown("---")
st.markdown("**Dashboard IMDb Interactivo** | Análisis profesional de datos cinematográficos")

st.markdown("---")
if st.button("Cerrar Dashboard", type="primary", use_container_width=True):
    st.warning("Cerrando el dashboard...")
    st.stop()
    sys.exit()