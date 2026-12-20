import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Dashboard Hotel Booking", layout="wide")
st.title("🏨 Dashboard Analisis Hotel Booking Demand")

@st.cache_data
def load_data():
    url = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-02-11/hotels.csv"
    df = pd.read_csv(url)
    df['children'] = df['children'].fillna(0)
    df.drop(columns=['company'], errors='ignore', inplace=True)
    df.drop_duplicates(inplace=True)
    return df

df = load_data()

col1, col2, col3 = st.columns(3)
col1.metric("Total Transaksi", f"{len(df):,}")
col2.metric("Pesanan Sukses", f"{len(df[df['is_canceled']==0]):,}")
col3.metric("Pesanan Dibatalkan", f"{len(df[df['is_canceled']==1]):,}")

st.divider()

st.subheader("1. Jumlah Pemesanan Berdasarkan Jenis Hotel")
fig1, ax1 = plt.subplots(figsize=(7, 3.5))
sns.countplot(data=df, x='hotel', hue='hotel', palette='pastel', legend=False, ax=ax1)
st.pyplot(fig1)

st.subheader("2. Perbandingan Status Pembatalan per Jenis Hotel")
fig2, ax2 = plt.subplots(figsize=(7, 3.5))
sns.countplot(data=df, x='hotel', hue='is_canceled', palette='Set2', ax=ax2)
ax2.legend(title='Status', labels=['Tidak Batal', 'Batal'])
st.pyplot(fig2)

st.subheader("💡 Kesimpulan Utama")
st.info("City Hotel memiliki jumlah pemesanan tertinggi sekaligus tingkat pembatalan paling besar dibandingkan Resort Hotel.")