from __future__ import annotations

import json
import time
from typing import Dict, List, Tuple

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Ekraf Sumedang · Executive Dashboard (Kelompok 5)",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Kubus agregat anonim 4-dimensi (51 sel non-nol, total 945 baris; tanpa PII)
RAW_CUBE: List[Dict[str, object]] = [
    {"status_usaha": "CV", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 1},
    {"status_usaha": "CV", "kepemilikan_hki": "Tidak", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "CV", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "CV", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 2},
    {"status_usaha": "CV", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 1},
    {"status_usaha": "CV", "kepemilikan_hki": "Tidak", "pendapatan": "50Jt - 100Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 1},
    {"status_usaha": "Perseroan Terbatas (PT)", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "Perseroan Terbatas (PT)", "kepemilikan_hki": "Tidak", "pendapatan": "50Jt - 100Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 23},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 2},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 2},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 12},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 4},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 3},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 5},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Ya", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Ya", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Ya", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Ya", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
    {"status_usaha": "Perusahaan Perorangan", "kepemilikan_hki": "Ya", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 4},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 2},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Tidak", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 2},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 4},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 2},
    {"status_usaha": "Sanggar atau Perkumpulan", "kepemilikan_hki": "Ya", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 2},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 792},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 6},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 4},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 2},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 3},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 1},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 24},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 4},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 6},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 4},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Negeri", "jumlah": 3},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 2},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Ya", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Ya", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Luar Negeri", "jumlah": 1},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Ya", "pendapatan": "10Jt - 50Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 1},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Ya", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Ya", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
    {"status_usaha": "Tidak Berbadan Usaha", "kepemilikan_hki": "Ya", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 1},
    {"status_usaha": "Yayasan", "kepemilikan_hki": "Tidak", "pendapatan": "0 - 1Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
    {"status_usaha": "Yayasan", "kepemilikan_hki": "Tidak", "pendapatan": "1Jt - 3Jt", "lingkup_pemasaran": "Dalam Provinsi", "jumlah": 1},
    {"status_usaha": "Yayasan", "kepemilikan_hki": "Tidak", "pendapatan": "3Jt - 10Jt", "lingkup_pemasaran": "Dalam Kabupaten", "jumlah": 1},
]

PAGES = [
    "01 · Ringkasan Utama",
    "02 · Rincian per Status",
    "03 · Tabel & Unduh Data",
]

