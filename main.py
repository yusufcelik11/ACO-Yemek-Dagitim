import streamlit as st
import numpy as np
import pandas as pd
import folium
from streamlit_folium import st_folium
from aco import aco

st.set_page_config(page_title="ACO Yemek Dagitimi", layout="wide")

st.title("Karınca Kolonisi Algoritması")
st.subheader("Konya Öğrenci Yurtları Yemek Dağıtımı")

df = pd.read_csv("yurtlar.csv")
mesafe = np.load("mesafe_matrisi.npy")

st.sidebar.header("Algoritma Parametreleri")

karinca = st.sidebar.slider("Karınca Sayısı", 10, 100, 30)
iterasyon = st.sidebar.slider("İterasyon Sayısı", 10, 300, 100)
alfa = st.sidebar.slider("Alfa", 0.1, 5.0, 1.0)
beta = st.sidebar.slider("Beta", 0.1, 5.0, 3.0)
buharlasma = st.sidebar.slider("Buharlaşma", 0.1, 0.9, 0.5)

st.metric("Yurt Sayısı", len(df))

with st.expander("Yurt Bilgileri"):
    st.dataframe(df)

with st.expander("Mesafe Matrisi"):
    st.dataframe(pd.DataFrame(mesafe).round(2))

if st.sidebar.button("Algoritmayı Başlat"):
    st.session_state["sonuc"] = aco(
        mesafe, karinca, iterasyon,
        alfa, beta, buharlasma
    )

if "sonuc" in st.session_state:
    rota, toplam, gecmis = st.session_state["sonuc"]

    st.metric("En İyi Mesafe", f"{toplam:.2f} km")

    st.subheader("İterasyon Grafiği")
    st.line_chart(gecmis)

    st.subheader("Ziyaret Sırası")
    st.dataframe(df.iloc[rota].reset_index(drop=True))

    harita = folium.Map(
        location=[df.Enlem.mean(), df.Boylam.mean()],
        zoom_start=12
    )

    for i, k in enumerate(rota[:-1]):
        folium.Marker(
            [df.iloc[k].Enlem, df.iloc[k].Boylam],
            tooltip=f"{i+1}. {df.iloc[k].Yurt}"
        ).add_to(harita)

    folium.PolyLine(
        [[df.iloc[k].Enlem, df.iloc[k].Boylam] for k in rota],
        color="blue",
        weight=4
    ).add_to(harita)

    st.subheader("Dağıtım Rotası")
    st.caption("Çizgiler ziyaret sırasını gösterir.")
    st_folium(harita, width=1000, height=500)