STATUS_ORDER = [
    "Tidak Berbadan Usaha",
    "Perusahaan Perorangan",
    "Sanggar atau Perkumpulan",
    "CV",
    "Yayasan",
    "Perseroan Terbatas (PT)",
]
INCOME_ORDER = ["0 - 1Jt", "1Jt - 3Jt", "3Jt - 10Jt", "10Jt - 50Jt", "50Jt - 100Jt"]
MARKET_ORDER = ["Dalam Kabupaten", "Dalam Provinsi", "Dalam Negeri", "Luar Negeri"]

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
      html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
      .stApp {
        background: radial-gradient(circle at 12% 0%, #e0e7ff 0%, #f8fafc 42%, #f1f5f9 100%);
      }
      .block-container { padding-top: 1.35rem; padding-bottom: 3rem; max-width: 1340px; }
      section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
      }
      section[data-testid="stSidebar"] label,
      section[data-testid="stSidebar"] .stMarkdown,
      section[data-testid="stSidebar"] span { color: #e2e8f0 !important; }
      section[data-testid="stSidebar"] div[data-baseweb="select"] > div,
      section[data-testid="stSidebar"] input {
        background-color: rgba(255, 255, 255, 0.08) !important;
        color: #ffffff !important;
        border-color: rgba(148, 163, 184, 0.35) !important;
      }

      .hero-banner {
        background: linear-gradient(125deg, #0f172a 0%, #1d4ed8 58%, #0f766e 100%);
        border-radius: 20px;
        padding: 1.65rem 1.9rem;
        color: #ffffff;
        box-shadow: 0 20px 45px rgba(15, 23, 42, 0.16);
        margin-bottom: 1.25rem;
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
      }
      .hero-badge {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        background: rgba(255, 255, 255, 0.16);
        border: 1px solid rgba(255, 255, 255, 0.25);
        padding: 0.28rem 0.7rem;
        border-radius: 999px;
        margin-bottom: 0.55rem;
      }
      .hero-title { font-size: 1.85rem; font-weight: 800; letter-spacing: -0.025em; margin: 0; line-height: 1.15; }
      .hero-sub { font-size: 0.9rem; color: #dbeafe; margin-top: 0.4rem; }
      .hero-pills { display: flex; flex-wrap: wrap; gap: 0.45rem; }
      .hero-pill {
        background: rgba(15, 23, 42, 0.45);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 0.5rem 0.85rem;
        font-size: 0.78rem;
        font-weight: 600;
        color: #f8fafc;
      }

      .kpi-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 0.95rem;
        margin-bottom: 1.2rem;
      }
      .kpi-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 1.05rem 1.2rem;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
        position: relative;
        overflow: hidden;
      }
      .kpi-card::before {
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: #0f172a;
      }
      .kpi-card.green::before { background: linear-gradient(90deg, #15803d, #2dd4bf); }
      .kpi-card.violet::before { background: linear-gradient(90deg, #6d28d9, #c084fc); }
      .kpi-card.amber::before { background: linear-gradient(90deg, #b45309, #f59e0b); }
      .kpi-card.blue::before { background: linear-gradient(90deg, #1d4ed8, #38bdf8); }
      .kpi-label { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: #64748b; }
      .kpi-val { font-size: 1.95rem; font-weight: 800; color: #0f172a; font-variant-numeric: tabular-nums; margin-top: 0.25rem; line-height: 1.1; }
      .kpi-chip {
        display: inline-block;
        margin-top: 0.45rem;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        background: #f1f5f9;
        color: #334155;
      }

      .chart-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 0.85rem 1rem 0.35rem;
        box-shadow: 0 10px 28px rgba(15, 23, 42, 0.05);
        margin-bottom: 1rem;
      }
      .audit-banner {
        border-radius: 14px;
        padding: 0.85rem 1.15rem;
        font-size: 0.88rem;
        font-weight: 700;
        border: 1px solid #86efac;
        background: #f0fdf4;
        color: #166534;
        margin-bottom: 0.85rem;
      }
      .audit-banner.warn { border-color: #fcd34d; background: #fffbeb; color: #92400e; }

      @media (max-width: 960px) {
        .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def load_base_df() -> pd.DataFrame:
    df = pd.DataFrame(RAW_CUBE)
    df["jumlah"] = pd.to_numeric(df["jumlah"], errors="coerce").fillna(0).astype(int)
    df["status_data"] = "Normal (945 baris)"
    return df


def apply_edge_case(df: pd.DataFrame, mode: str) -> Tuple[pd.DataFrame, str]:
    if mode == "Normal":
        return df.copy(), "Data penuh (945 pelaku, tanpa data pribadi)."
    if mode == "Kosong (0 baris)":
        return df.iloc[0:0].copy(), "Simulasi data kosong: angka aman di 0 tanpa error."
    if mode == "Nol semua":
        d = df.copy()
        d["jumlah"] = 0
        return d, "Simulasi nilai nol: persentase aman di 0,0%."
    if mode == "Ekstrem (outlier)":
        d = df.copy()
        d.loc[d.index[0], "jumlah"] = 50000
        return d, "Simulasi angka sangat besar: 1 kategori dinaikkan ke 50.000."
    if mode == "Periode parsial":
        d = df.iloc[:15].copy()
        d["status_data"] = "Sebagian data"
        return d, "Simulasi data sebagian: hanya menampilkan 15 kelompok awal."
    if mode == "Kategori baru + terlambat":
        extra = pd.DataFrame([{
            "status_usaha": "Koperasi Kreatif (Baru)",
            "kepemilikan_hki": "Tidak",
            "pendapatan": "100Jt+ (Baru)",
            "lingkup_pemasaran": "Luar Negeri (Data Susulan)",
            "jumlah": 12,
            "status_data": "Data Susulan / Kategori Baru",
        }])
        return pd.concat([df, extra], ignore_index=True), "Simulasi kategori baru & data susulan (+12 pelaku)."
    return df.copy(), "Data penuh."


def apply_filters(
    df: pd.DataFrame,
    status_sel: List[str],
    hki_sel: List[str],
    market_sel: List[str],
    preset_priority: bool,
) -> pd.DataFrame:
    out = df.copy()
    if status_sel:
        out = out[out["status_usaha"].isin(status_sel)]
    if hki_sel:
        out = out[out["kepemilikan_hki"].isin(hki_sel)]
    if market_sel:
        out = out[out["lingkup_pemasaran"].isin(market_sel)]
    if preset_priority:
        out = out[
            (~out["lingkup_pemasaran"].str.startswith("Dalam Kabupaten"))
            & (out["kepemilikan_hki"] == "Tidak")
        ]
    return out


def safe_pct(part: int, total: int) -> float:
    return (part / total * 100.0) if total > 0 else 0.0


def style_fig(fig: go.Figure, height: int = 320) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=12, r=16, t=46, b=14),
        title_font=dict(family="Plus Jakarta Sans, sans-serif", size=15, color="#0f172a"),
        font=dict(family="Plus Jakarta Sans, sans-serif", size=12, color="#334155"),
        dragmode=False,
    )
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


def build_charts(df_f: pd.DataFrame) -> Tuple[go.Figure, go.Figure, go.Figure, go.Figure]:
    total = int(df_f["jumlah"].sum()) if len(df_f) else 0

    g_status = (
        df_f.groupby("status_usaha", as_index=False)["jumlah"].sum().sort_values("jumlah", ascending=True)
        if len(df_f) else pd.DataFrame(columns=["status_usaha", "jumlah"])
    )
    g_status["pct"] = g_status["jumlah"].apply(lambda x: safe_pct(int(x), total))
    fig_status = px.bar(
        g_status, x="jumlah", y="status_usaha", orientation="h",
        title="1. Jumlah Pelaku berdasarkan Status Usaha",
        labels={"status_usaha": "", "jumlah": "Jumlah Pelaku"},
        color_discrete_sequence=["#0f766e"], custom_data=["pct"],
    )
    fig_status.update_traces(
        marker_cornerradius=8,
        hovertemplate="<b>%{y}</b><br>Jumlah: %{x:,} pelaku<br>Porsi: %{customdata[0]:.1f}%<extra></extra>",
    )
    style_fig(fig_status, 320)

    g_hki = (
        df_f.groupby("kepemilikan_hki", as_index=False)["jumlah"].sum()
        if len(df_f) else pd.DataFrame(columns=["kepemilikan_hki", "jumlah"])
    )
    fig_hki = px.pie(
        g_hki, names="kepemilikan_hki", values="jumlah", hole=0.64,
        title="2. Perbandingan Kepemilikan HKI",
        color="kepemilikan_hki",
        color_discrete_map={"Tidak": "#6d28d9", "Ya": "#c4b5fd"},
    )
    fig_hki.update_traces(
        textposition="inside", textinfo="percent",
        hovertemplate="<b>HKI: %{label}</b><br>Jumlah: %{value:,} pelaku<br>Porsi: %{percent}<extra></extra>",
    )
    style_fig(fig_hki, 320)
    fig_hki.update_layout(legend=dict(orientation="h", yanchor="bottom", y=-0.16, xanchor="center", x=0.5))

    g_inc = (
        df_f.groupby("pendapatan", as_index=False)["jumlah"].sum()
        if len(df_f) else pd.DataFrame(columns=["pendapatan", "jumlah"])
    )
    g_inc["pct"] = g_inc["jumlah"].apply(lambda x: safe_pct(int(x), total))
    fig_inc = px.bar(
        g_inc, x="pendapatan", y="jumlah",
        title="3. Kelompok Pendapatan per Bulan",
        labels={"pendapatan": "", "jumlah": "Jumlah Pelaku"},
        color_discrete_sequence=["#b45309"], custom_data=["pct"],
    )
    fig_inc.update_traces(
        marker_cornerradius=8,
        hovertemplate="<b>%{x}</b><br>Jumlah: %{y:,} pelaku<br>Porsi: %{customdata[0]:.1f}%<extra></extra>",
    )
    fig_inc.update_xaxes(categoryorder="array", categoryarray=INCOME_ORDER)
    style_fig(fig_inc, 320)

    g_mkt = (
        df_f.groupby("lingkup_pemasaran", as_index=False)["jumlah"].sum()
        if len(df_f) else pd.DataFrame(columns=["lingkup_pemasaran", "jumlah"])
    )
    g_mkt["pct"] = g_mkt["jumlah"].apply(lambda x: safe_pct(int(x), total))
    fig_mkt = px.bar(
        g_mkt, x="lingkup_pemasaran", y="jumlah",
        title="4. Jangkauan Pasar Produk",
        labels={"lingkup_pemasaran": "", "jumlah": "Jumlah Pelaku"},
        color_discrete_sequence=["#1d4ed8"], custom_data=["pct"],
    )
    fig_mkt.update_traces(
        marker_cornerradius=8,
        hovertemplate="<b>%{x}</b><br>Jumlah: %{y:,} pelaku<br>Porsi: %{customdata[0]:.1f}%<extra></extra>",
    )
    fig_mkt.update_xaxes(categoryorder="array", categoryarray=MARKET_ORDER)
    style_fig(fig_mkt, 320)

    return fig_status, fig_hki, fig_inc, fig_mkt


def trigger_drill_through(selected_status: str) -> None:
    st.session_state.pending_page = PAGES[2]
    if selected_status != "Semua":
        st.session_state.pending_status_sel = [selected_status]


PLOT_CFG = {"displayModeBar": False, "scrollZoom": False}

t0 = time.perf_counter()
base_df = load_base_df()

if "pending_page" in st.session_state:
    st.session_state.page_radio = st.session_state.pop("pending_page")
if "pending_status_sel" in st.session_state:
    st.session_state.status_sel = st.session_state.pop("pending_status_sel")
if "page_radio" not in st.session_state:
    st.session_state.page_radio = PAGES[0]
if "status_sel" not in st.session_state:
    st.session_state.status_sel = []

st.markdown(
    """
    <div class="hero-banner">
      <div>
        <div class="hero-badge">Kelompok 5 · Sistem Informasi UNSAP</div>
        <h1 class="hero-title">Ekonomi Kreatif Kabupaten Sumedang</h1>
        <div class="hero-sub">Ringkasan 945 pelaku usaha (tanpa data pribadi) · 3 halaman saling terhubung</div>
      </div>
      <div class="hero-pills">
        <div class="hero-pill">4 Grafik Utama</div>
        <div class="hero-pill">3 Filter + Preset</div>
        <div class="hero-pill">Ramah Layar HP</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("### Menu Halaman")
    page = st.radio("Navigasi", PAGES, key="page_radio", label_visibility="collapsed")
    st.divider()
    st.markdown("### Saring Data")
    status_options = sorted(
        base_df["status_usaha"].unique().tolist(),
        key=lambda x: (x not in STATUS_ORDER, STATUS_ORDER.index(x) if x in STATUS_ORDER else 999, x),
    )
    status_sel = st.multiselect("Status badan usaha", status_options, key="status_sel")
    hki_sel = st.multiselect("Kepemilikan HKI", ["Tidak", "Ya"], default=[])
    market_options = sorted(
        base_df["lingkup_pemasaran"].unique().tolist(),
        key=lambda x: (x not in MARKET_ORDER, MARKET_ORDER.index(x) if x in MARKET_ORDER else 999, x),
    )
    market_sel = st.multiselect("Jangkauan pasar", market_options, default=[])
    preset_priority = st.checkbox("Preset: Prioritas HKI Luar Kabupaten", value=False)
    st.divider()
    edge_mode = st.selectbox(
        "Simulasi Kondisi Data",
        ["Normal", "Kosong (0 baris)", "Nol semua", "Ekstrem (outlier)", "Periode parsial", "Kategori baru + terlambat"],
        help="Untuk menguji apakah angka dan grafik tetap aman saat menerima kondisi data khusus.",
    )

df_edge, edge_note = apply_edge_case(base_df, edge_mode)
df_f = apply_filters(df_edge, status_sel, hki_sel, market_sel, preset_priority)

batch_total = int(df_edge["jumlah"].sum()) if len(df_edge) else 0
total_f = int(df_f["jumlah"].sum()) if len(df_f) else 0
tbu_f = int(df_f.loc[df_f["status_usaha"] == "Tidak Berbadan Usaha", "jumlah"].sum()) if len(df_f) else 0
no_hki_f = int(df_f.loc[df_f["kepemilikan_hki"] == "Tidak", "jumlah"].sum()) if len(df_f) else 0
outside_no_hki_f = int(
    df_f.loc[(~df_f["lingkup_pemasaran"].str.startswith("Dalam Kabupaten")) & (df_f["kepemilikan_hki"] == "Tidak"), "jumlah"].sum()
) if len(df_f) else 0

st.caption(f"Status data: {edge_note}")

st.markdown(
    f"""
    <div class="kpi-grid">
      <div class="kpi-card blue">
        <div class="kpi-label">Total Pelaku</div>
        <div class="kpi-val">{total_f:,}</div>
        <div class="kpi-chip">{safe_pct(total_f, max(batch_total, 1)):.1f}% dari seluruh data</div>
      </div>
      <div class="kpi-card green">
        <div class="kpi-label">Belum Berbadan Usaha</div>
        <div class="kpi-val">{tbu_f:,}</div>
        <div class="kpi-chip">{safe_pct(tbu_f, total_f):.1f}% dari hasil saring</div>
      </div>
      <div class="kpi-card violet">
        <div class="kpi-label">Belum Punya HKI</div>
        <div class="kpi-val">{no_hki_f:,}</div>
        <div class="kpi-chip">{safe_pct(no_hki_f, total_f):.1f}% dari hasil saring</div>
      </div>
      <div class="kpi-card amber">
        <div class="kpi-label">Prioritas HKI Luar Kab.</div>
        <div class="kpi-val">{outside_no_hki_f:,}</div>
        <div class="kpi-chip">Jual luar kab. tanpa HKI</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if page == PAGES[0]:
    fig_status, fig_hki, fig_inc, fig_mkt = build_charts(df_f)
    r1, r2 = st.columns(2)
    with r1:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_status, use_container_width=True, config=PLOT_CFG)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_inc, use_container_width=True, config=PLOT_CFG)
        st.markdown("</div>", unsafe_allow_html=True)
    with r2:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_hki, use_container_width=True, config=PLOT_CFG)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_mkt, use_container_width=True, config=PLOT_CFG)
        st.markdown("</div>", unsafe_allow_html=True)

    sum_status = int(df_f.groupby("status_usaha")["jumlah"].sum().sum()) if len(df_f) else 0
    sum_hki = int(df_f.groupby("kepemilikan_hki")["jumlah"].sum().sum()) if len(df_f) else 0
    sum_mkt = int(df_f.groupby("lingkup_pemasaran")["jumlah"].sum().sum()) if len(df_f) else 0
    consistent = total_f == sum_status == sum_hki == sum_mkt
    cls = "audit-banner" if consistent else "audit-banner warn"
    st.markdown(
        f'<div class="{cls}">Cek Kesesuaian Angka: Total={total_f:,} · '
        f'Status={sum_status:,} · HKI={sum_hki:,} · Pasar={sum_mkt:,} → '
        f'{"SESUAI" if consistent else "PERLU CEK"}</div>',
        unsafe_allow_html=True,
    )

    with st.expander("Panduan Singkat Istilah & Angka (Kamus Metrik)"):
        st.markdown(
            "- **Total Pelaku:** Banyaknya pelaku ekonomi kreatif yang sedang ditampilkan sesuai filter.\n"
            "- **Belum Berbadan Usaha:** Pelaku yang belum memiliki badan hukum usaha resmi seperti CV atau PT (sekitar 857 dari 945 pelaku).\n"
            "- **Belum Punya HKI:** Pelaku yang produk/mereknya belum terdaftar Hak Kekayaan Intelektual (sekitar 929 dari 945 pelaku).\n"
            "- **Prioritas HKI Luar Kab.:** Pelaku yang sudah menjual ke luar Kabupaten Sumedang tetapi belum punya HKI (59 pelaku) — disarankan jadi sasaran utama pendampingan."
        )

elif page == PAGES[1]:
    st.markdown("### Rincian Pendapatan & Jangkauan Pasar per Status Usaha")
    drill_opts = ["Semua"] + sorted(df_f["status_usaha"].unique().tolist()) if len(df_f) else ["Semua"]
    c_sel, c_btn = st.columns([3, 1])
    with c_sel:
        selected_status = st.selectbox("Pilih status usaha untuk melihat rincian", drill_opts, key="drill_status")
    with c_btn:
        st.write("")
        st.button(
            "Lihat Data di Tabel →",
            use_container_width=True,
            on_click=trigger_drill_through,
            args=(selected_status,),
        )
    st.caption("Klik tombol di kanan untuk langsung membuka rincian baris dari status yang dipilih pada halaman Tabel & Unduh Data.")

    df_drill = df_f if selected_status == "Semua" else df_f[df_f["status_usaha"] == selected_status]
    st.write(f"Jumlah pelaku pada rincian ini: **{int(df_drill['jumlah'].sum()):,}** pelaku")

    if len(df_drill):
        pivot = pd.pivot_table(
            df_drill, values="jumlah", index="pendapatan", columns="lingkup_pemasaran", aggfunc="sum", fill_value=0
        )
        fig_hm = px.imshow(
            pivot, text_auto=True, aspect="auto",
            title=f"Sebaran Pendapatan vs Jangkauan Pasar ({selected_status})",
            color_continuous_scale="Blues",
        )
        style_fig(fig_hm, 350)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_hm, use_container_width=True, config=PLOT_CFG)
        st.markdown("</div>", unsafe_allow_html=True)
        st.dataframe(pivot, use_container_width=True)
    else:
        st.warning("Tidak ada data untuk pilihan status ini.")

else:
    st.markdown("### Tabel Ringkasan & Unduh Data")
    st.dataframe(df_f, use_container_width=True, hide_index=True)
    st.download_button(
        label="Unduh CSV Data Terfilter",
        data=df_f.to_csv(index=False).encode("utf-8-sig"),
        file_name="data_ekraf_sumedang_terfilter.csv",
        mime="text/csv",
    )

    with st.expander("Catatan Privasi & Kualitas Data"):
        st.markdown(
            "- **Tanpa Data Pribadi:** Nama lengkap, NIK, nomor telepon, email, dan alamat telah dihapus sebelum data ditampilkan di dashboard.\n"
            "- **Catatan Sumber Data:** Terdapat 1 data historis yang perlu dikonfirmasi ulang oleh dinas (`id_pelaku = 927` tercatat belum punya HKI tetapi memiliki 2 karya HKI).\n"
            "- **Ringkasan Tampilan Aktif:** `" + json.dumps({"baris_tampil": int(len(df_f)), "total_pelaku": total_f}) + "`"
        )

elapsed_ms = (time.perf_counter() - t0) * 1000
st.caption(f"Waktu muat halaman: {elapsed_ms:.1f} ms")