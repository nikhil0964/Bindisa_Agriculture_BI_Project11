import base64
import html
import os
import random
import textwrap

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_CANDIDATES = [
    os.path.join(BASE_DIR, "bindisa_agriculture_yearly_data.csv"),
    os.path.join(BASE_DIR, "data", "bindisa_agriculture_yearly_data.csv"),
]

def crop_photo_path(filename):
    asset_path = os.path.join(BASE_DIR, "assets", "crops", filename)
    root_path = os.path.join(BASE_DIR, filename)
    return asset_path if os.path.exists(asset_path) else root_path


CROP_PHOTOS = {
    "Wheat": crop_photo_path("wheat.jpg"),
    "Rice": crop_photo_path("rice.jpg"),
    "Soybean": crop_photo_path("soybean.jpg"),
    "Maize": crop_photo_path("maize.jpg"),
    "Cotton": crop_photo_path("cotton.jpg"),
    "Mustard": crop_photo_path("mustard.jpg"),
    "Sugarcane": crop_photo_path("sugarcane.jpg"),
    "Groundnut": crop_photo_path("groundnut.jpg"),
}
HERO_IMAGE = CROP_PHOTOS["Wheat"]

st.set_page_config(
    page_title="Bindisa Agriculture BI Command Center",
    page_icon=":bar_chart:",
    layout="wide",
    initial_sidebar_state="expanded",
)


CUSTOM_CSS = """
<style>
    :root {
        --bg: #070b16;
        --panel: #0e1628;
        --panel-2: #111d33;
        --ink: #edf4ff;
        --muted: #9aa8bd;
        --green: #38bdf8;
        --lime: #22d3ee;
        --gold: #f59e0b;
        --red: #fb7185;
        --line: rgba(148, 163, 184, 0.22);
        --blue: #2563eb;
        --deep: #020617;
    }

    .stApp {
        background:
            radial-gradient(circle at 12% 8%, rgba(37, 99, 235, 0.34), transparent 26rem),
            radial-gradient(circle at 86% 4%, rgba(34, 211, 238, 0.18), transparent 22rem),
            linear-gradient(180deg, #020617 0%, #07111f 46%, #0b1220 100%);
        color: var(--ink);
    }

    section[data-testid="stSidebar"] {
        background:
            radial-gradient(circle at 40% 0%, rgba(56, 189, 248, 0.22), transparent 16rem),
            linear-gradient(180deg, #020617 0%, #07111f 52%, #020617 100%);
        border-right: 1px solid rgba(125, 211, 252, 0.26);
        box-shadow: inset -1px 0 0 rgba(255,255,255,0.04), 16px 0 46px rgba(2,6,23,0.38);
    }

    section[data-testid="stSidebar"] * {
        color: #f5f8f2;
    }

    section[data-testid="stSidebar"] div[data-baseweb="select"] span,
    section[data-testid="stSidebar"] input {
        color: #e5eefc !important;
    }

    .control-title-card {
        margin: 0 0 1rem;
        padding: 1rem 1rem 0.95rem;
        border-radius: 14px;
        background:
            linear-gradient(145deg, rgba(14, 165, 233, 0.20), rgba(15, 23, 42, 0.92)),
            radial-gradient(circle at 85% 10%, rgba(245, 158, 11, 0.22), transparent 8rem);
        border: 1px solid rgba(125, 211, 252, 0.28);
        box-shadow: 0 20px 42px rgba(2, 6, 23, 0.42), inset 0 1px 0 rgba(255,255,255,0.10);
        transform: perspective(900px) rotateX(1.5deg);
    }

    .control-title-card .eyebrow {
        color: #67e8f9;
        font-size: 0.72rem;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 0;
    }

    .control-title-card h2 {
        margin: 0.2rem 0 0;
        font-size: 1.28rem;
        line-height: 1.15;
        color: #f8fafc;
    }

    .control-title-card p {
        margin: 0.45rem 0 0;
        color: #cbd5e1;
        font-size: 0.86rem;
        line-height: 1.35;
    }

    .main-title {
        padding: 1.4rem 1.55rem 1.15rem;
        border: 1px solid rgba(125, 211, 252, 0.28);
        background:
            radial-gradient(circle at 12% 0%, rgba(34, 211, 238, 0.20), transparent 18rem),
            linear-gradient(135deg, rgba(2, 6, 23, 0.98) 0%, rgba(15, 23, 42, 0.96) 42%, rgba(37, 99, 235, 0.88) 100%);
        border-radius: 12px;
        color: white;
        box-shadow: 0 24px 54px rgba(2, 6, 23, 0.52), inset 0 1px 0 rgba(255,255,255,0.10);
        margin-bottom: 1rem;
    }

    .main-title h1 {
        margin: 0;
        font-size: clamp(2rem, 4vw, 3.1rem);
        letter-spacing: 0;
        color: white;
        line-height: 1.05;
    }

    .main-title p {
        margin: 0.35rem 0 0;
        color: rgba(226, 232, 240, 0.88);
        font-size: 1rem;
    }

    div[data-testid="metric-container"] {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.96) 0%, rgba(17, 29, 51, 0.96) 100%);
        border: 1px solid var(--line);
        border-radius: 10px;
        padding: 1rem 1rem;
        box-shadow: 0 14px 32px rgba(2, 6, 23, 0.32);
    }

    div[data-testid="metric-container"] label {
        color: var(--muted) !important;
        font-weight: 700;
    }

    div[data-testid="metric-container"] [data-testid="stMetricValue"] {
        color: var(--ink);
        font-size: 1.55rem;
        font-weight: 800;
    }

    div[data-testid="metric-container"] [data-testid="stMetricDelta"] {
        color: #67e8f9 !important;
    }

    .insight-card {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.97) 0%, rgba(17, 29, 51, 0.97) 100%);
        border: 1px solid var(--line);
        border-left: 5px solid var(--green);
        border-radius: 10px;
        padding: 1rem 1rem;
        box-shadow: 0 12px 28px rgba(2, 6, 23, 0.28);
        min-height: 88px;
        color: var(--ink);
    }

    .insight-card strong {
        color: var(--green);
    }

    .section-note {
        color: var(--muted);
        margin-top: -0.5rem;
        margin-bottom: 0.75rem;
    }

    div[data-testid="stTabs"] button {
        font-weight: 800;
        color: #dbeafe;
    }

    div[data-testid="stTabs"] button[aria-selected="true"] {
        color: #67e8f9;
        border-bottom-color: #38bdf8;
    }

    .stDataFrame {
        border: 1px solid var(--line);
        border-radius: 10px;
        overflow: hidden;
    }

    .crop-photo-card {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.98) 0%, rgba(17, 29, 51, 0.98) 100%);
        border: 1px solid var(--line);
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 18px 38px rgba(2, 6, 23, 0.44), inset 0 1px 0 rgba(255,255,255,0.06);
        margin-bottom: 0.85rem;
        transform: perspective(900px) rotateX(1.2deg);
    }

    .crop-photo-card img {
        width: 100%;
        height: 230px;
        object-fit: cover;
        display: block;
    }

    .crop-photo-card .body {
        padding: 0.75rem 0.85rem 0.9rem;
    }

    .crop-photo-card .crop-name {
        font-size: 1.05rem;
        font-weight: 900;
        color: var(--green);
        margin-bottom: 0.15rem;
    }

    .crop-photo-card .crop-meta {
        color: var(--muted);
        font-size: 0.86rem;
        line-height: 1.35;
    }

    .profile-photo {
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid var(--line);
        box-shadow: 0 18px 42px rgba(2, 6, 23, 0.48);
        margin-bottom: 1rem;
    }

    .profile-photo img {
        width: 100%;
        height: 320px;
        object-fit: cover;
        display: block;
    }

    h1, h2, h3, h4, h5, h6 {
        color: #edf4ff;
    }

    p, li, span, label {
        color: inherit;
    }

    div[data-testid="stMarkdownContainer"] p {
        color: #cbd5e1;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="slider"] {
        background-color: rgba(15, 23, 42, 0.65);
        border-color: rgba(96, 165, 250, 0.20);
    }

    .tracker-shell {
        position: relative;
        min-height: 620px;
        padding: 1.55rem 1.5rem 1.2rem 5.8rem;
        margin-top: 1.1rem;
        border-radius: 8px;
        background:
            radial-gradient(circle at 18% 18%, rgba(34, 211, 238, 0.22), transparent 24rem),
            radial-gradient(circle at 84% 7%, rgba(245, 158, 11, 0.16), transparent 22rem),
            linear-gradient(135deg, #07111f 0%, #111827 45%, #09111f 100%);
        border: 1px solid rgba(148, 163, 184, 0.20);
        box-shadow: 0 28px 70px rgba(2, 6, 23, 0.62), inset 0 1px 0 rgba(255,255,255,0.06);
        overflow: hidden;
        perspective: 1100px;
    }

    .tracker-rail {
        position: absolute;
        left: 0;
        top: 9.5rem;
        width: 4.35rem;
        height: 22rem;
        background: linear-gradient(180deg, #f07167 0%, #d95b52 100%);
        border-radius: 0 12px 12px 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-around;
        box-shadow: 0 14px 36px rgba(240, 113, 103, 0.28);
    }

    .tracker-rail span {
        width: 2rem;
        height: 2rem;
        border: 2px solid rgba(255, 255, 255, 0.82);
        border-radius: 9px;
        display: grid;
        place-items: center;
        color: #fff;
        font-size: 0.78rem;
        font-weight: 900;
    }

    .tracker-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        margin-bottom: 1.3rem;
    }

    .tracker-title {
        font-size: 2.05rem;
        font-weight: 500;
        color: #f8fafc;
        letter-spacing: 0;
    }

    .tracker-title strong {
        color: #67e8f9;
        font-weight: 700;
    }

    .tracker-refresh {
        color: #e5e7eb;
        font-weight: 800;
        font-size: 0.95rem;
    }

    .tracker-grid {
        display: grid;
        grid-template-columns: minmax(250px, 0.9fr) minmax(420px, 1.45fr) minmax(250px, 0.85fr);
        gap: 1.25rem;
        align-items: stretch;
    }

    .hero-product {
        min-height: 500px;
        border-radius: 10px;
        background:
            linear-gradient(180deg, rgba(9, 11, 16, 0.12), rgba(9, 11, 16, 0.90)),
            var(--crop-image);
        background-size: cover;
        background-position: center;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow:
            0 28px 48px rgba(2, 6, 23, 0.48),
            inset 0 -90px 130px rgba(2, 6, 23, 0.78),
            inset 0 1px 0 rgba(255,255,255,0.10);
        display: flex;
        align-items: flex-end;
        padding: 1rem;
        transform: rotateY(-7deg) rotateX(3deg);
        transform-origin: center;
    }

    .hero-product .caption {
        background: rgba(2, 6, 23, 0.72);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 10px;
        padding: 0.8rem 0.9rem;
        color: #cbd5e1;
        backdrop-filter: blur(8px);
    }

    .crop-stage {
        position: relative;
        min-height: 500px;
        border-radius: 10px;
        padding: 1.25rem;
        background:
            linear-gradient(145deg, rgba(15,23,42,0.96), rgba(8,15,28,0.82)),
            radial-gradient(circle at 50% 10%, rgba(56,189,248,0.16), transparent 18rem);
        border: 1px solid rgba(125, 211, 252, 0.20);
        box-shadow:
            0 30px 60px rgba(2,6,23,0.52),
            inset 0 1px 0 rgba(255,255,255,0.08);
        overflow: hidden;
    }

    .crop-stage::before {
        content: "";
        position: absolute;
        inset: 9% 12% auto;
        height: 210px;
        background: radial-gradient(ellipse at center, rgba(34,211,238,0.20), transparent 68%);
        filter: blur(10px);
    }

    .crop-orbit {
        position: relative;
        margin: 0 auto 1.1rem;
        width: min(280px, 68vw);
        height: 250px;
        display: grid;
        place-items: center;
        transform-style: preserve-3d;
    }

    .crop-disc {
        position: absolute;
        bottom: 16px;
        width: 220px;
        height: 64px;
        border-radius: 50%;
        background: radial-gradient(ellipse at center, rgba(34,211,238,0.32), rgba(15,23,42,0.15) 58%, transparent 70%);
        transform: rotateX(72deg);
        box-shadow: 0 0 44px rgba(34,211,238,0.18);
    }

    .crop-model {
        position: relative;
        width: 190px;
        height: 230px;
        border-radius: 28px;
        display: grid;
        place-items: center;
        background:
            linear-gradient(145deg, rgba(14,165,233,0.92), rgba(34,197,94,0.84)),
            radial-gradient(circle at 30% 22%, rgba(255,255,255,0.46), transparent 38%);
        box-shadow:
            24px 28px 42px rgba(2,6,23,0.48),
            inset 10px 10px 28px rgba(255,255,255,0.18),
            inset -18px -18px 34px rgba(2,6,23,0.26);
        transform: rotateX(58deg) rotateZ(-34deg);
    }

    .crop-model span {
        transform: rotateZ(34deg) rotateX(-58deg);
        color: #ecfeff;
        font-size: 3.8rem;
        font-weight: 900;
        text-shadow: 0 8px 22px rgba(2,6,23,0.38);
    }

    .crop-name-plate {
        position: relative;
        text-align: center;
    }

    .crop-name-plate .eyebrow {
        color: #67e8f9;
        font-weight: 900;
        text-transform: uppercase;
        font-size: 0.74rem;
        letter-spacing: 0;
    }

    .crop-name-plate h2 {
        margin: 0.1rem 0 0;
        color: #f8fafc;
        font-size: 2.15rem;
        line-height: 1.05;
    }

    .crop-name-plate p {
        color: #cbd5e1;
        margin: 0.55rem auto 0;
        max-width: 32rem;
    }

    .crop-stat-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.8rem;
        margin-top: 1.15rem;
    }

    .crop-stat {
        min-height: 92px;
        border-radius: 8px;
        padding: 0.85rem;
        background: linear-gradient(145deg, rgba(30,41,59,0.88), rgba(15,23,42,0.74));
        border: 1px solid rgba(148,163,184,0.20);
        box-shadow: 0 14px 26px rgba(2,6,23,0.34), inset 0 1px 0 rgba(255,255,255,0.06);
    }

    .crop-stat .value {
        color: #f8fafc;
        font-size: 1.18rem;
        font-weight: 900;
    }

    .crop-stat .label {
        color: #93c5fd;
        margin-top: 0.28rem;
        font-size: 0.78rem;
        font-weight: 800;
    }

    .crop-side-panel {
        min-height: 500px;
        border-radius: 10px;
        padding: 1rem;
        background: linear-gradient(180deg, rgba(15,23,42,0.86), rgba(2,6,23,0.76));
        border: 1px solid rgba(148,163,184,0.22);
        box-shadow: 0 24px 48px rgba(2,6,23,0.42), inset 0 1px 0 rgba(255,255,255,0.06);
        transform: rotateY(6deg) rotateX(2deg);
    }

    .crop-rank {
        display: flex;
        justify-content: space-between;
        gap: 0.8rem;
        padding: 0.85rem 0;
        border-bottom: 1px solid rgba(148,163,184,0.16);
    }

    .crop-rank:last-child {
        border-bottom: 0;
    }

    .crop-rank strong {
        color: #f8fafc;
    }

    .crop-rank span {
        color: #67e8f9;
        font-weight: 900;
    }

    .tracker-kpi-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 1.35rem 1.45rem;
        margin-top: 3.5rem;
    }

    .tracker-kpi {
        min-height: 96px;
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    .tracker-kpi .signal {
        color: #f87171;
        font-size: 2.4rem;
        line-height: 1;
        font-weight: 800;
    }

    .tracker-kpi .signal.down {
        color: #fbbf24;
    }

    .tracker-kpi .value {
        color: #f8fafc;
        font-size: 1.65rem;
        font-weight: 800;
        line-height: 1.1;
    }

    .tracker-kpi .label {
        color: #f87171;
        font-size: 0.84rem;
        font-weight: 800;
        margin-top: 0.25rem;
    }

    .tracker-kpi.feature {
        border: 1px solid rgba(148, 163, 184, 0.42);
        border-radius: 2px;
        justify-content: center;
        padding: 0.85rem;
        background: rgba(15, 23, 42, 0.32);
        box-shadow: 0 10px 24px rgba(2, 6, 23, 0.28);
    }

    .growth-panel {
        margin-top: 3.45rem;
        display: grid;
        gap: 1.65rem;
    }

    .growth-row {
        display: grid;
        grid-template-columns: 88px 1fr;
        gap: 1.1rem;
        align-items: center;
    }

    .ring {
        width: 82px;
        height: 82px;
        border-radius: 50%;
        display: grid;
        place-items: center;
        background:
            radial-gradient(circle at center, #1f2937 0 46%, transparent 47%),
            conic-gradient(#f97316 0 72%, #fef08a 72% 100%);
        box-shadow: 0 0 0 5px rgba(255,255,255,0.03), 0 12px 28px rgba(2,6,23,0.35);
    }

    .ring.blue {
        background:
            radial-gradient(circle at center, #1f2937 0 46%, transparent 47%),
            conic-gradient(#38bdf8 0 68%, #fbbf24 68% 100%);
    }

    .ring span {
        width: 42px;
        height: 42px;
        border-radius: 50%;
        background: #2a1d24;
        display: grid;
        place-items: center;
        color: #f87171;
        font-weight: 900;
    }

    .growth-value {
        color: #f8fafc;
        font-size: 1.45rem;
        font-weight: 900;
    }

    .growth-label {
        color: #f87171;
        font-size: 0.82rem;
        font-weight: 800;
    }

    .tracker-bottom {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1.25rem;
        margin-top: 1.2rem;
    }

    .tracker-chart-card {
        background: rgba(9, 11, 16, 0.15);
        border-radius: 8px;
        padding: 0.25rem 0.25rem 0;
    }

    @media (max-width: 1050px) {
        .tracker-shell {
            padding-left: 1rem;
        }
        .tracker-rail {
            display: none;
        }
        .tracker-grid {
            grid-template-columns: 1fr;
        }
        .tracker-kpi-grid,
        .tracker-bottom {
            grid-template-columns: 1fr;
        }
    }
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def money(value):
    if abs(value) >= 1_00_00_00_000:
        return f"INR {value / 1_00_00_00_000:.2f} Cr"
    if abs(value) >= 1_00_000:
        return f"INR {value / 1_00_000:.2f} L"
    return f"INR {value:,.0f}"


def number(value):
    return f"{value:,.0f}"


def pct(value):
    return f"{value:.2f}%"


@st.cache_data
def image_data_uri(path):
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def generate_demo_data():
    np.random.seed(42)
    random.seed(42)

    years = list(range(2018, 2027))
    regions = [
        "Madhya Pradesh",
        "Maharashtra",
        "Rajasthan",
        "Gujarat",
        "Uttar Pradesh",
        "Punjab",
        "Haryana",
        "Karnataka",
    ]
    crops = {
        "Wheat": {"base_price": 24000, "base_yield": 3.4, "season": "Rabi"},
        "Rice": {"base_price": 28000, "base_yield": 4.1, "season": "Kharif"},
        "Soybean": {"base_price": 42000, "base_yield": 1.8, "season": "Kharif"},
        "Maize": {"base_price": 22000, "base_yield": 3.2, "season": "Kharif"},
        "Cotton": {"base_price": 62000, "base_yield": 1.5, "season": "Kharif"},
        "Mustard": {"base_price": 51000, "base_yield": 1.4, "season": "Rabi"},
        "Sugarcane": {"base_price": 3300, "base_yield": 72.0, "season": "Annual"},
        "Groundnut": {"base_price": 56000, "base_yield": 1.9, "season": "Kharif"},
    }

    records = []

    for year in years:
        inflation_factor = 1 + ((year - 2018) * 0.045)

        for region in regions:
            for crop, crop_info in crops.items():
                area_hectares = int(np.random.randint(120, 950))
                rainfall_mm = int(np.random.randint(450, 1200))
                temperature_c = round(np.random.uniform(20.0, 37.5), 1)

                weather_factor = 1.0
                if rainfall_mm < 600:
                    weather_factor -= 0.16
                elif 650 <= rainfall_mm <= 1000:
                    weather_factor += 0.09
                elif rainfall_mm > 1150:
                    weather_factor -= 0.07

                if temperature_c > 34:
                    weather_factor -= 0.10
                elif 24 <= temperature_c <= 31:
                    weather_factor += 0.04

                yield_tonnes_per_hectare = round(
                    crop_info["base_yield"] * weather_factor * np.random.uniform(0.90, 1.14),
                    2,
                )
                production_tonnes = round(area_hectares * yield_tonnes_per_hectare, 2)
                fertilizer_cost = round(area_hectares * np.random.randint(4800, 8200) * inflation_factor, 2)
                pesticide_cost = round(area_hectares * np.random.randint(1900, 4600) * inflation_factor, 2)
                irrigation_cost = round(area_hectares * np.random.randint(2600, 7200) * inflation_factor, 2)
                labor_cost = round(area_hectares * np.random.randint(6500, 12500) * inflation_factor, 2)
                storage_transport_cost = round(production_tonnes * np.random.randint(650, 1400), 2)
                total_cost = round(
                    fertilizer_cost
                    + pesticide_cost
                    + irrigation_cost
                    + labor_cost
                    + storage_transport_cost,
                    2,
                )
                selling_price_per_tonne = round(
                    crop_info["base_price"] * inflation_factor * np.random.uniform(0.91, 1.13),
                    2,
                )
                revenue = round(production_tonnes * selling_price_per_tonne, 2)
                profit = round(revenue - total_cost, 2)
                profit_margin = round((profit / revenue) * 100, 2) if revenue else 0

                records.append(
                    {
                        "Year": year,
                        "Company": "Bindisa Agriculture Private Limited",
                        "Region": region,
                        "Crop": crop,
                        "Season": crop_info["season"],
                        "Area_Hectares": area_hectares,
                        "Production_Tonnes": production_tonnes,
                        "Yield_Tonnes_Per_Hectare": yield_tonnes_per_hectare,
                        "Rainfall_mm": rainfall_mm,
                        "Temperature_C": temperature_c,
                        "Fertilizer_Cost": fertilizer_cost,
                        "Pesticide_Cost": pesticide_cost,
                        "Irrigation_Cost": irrigation_cost,
                        "Labor_Cost": labor_cost,
                        "Storage_Transport_Cost": storage_transport_cost,
                        "Total_Cost": total_cost,
                        "Cost_Per_Hectare": round(total_cost / area_hectares, 2),
                        "Selling_Price_Per_Tonne": selling_price_per_tonne,
                        "Revenue": revenue,
                        "Profit": profit,
                        "Profit_Margin": profit_margin,
                    }
                )

    return pd.DataFrame(records)


@st.cache_data(ttl=86400)
def load_data():
    for data_path in DATA_CANDIDATES:
        if os.path.exists(data_path):
            return pd.read_csv(data_path)
    return generate_demo_data()


def apply_chart_layout(fig, height=430):
    fig.update_layout(
        height=height,
        template="plotly_dark",
        margin=dict(l=20, r=20, t=56, b=20),
        font=dict(family="Arial", size=13, color="#edf4ff"),
        title_font=dict(size=18, color="#edf4ff"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.72)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(showgrid=False, linecolor="rgba(148,163,184,0.32)")
    fig.update_yaxes(gridcolor="rgba(148,163,184,0.18)", linecolor="rgba(148,163,184,0.32)")
    return fig


df = load_data()

with st.sidebar:
    st.markdown(
        """
        <div class="control-title-card">
            <div class="eyebrow">Intelligence Console</div>
            <h2>Control Panel</h2>
            <p>Filter the live dashboard by year, crop, region, and season.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    year_min = int(df["Year"].min())
    year_max = int(df["Year"].max())
    selected_year_range = st.slider(
        "Year Range",
        min_value=year_min,
        max_value=year_max,
        value=(year_min, year_max),
        step=1,
    )

    selected_crops = st.multiselect(
        "Crop",
        sorted(df["Crop"].unique()),
        default=sorted(df["Crop"].unique()),
    )
    selected_regions = st.multiselect(
        "Region",
        sorted(df["Region"].unique()),
        default=sorted(df["Region"].unique()),
    )
    selected_seasons = st.multiselect(
        "Season",
        sorted(df["Season"].unique()),
        default=sorted(df["Season"].unique()),
    )

    if any(os.path.exists(data_path) for data_path in DATA_CANDIDATES):
        st.success("Live CSV connected")
    else:
        st.info("Demo mode active")

filtered = df[
    df["Year"].between(selected_year_range[0], selected_year_range[1])
    & df["Crop"].isin(selected_crops)
    & df["Region"].isin(selected_regions)
    & df["Season"].isin(selected_seasons)
].copy()

if filtered.empty:
    st.error("No records match the selected filters. Please change the slicer values.")
    st.stop()

st.markdown(
    """
    <div class="main-title">
        <h1>Yearly Agriculture Data Analytics and Business Intelligence System</h1>
        <p>Bindisa Agriculture Private Limited | Executive crop, revenue, profit, yield, weather, and cost intelligence dashboard</p>
    </div>
    """,
    unsafe_allow_html=True,
)

yearly_summary = (
    filtered.groupby("Year", as_index=False)
    .agg(
        Revenue=("Revenue", "sum"),
        Total_Cost=("Total_Cost", "sum"),
        Profit=("Profit", "sum"),
        Production=("Production_Tonnes", "sum"),
        Average_Yield=("Yield_Tonnes_Per_Hectare", "mean"),
        Area=("Area_Hectares", "sum"),
    )
    .sort_values("Year")
)
yearly_summary["Profit_Margin"] = yearly_summary["Profit"] / yearly_summary["Revenue"] * 100
yearly_summary["Revenue_Growth"] = yearly_summary["Revenue"].pct_change() * 100

crop_summary = (
    filtered.groupby("Crop", as_index=False)
    .agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
        Total_Cost=("Total_Cost", "sum"),
        Production=("Production_Tonnes", "sum"),
        Average_Yield=("Yield_Tonnes_Per_Hectare", "mean"),
        Area=("Area_Hectares", "sum"),
    )
    .sort_values("Profit", ascending=False)
)
crop_summary["Profit_Margin"] = crop_summary["Profit"] / crop_summary["Revenue"] * 100
crop_roles = {
    "Wheat": "Cereals",
    "Rice": "Cereals",
    "Maize": "Cereals",
    "Soybean": "Oilseeds",
    "Mustard": "Oilseeds",
    "Groundnut": "Oilseeds",
    "Cotton": "Cash Crops",
    "Sugarcane": "Cash Crops",
}
crop_summary["Crop_Role"] = crop_summary["Crop"].map(crop_roles).fillna("Other")
crop_summary["Cost_Per_Hectare"] = crop_summary["Total_Cost"] / crop_summary["Area"]
for source, target in [
    ("Profit", "Profit_Score"),
    ("Revenue", "Revenue_Score"),
    ("Average_Yield", "Yield_Score"),
    ("Profit_Margin", "Margin_Score"),
]:
    span = crop_summary[source].max() - crop_summary[source].min()
    crop_summary[target] = 100 if span == 0 else (crop_summary[source] - crop_summary[source].min()) / span * 100
crop_summary["Selection_Score"] = (
    crop_summary["Profit_Score"] * 0.35
    + crop_summary["Revenue_Score"] * 0.25
    + crop_summary["Yield_Score"] * 0.20
    + crop_summary["Margin_Score"] * 0.20
).round(1)

region_summary = (
    filtered.groupby("Region", as_index=False)
    .agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
        Production=("Production_Tonnes", "sum"),
        Average_Yield=("Yield_Tonnes_Per_Hectare", "mean"),
        Area=("Area_Hectares", "sum"),
    )
    .sort_values("Revenue", ascending=False)
)
region_summary["Profit_Margin"] = region_summary["Profit"] / region_summary["Revenue"] * 100

total_revenue = filtered["Revenue"].sum()
total_profit = filtered["Profit"].sum()
total_cost = filtered["Total_Cost"].sum()
total_production = filtered["Production_Tonnes"].sum()
total_area = filtered["Area_Hectares"].sum()
average_yield = filtered["Yield_Tonnes_Per_Hectare"].mean()
profit_margin = total_profit / total_revenue * 100
cost_per_hectare = total_cost / total_area

current_year = yearly_summary["Year"].max()
previous_year = current_year - 1
current_revenue = yearly_summary.loc[yearly_summary["Year"] == current_year, "Revenue"].sum()
previous_revenue = yearly_summary.loc[yearly_summary["Year"] == previous_year, "Revenue"].sum()
revenue_delta = ((current_revenue - previous_revenue) / previous_revenue * 100) if previous_revenue else 0

best_crop = crop_summary.iloc[0]["Crop"]
best_region = region_summary.iloc[0]["Region"]
highest_margin_crop = crop_summary.sort_values("Profit_Margin", ascending=False).iloc[0]["Crop"]
budget_target = current_revenue * 1.12
growth_text = pct(abs(revenue_delta))
profit_growth = yearly_summary["Profit"].pct_change().iloc[-1] * 100 if len(yearly_summary) > 1 else 0
latest_refresh = pd.Timestamp.now().strftime("%d-%m-%Y %I:%M %p")
components.html(
    """
    <script>
        const now = new Date();
        const nextRefresh = new Date(now);
        nextRefresh.setDate(now.getDate() + 1);
        nextRefresh.setHours(0, 5, 0, 0);
        const delay = Math.max(nextRefresh.getTime() - now.getTime(), 60 * 60 * 1000);
        window.setTimeout(() => window.parent.location.reload(), delay);
    </script>
    """,
    height=0,
)
available_focus_crops = sorted(crop_summary["Crop"].unique())
default_focus_crop = selected_crops[0] if len(selected_crops) == 1 and selected_crops[0] in available_focus_crops else best_crop
default_focus_index = available_focus_crops.index(default_focus_crop)

command_view_box = st.container(border=True)
with command_view_box:
    st.markdown('<div class="section-note">Select a crop and the command view updates with its field image and live KPIs.</div>', unsafe_allow_html=True)
    focus_crop = st.selectbox(
        "Select crop to display in the 3D command view",
        available_focus_crops,
        index=default_focus_index,
        key="command_crop_selector",
    )
focus_row = crop_summary[crop_summary["Crop"] == focus_crop].iloc[0]
focus_crop_df = filtered[filtered["Crop"] == focus_crop]
focus_regions = ", ".join(focus_crop_df.groupby("Region")["Revenue"].sum().sort_values(ascending=False).head(2).index)
focus_year = int(focus_crop_df.groupby("Year")["Revenue"].sum().idxmax())
focus_image = image_data_uri(CROP_PHOTOS.get(focus_crop, HERO_IMAGE))
focus_rank = int(crop_summary["Profit"].rank(method="min", ascending=False)[crop_summary["Crop"] == focus_crop].iloc[0])
focus_badge = html.escape(focus_crop[:2].upper())
focus_role = html.escape(str(focus_row["Crop_Role"]))
top_crop_rows = "\n".join(
    f"""
    <div class="crop-rank">
        <strong>{html.escape(row.Crop)}</strong>
        <span>{money(row.Profit)}</span>
    </div>
    """
    for row in crop_summary.sort_values("Profit", ascending=False).head(5).itertuples()
)

crop_spotlight_html = textwrap.dedent(
    f"""
    <!doctype html>
    <html>
    <head>
    <style>
        * {{ box-sizing: border-box; }}
        body {{
            margin: 0;
            font-family: Arial, sans-serif;
            color: #edf4ff;
            background: transparent;
        }}
        .tracker-shell {{
            position: relative;
            min-height: 640px;
            padding: 22px 22px 20px 78px;
            border-radius: 12px;
            background:
                radial-gradient(circle at 18% 18%, rgba(34, 211, 238, 0.24), transparent 370px),
                radial-gradient(circle at 82% 8%, rgba(245, 158, 11, 0.18), transparent 330px),
                linear-gradient(135deg, #07111f 0%, #111827 45%, #09111f 100%);
            border: 1px solid rgba(148, 163, 184, 0.22);
            box-shadow: 0 32px 74px rgba(2, 6, 23, 0.62), inset 0 1px 0 rgba(255,255,255,0.08);
            overflow: hidden;
            perspective: 1200px;
        }}
        .tracker-rail {{
            position: absolute;
            left: 0;
            top: 132px;
            width: 58px;
            height: 310px;
            background: linear-gradient(180deg, #38bdf8 0%, #22c55e 100%);
            border-radius: 0 14px 14px 0;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: space-around;
            box-shadow: 0 16px 38px rgba(56,189,248,0.24);
        }}
        .tracker-rail span {{
            width: 34px;
            height: 34px;
            border: 2px solid rgba(255,255,255,0.84);
            border-radius: 10px;
            display: grid;
            place-items: center;
            color: #fff;
            font-size: 11px;
            font-weight: 900;
        }}
        .tracker-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 16px;
            margin-bottom: 18px;
            min-width: 0;
        }}
        .tracker-title {{
            font-size: 30px;
            font-weight: 600;
            color: #f8fafc;
            line-height: 1.12;
        }}
        .tracker-title strong {{ color: #67e8f9; }}
        .tracker-refresh {{
            color: #dbeafe;
            font-weight: 800;
            font-size: 13px;
            white-space: nowrap;
        }}
        .tracker-grid {{
            display: grid;
            grid-template-columns: minmax(230px, 0.82fr) minmax(420px, 1.42fr) minmax(250px, 0.86fr);
            gap: 18px;
            align-items: stretch;
            min-width: 0;
        }}
        .hero-product {{
            min-height: 535px;
            border-radius: 12px;
            border: 1px solid rgba(255,255,255,0.10);
            position: relative;
            transform: none;
            box-shadow: 0 28px 48px rgba(2,6,23,0.50), inset 0 -95px 130px rgba(2,6,23,0.82);
            overflow: hidden;
            background: #020617;
        }}
        .hero-product::after {{
            content: "";
            position: absolute;
            inset: 0;
            background: linear-gradient(180deg, rgba(2,6,23,0.04), rgba(2,6,23,0.18) 48%, rgba(2,6,23,0.88));
            pointer-events: none;
        }}
        .hero-crop-image {{
            width: 100%;
            height: 535px;
            display: block;
            object-fit: cover;
            object-position: center;
        }}
        .caption {{
            position: absolute;
            left: 14px;
            right: 14px;
            bottom: 14px;
            z-index: 2;
            width: 100%;
            width: calc(100% - 28px);
            border-radius: 10px;
            padding: 13px 14px;
            background: rgba(2,6,23,0.76);
            border: 1px solid rgba(255,255,255,0.14);
            color: #cbd5e1;
            line-height: 1.45;
        }}
        .caption strong {{ color: #f8fafc; }}
        .crop-stage {{
            position: relative;
            min-height: 535px;
            border-radius: 12px;
            padding: 18px 20px 20px;
            background: linear-gradient(145deg, rgba(15,23,42,0.96), rgba(8,15,28,0.84));
            border: 1px solid rgba(125,211,252,0.22);
            box-shadow: 0 30px 60px rgba(2,6,23,0.54), inset 0 1px 0 rgba(255,255,255,0.08);
            overflow: hidden;
        }}
        .crop-stage::before {{
            content: "";
            position: absolute;
            inset: 8% 10% auto;
            height: 230px;
            background: radial-gradient(ellipse at center, rgba(34,211,238,0.23), transparent 68%);
            filter: blur(12px);
        }}
        .crop-orbit {{
            position: relative;
            margin: 0 auto 12px;
            width: 270px;
            max-width: 72vw;
            height: 220px;
            display: grid;
            place-items: center;
            transform-style: preserve-3d;
        }}
        .crop-disc {{
            position: absolute;
            bottom: 18px;
            width: 210px;
            height: 58px;
            border-radius: 50%;
            background: radial-gradient(ellipse at center, rgba(34,211,238,0.36), rgba(15,23,42,0.14) 58%, transparent 70%);
            transform: rotateX(72deg);
            box-shadow: 0 0 50px rgba(34,211,238,0.20);
        }}
        .crop-model {{
            position: relative;
            width: 166px;
            height: 166px;
            border-radius: 26px;
            display: grid;
            place-items: center;
            background: rgba(15,23,42,0.94);
            box-shadow:
                24px 30px 44px rgba(2,6,23,0.50),
                inset 10px 10px 28px rgba(255,255,255,0.20),
                inset -18px -18px 34px rgba(2,6,23,0.28);
            transform: rotateX(14deg) rotateZ(-8deg);
            overflow: hidden;
            border: 1px solid rgba(125,211,252,0.28);
        }}
        .crop-model img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: center;
            display: block;
        }}
        .crop-model span {{
            position: absolute;
            right: 10px;
            bottom: 10px;
            padding: 5px 8px;
            border-radius: 999px;
            background: rgba(2,6,23,0.76);
            border: 1px solid rgba(255,255,255,0.14);
            color: #ecfeff;
            font-size: 15px;
            font-weight: 900;
        }}
        .crop-name-plate {{
            position: relative;
            text-align: center;
        }}
        .eyebrow {{
            color: #67e8f9;
            font-weight: 900;
            text-transform: uppercase;
            font-size: 12px;
        }}
        h2 {{
            margin: 4px 0 0;
            color: #f8fafc;
            font-size: 34px;
            line-height: 1.05;
        }}
        p {{
            color: #cbd5e1;
            margin: 8px auto 0;
            max-width: 480px;
            line-height: 1.42;
            font-size: 15px;
        }}
        .crop-stat-grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 12px;
            margin-top: 20px;
        }}
        .crop-stat {{
            min-height: 96px;
            border-radius: 10px;
            padding: 12px;
            background: linear-gradient(145deg, rgba(30,41,59,0.90), rgba(15,23,42,0.76));
            border: 1px solid rgba(148,163,184,0.22);
            box-shadow: 0 14px 26px rgba(2,6,23,0.34), inset 0 1px 0 rgba(255,255,255,0.07);
            display: flex;
            flex-direction: column;
            justify-content: center;
            min-width: 0;
        }}
        .value {{
            color: #f8fafc;
            font-size: 16px;
            font-weight: 900;
            line-height: 1.18;
            overflow-wrap: anywhere;
            word-break: break-word;
        }}
        .label {{
            color: #93c5fd;
            margin-top: 7px;
            font-size: 12px;
            font-weight: 800;
            line-height: 1.2;
        }}
        .crop-side-panel {{
            min-height: 535px;
            border-radius: 12px;
            padding: 18px 16px;
            background: linear-gradient(180deg, rgba(15,23,42,0.88), rgba(2,6,23,0.78));
            border: 1px solid rgba(148,163,184,0.24);
            box-shadow: 0 24px 48px rgba(2,6,23,0.44), inset 0 1px 0 rgba(255,255,255,0.07);
            transform: none;
            overflow: hidden;
        }}
        .growth-row {{
            display: grid;
            grid-template-columns: 64px 1fr;
            gap: 12px;
            align-items: center;
            margin-bottom: 15px;
            min-width: 0;
        }}
        .ring {{
            width: 62px;
            height: 62px;
            border-radius: 50%;
            display: grid;
            place-items: center;
            background: radial-gradient(circle at center, #1f2937 0 45%, transparent 46%), conic-gradient(#22c55e 0 72%, #67e8f9 72% 100%);
            box-shadow: 0 0 0 5px rgba(255,255,255,0.03), 0 12px 28px rgba(2,6,23,0.35);
        }}
        .ring.blue {{
            background: radial-gradient(circle at center, #1f2937 0 45%, transparent 46%), conic-gradient(#38bdf8 0 68%, #fbbf24 68% 100%);
        }}
        .ring span {{
            width: 34px;
            height: 34px;
            border-radius: 50%;
            background: #0f172a;
            display: grid;
            place-items: center;
            color: #67e8f9;
            font-weight: 900;
        }}
        .growth-value {{
            color: #f8fafc;
            font-size: 21px;
            font-weight: 900;
            line-height: 1.15;
        }}
        .growth-label {{
            color: #93c5fd;
            font-size: 13px;
            font-weight: 800;
        }}
        .crop-rank {{
            display: flex;
            justify-content: space-between;
            gap: 12px;
            padding: 12px 0;
            border-bottom: 1px solid rgba(148,163,184,0.16);
            align-items: center;
            min-width: 0;
        }}
        .crop-rank:last-child {{ border-bottom: 0; }}
        .crop-rank strong {{ color: #f8fafc; }}
        .crop-rank span {{ color: #67e8f9; font-weight: 900; text-align: right; white-space: nowrap; }}
        @media (max-width: 960px) {{
            .tracker-shell {{ padding-left: 18px; }}
            .tracker-rail {{ display: none; }}
            .tracker-grid {{ grid-template-columns: 1fr; }}
            .hero-product, .crop-side-panel {{ transform: none; }}
            .crop-stat-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
        }}
    </style>
    </head>
    <body>
        <div class="tracker-shell">
            <div class="tracker-rail">
                <span>3D</span>
                <span>BI</span>
                <span>KP</span>
                <span>ROI</span>
                <span>AI</span>
            </div>
            <div class="tracker-header">
                <div class="tracker-title">Selected Crop <strong>Command View</strong></div>
                <div class="tracker-refresh">Live Daily Refresh | <span id="live-clock">{latest_refresh}</span></div>
            </div>
            <div class="tracker-grid">
                <div class="hero-product">
                    <img class="hero-crop-image" src="{focus_image}" alt="{html.escape(focus_crop)} field image">
                    <div class="caption">
                        <strong>{html.escape(focus_crop)} field intelligence</strong><br>
                        Selected crop image | Best year {focus_year} | Strong regions: {html.escape(focus_regions)}
                    </div>
                </div>
                <div class="crop-stage">
                    <div class="crop-orbit">
                        <div class="crop-disc"></div>
                        <div class="crop-model"><img src="{focus_image}" alt="{html.escape(focus_crop)} crop badge"><span>{focus_badge}</span></div>
                    </div>
                    <div class="crop-name-plate">
                        <div class="eyebrow">Crop slicer spotlight | {focus_role}</div>
                        <h2>{html.escape(focus_crop)}</h2>
                        <p>
                            Live profile from the selected slicers: profit rank #{focus_rank},
                            margin {pct(focus_row.Profit_Margin)}, yield {focus_row.Average_Yield:.2f} t/ha,
                            and production {number(focus_row.Production)} tonnes.
                        </p>
                    </div>
                    <div class="crop-stat-grid">
                        <div class="crop-stat"><div class="value">{money(focus_row.Revenue)}</div><div class="label">Selected Revenue</div></div>
                        <div class="crop-stat"><div class="value">{money(focus_row.Profit)}</div><div class="label">Selected Profit</div></div>
                        <div class="crop-stat"><div class="value">{pct(focus_row.Profit_Margin)}</div><div class="label">Profit Margin</div></div>
                        <div class="crop-stat"><div class="value">{number(focus_row.Area)} ha</div><div class="label">Cultivation Area</div></div>
                        <div class="crop-stat"><div class="value">{focus_row.Average_Yield:.2f}</div><div class="label">Avg Yield t/ha</div></div>
                        <div class="crop-stat"><div class="value">{focus_row.Selection_Score:.1f}</div><div class="label">Selection Score</div></div>
                    </div>
                </div>
                <div class="crop-side-panel">
                    <div class="growth-row">
                        <div class="ring"><span>TR</span></div>
                        <div><div class="growth-value">{pct(revenue_delta)}</div><div class="growth-label">Revenue Growth</div></div>
                    </div>
                    <div class="growth-row">
                        <div class="ring blue"><span>PF</span></div>
                        <div><div class="growth-value">{pct(profit_growth)}</div><div class="growth-label">Profit Growth</div></div>
                    </div>
                    {top_crop_rows}
                </div>
            </div>
        </div>
        <script>
            function updateLiveClock() {{
                const el = document.getElementById("live-clock");
                if (!el) return;
                const now = new Date();
                el.textContent = now.toLocaleString("en-IN", {{
                    day: "2-digit",
                    month: "2-digit",
                    year: "numeric",
                    hour: "2-digit",
                    minute: "2-digit",
                    second: "2-digit",
                    hour12: true
                }});
            }}
            updateLiveClock();
            setInterval(updateLiveClock, 1000);
        </script>
    </body>
    </html>
    """
)
with command_view_box:
    components.html(crop_spotlight_html, height=670, scrolling=False)

tracker_left, tracker_right = st.columns(2)
segment_chart = px.scatter_3d(
    crop_summary.sort_values("Revenue", ascending=False),
    x="Revenue",
    y="Profit",
    z="Average_Yield",
    color="Crop_Role",
    size="Production",
    hover_name="Crop",
    hover_data={
        "Revenue": ":,.0f",
        "Profit": ":,.0f",
        "Average_Yield": ":.2f",
        "Production": ":,.0f",
        "Crop_Role": True,
    },
    color_discrete_sequence=["#38bdf8", "#f59e0b", "#22c55e"],
    title="3D Portfolio: Revenue, Profit and Yield",
)
segment_chart.update_traces(
    mode="markers",
    marker=dict(opacity=0.88, line=dict(color="rgba(255,255,255,0.45)", width=1)),
)
segment_chart.update_layout(
    scene=dict(
        xaxis=dict(backgroundcolor="rgba(15,23,42,0.72)", gridcolor="rgba(148,163,184,0.18)", title="Revenue"),
        yaxis=dict(backgroundcolor="rgba(15,23,42,0.72)", gridcolor="rgba(148,163,184,0.18)", title="Profit"),
        zaxis=dict(backgroundcolor="rgba(15,23,42,0.72)", gridcolor="rgba(148,163,184,0.18)", title="Yield t/ha"),
    ),
    legend=dict(orientation="h", yanchor="bottom", y=1.18, xanchor="center", x=0.5, title_text=""),
    margin=dict(l=0, r=0, t=96, b=0),
)
segment_chart = apply_chart_layout(segment_chart, height=500)
segment_chart.update_layout(
    legend=dict(orientation="h", yanchor="bottom", y=1.16, xanchor="center", x=0.5, title_text=""),
    margin=dict(l=0, r=0, t=98, b=0),
    title=dict(y=0.96, x=0.02, xanchor="left"),
)
tracker_left.plotly_chart(segment_chart, use_container_width=True)

orders_chart = go.Figure()
focus_yearly = (
    focus_crop_df.groupby("Year", as_index=False)
    .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Yield=("Yield_Tonnes_Per_Hectare", "mean"))
    .sort_values("Year")
)
orders_chart.add_trace(
    go.Scatter(
        x=focus_yearly["Year"],
        y=focus_yearly["Revenue"],
        mode="lines+markers",
        fill="tozeroy",
        line=dict(color="#38bdf8", width=4),
        marker=dict(size=9, color="#f8fafc", line=dict(color="#38bdf8", width=3)),
        fillcolor="rgba(56, 189, 248, 0.20)",
        name="Revenue",
    )
)
orders_chart.add_trace(
    go.Bar(
        x=focus_yearly["Year"],
        y=focus_yearly["Profit"],
        marker=dict(color="rgba(245, 158, 11, 0.56)", line=dict(color="#fbbf24", width=1)),
        name="Profit",
    )
)
orders_chart.update_layout(title=f"{focus_crop} Revenue and Profit Trend")
tracker_right.plotly_chart(apply_chart_layout(orders_chart, height=460), use_container_width=True)

st.markdown("### Executive KPI Layer")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi5, kpi6, kpi7, kpi8 = st.columns(4)

kpi1.metric("Total Revenue", money(total_revenue), f"{revenue_delta:.2f}% YoY")
kpi2.metric("Total Profit", money(total_profit), pct(profit_margin))
kpi3.metric("Total Cost", money(total_cost), f"INR {cost_per_hectare:,.0f}/ha")
kpi4.metric("Production", f"{number(total_production)} t", f"{number(total_area)} ha")
kpi5.metric("Average Yield", f"{average_yield:.2f} t/ha")
kpi6.metric("Best Crop", best_crop)
kpi7.metric("Best Region", best_region)
kpi8.metric("Highest Margin Crop", highest_margin_crop)

st.markdown("### Auto-Generated Business Insights")
insight1, insight2, insight3 = st.columns(3)
with insight1:
    st.markdown(
        f"""
        <div class="insight-card">
            <strong>Portfolio leader</strong><br>
            {best_crop} is currently the highest profit crop under the selected filters.
        </div>
        """,
        unsafe_allow_html=True,
    )
with insight2:
    st.markdown(
        f"""
        <div class="insight-card">
            <strong>Regional engine</strong><br>
            {best_region} is generating the strongest revenue performance.
        </div>
        """,
        unsafe_allow_html=True,
    )
with insight3:
    st.markdown(
        f"""
        <div class="insight-card">
            <strong>Cost efficiency</strong><br>
            Average operating cost is INR {cost_per_hectare:,.0f} per hectare.
        </div>
        """,
        unsafe_allow_html=True,
    )

analysis_tab, strategy_tab, profile_tab, overview_tab, crop_tab, region_tab, weather_tab, cost_tab, data_tab = st.tabs(
    [
        "Crop Analysis Board",
        "Final Crop Portfolio",
        "Crop Profile",
        "Executive Overview",
        "Crop Portfolio",
        "Regional Intelligence",
        "Weather Impact",
        "Cost Control",
        "Data Center",
    ]
)

with analysis_tab:
    st.markdown(
        '<p class="section-note">Designed from the reference mock-up: role navigation, criteria filters, ranked comparison table, trend panel, and scatter matrix.</p>',
        unsafe_allow_html=True,
    )
    role_col, criteria_col = st.columns([3.4, 1])

    with criteria_col:
        st.markdown("#### Criteria Filter")
        selected_role = st.radio(
            "Crop Role",
            ["All Roles", "Cereals", "Oilseeds", "Cash Crops"],
            horizontal=False,
        )
        min_margin = st.slider("Minimum Profit Margin %", 0, 100, 45)
        min_score = st.slider("Minimum Selection Score", 0, 100, 25)
        rank_metric = st.selectbox(
            "Rank By",
            ["Selection_Score", "Profit", "Revenue", "Average_Yield", "Profit_Margin"],
        )

    board_data = crop_summary.copy()
    if selected_role != "All Roles":
        board_data = board_data[board_data["Crop_Role"] == selected_role]
    board_data = board_data[
        (board_data["Profit_Margin"] >= min_margin)
        & (board_data["Selection_Score"] >= min_score)
    ].sort_values(rank_metric, ascending=False)

    with role_col:
        st.markdown("#### Crop Analysis")
        if board_data.empty:
            st.warning("No crops match the current criteria. Reduce filters from the Criteria Filter panel.")
        else:
            display_board = board_data[
                [
                    "Crop",
                    "Crop_Role",
                    "Selection_Score",
                    "Revenue",
                    "Profit",
                    "Profit_Margin",
                    "Average_Yield",
                    "Cost_Per_Hectare",
                ]
            ].rename(
                columns={
                    "Crop_Role": "Role",
                    "Selection_Score": "Score",
                    "Profit_Margin": "Margin %",
                    "Average_Yield": "Yield t/ha",
                    "Cost_Per_Hectare": "Cost/ha",
                }
            )
            st.dataframe(
                display_board,
                use_container_width=True,
                height=330,
                column_config={
                    "Score": st.column_config.ProgressColumn("Score", min_value=0, max_value=100),
                    "Revenue": st.column_config.NumberColumn("Revenue", format="INR %.0f"),
                    "Profit": st.column_config.NumberColumn("Profit", format="INR %.0f"),
                    "Margin %": st.column_config.NumberColumn("Margin %", format="%.2f%%"),
                    "Yield t/ha": st.column_config.NumberColumn("Yield t/ha", format="%.2f"),
                    "Cost/ha": st.column_config.NumberColumn("Cost/ha", format="INR %.0f"),
                },
            )

    lower_left, lower_right = st.columns([1.2, 1])
    selected_board_crop = lower_left.selectbox(
        "Player-trend style crop selector",
        board_data["Crop"].tolist() if not board_data.empty else crop_summary["Crop"].tolist(),
    )
    crop_year_trend = (
        filtered[filtered["Crop"] == selected_board_crop]
        .groupby("Year", as_index=False)
        .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Yield=("Yield_Tonnes_Per_Hectare", "mean"))
    )
    trend_small = go.Figure()
    trend_small.add_trace(go.Scatter(x=crop_year_trend["Year"], y=crop_year_trend["Revenue"], name="Revenue", mode="lines+markers", line=dict(color="#38bdf8", width=3)))
    trend_small.add_trace(go.Scatter(x=crop_year_trend["Year"], y=crop_year_trend["Profit"], name="Profit", mode="lines+markers", line=dict(color="#f59e0b", width=3)))
    trend_small.update_layout(title=f"{selected_board_crop} Trend for Different Parameters")
    lower_left.plotly_chart(apply_chart_layout(trend_small, height=380), use_container_width=True)

    matrix_fig = px.scatter(
        board_data if not board_data.empty else crop_summary,
        x="Average_Yield",
        y="Profit_Margin",
        size="Revenue",
        color="Crop_Role",
        text="Crop",
        hover_data=["Profit", "Selection_Score", "Cost_Per_Hectare"],
        title="Scatter Matrix: Yield vs Profit Margin",
        color_discrete_sequence=["#38bdf8", "#f59e0b", "#22d3ee", "#fb7185"],
    )
    matrix_fig.update_traces(textposition="top center")
    lower_right.plotly_chart(apply_chart_layout(matrix_fig, height=430), use_container_width=True)

    st.markdown("#### Crop Photo Gallery")
    gallery_data = (board_data if not board_data.empty else crop_summary).sort_values("Selection_Score", ascending=False).head(8)
    gallery_cols = st.columns(4)
    for index, row in enumerate(gallery_data.itertuples(index=False)):
        gallery_image = image_data_uri(CROP_PHOTOS.get(row.Crop, HERO_IMAGE))
        with gallery_cols[index % 4]:
            st.markdown(
                f"""
                <div class="crop-photo-card">
                    <img src="{gallery_image}" alt="{row.Crop} field photo">
                    <div class="body">
                        <div class="crop-name">{row.Crop}</div>
                        <div class="crop-meta">
                            Role: {row.Crop_Role}<br>
                            Score: {row.Selection_Score:.1f}/100<br>
                            Full-length crop image<br>
                            Profit: {money(row.Profit)}
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

with strategy_tab:
    st.markdown(
        '<p class="section-note">Agriculture equivalent of a final team selection page: the model chooses a balanced crop portfolio from different crop roles.</p>',
        unsafe_allow_html=True,
    )
    st.markdown("#### Final Crop Selection with Parameters")
    final_rows = []
    role_targets = {"Cereals": 3, "Oilseeds": 3, "Cash Crops": 2}
    for role, count in role_targets.items():
        final_rows.append(
            crop_summary[crop_summary["Crop_Role"] == role]
            .sort_values("Selection_Score", ascending=False)
            .head(count)
        )
    final_portfolio = pd.concat(final_rows).sort_values("Selection_Score", ascending=False)

    p1, p2, p3, p4 = st.columns(4)
    p1.metric("Selected Crops", len(final_portfolio))
    p2.metric("Portfolio Revenue", money(final_portfolio["Revenue"].sum()))
    p3.metric("Portfolio Profit", money(final_portfolio["Profit"].sum()))
    p4.metric("Avg Selection Score", f"{final_portfolio['Selection_Score'].mean():.1f}/100")

    left, right = st.columns([1.15, 1])
    left.dataframe(
        final_portfolio[
            ["Crop", "Crop_Role", "Selection_Score", "Revenue", "Profit", "Profit_Margin", "Average_Yield"]
        ].rename(columns={"Crop_Role": "Role", "Selection_Score": "Score", "Profit_Margin": "Margin %"}),
        use_container_width=True,
        height=360,
        column_config={"Score": st.column_config.ProgressColumn("Score", min_value=0, max_value=100)},
    )

    radar_metrics = ["Profit_Score", "Revenue_Score", "Yield_Score", "Margin_Score"]
    radar_values = [final_portfolio[col].mean() for col in radar_metrics]
    radar_fig = go.Figure(
        data=go.Scatterpolar(
            r=radar_values + [radar_values[0]],
            theta=["Profit", "Revenue", "Yield", "Margin", "Profit"],
            fill="toself",
            line=dict(color="#38bdf8", width=3),
        )
    )
    radar_fig.update_layout(title="Combined Portfolio Strength", polar=dict(radialaxis=dict(visible=True, range=[0, 100])))
    right.plotly_chart(apply_chart_layout(radar_fig, height=410), use_container_width=True)

    portfolio_treemap = px.treemap(
        final_portfolio,
        path=["Crop_Role", "Crop"],
        values="Revenue",
        color="Selection_Score",
        color_continuous_scale=["#1e3a8a", "#22d3ee", "#38bdf8"],
        title="Final Portfolio Revenue Allocation",
    )
    st.plotly_chart(apply_chart_layout(portfolio_treemap, height=430), use_container_width=True)

with profile_tab:
    st.markdown(
        '<p class="section-note">Profile-style page inspired by tooltip/player profile screens, converted into crop performance intelligence.</p>',
        unsafe_allow_html=True,
    )
    selected_profile_crop = st.selectbox("Select Crop Profile", sorted(filtered["Crop"].unique()), key="profile_crop")
    profile_df = filtered[filtered["Crop"] == selected_profile_crop]
    profile = {
        "Revenue": profile_df["Revenue"].sum(),
        "Profit": profile_df["Profit"].sum(),
        "Production": profile_df["Production_Tonnes"].sum(),
        "Yield": profile_df["Yield_Tonnes_Per_Hectare"].mean(),
        "Margin": profile_df["Profit"].sum() / profile_df["Revenue"].sum() * 100,
        "Area": profile_df["Area_Hectares"].sum(),
    }
    profile_image = image_data_uri(CROP_PHOTOS.get(selected_profile_crop, HERO_IMAGE))

    st.markdown(
        f"""
        <div class="profile-photo">
            <img src="{profile_image}" alt="{selected_profile_crop} field photo">
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Revenue", money(profile["Revenue"]))
    c2.metric("Profit", money(profile["Profit"]))
    c3.metric("Production", f"{profile['Production']:,.0f} t")
    c4.metric("Avg Yield", f"{profile['Yield']:.2f} t/ha")
    c5.metric("Margin", f"{profile['Margin']:.2f}%")

    left, right = st.columns([1.2, 1])
    profile_year = profile_df.groupby("Year", as_index=False).agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Yield=("Yield_Tonnes_Per_Hectare", "mean"))
    profile_fig = px.line(profile_year, x="Year", y=["Revenue", "Profit"], markers=True, title=f"{selected_profile_crop} Financial Trend")
    left.plotly_chart(apply_chart_layout(profile_fig), use_container_width=True)

    profile_region = profile_df.groupby("Region", as_index=False).agg(Profit=("Profit", "sum"), Yield=("Yield_Tonnes_Per_Hectare", "mean"))
    profile_region_fig = px.bar(profile_region.sort_values("Profit", ascending=False), x="Region", y="Profit", color="Yield", title=f"{selected_profile_crop} Region Contribution", color_continuous_scale=["#1e3a8a", "#38bdf8"])
    right.plotly_chart(apply_chart_layout(profile_region_fig), use_container_width=True)

with overview_tab:
    st.markdown('<p class="section-note">Board-level trend view of revenue, profit, production, and year-over-year growth.</p>', unsafe_allow_html=True)
    left, right = st.columns([1.35, 1])

    trend_fig = go.Figure()
    trend_fig.add_trace(
        go.Scatter(
            x=yearly_summary["Year"],
            y=yearly_summary["Revenue"],
            mode="lines+markers",
            name="Revenue",
            line=dict(color="#38bdf8", width=4),
            marker=dict(size=9),
        )
    )
    trend_fig.add_trace(
        go.Scatter(
            x=yearly_summary["Year"],
            y=yearly_summary["Profit"],
            mode="lines+markers",
            name="Profit",
            line=dict(color="#f59e0b", width=4),
            marker=dict(size=9),
        )
    )
    trend_fig.update_layout(title="Revenue and Profit Trend")
    left.plotly_chart(apply_chart_layout(trend_fig), use_container_width=True)

    gauge_fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=profit_margin,
            number={"suffix": "%"},
            title={"text": "Profit Margin Health"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#38bdf8"},
                "steps": [
                    {"range": [0, 30], "color": "#312e81"},
                    {"range": [30, 60], "color": "#1e3a8a"},
                    {"range": [60, 100], "color": "#0e7490"},
                ],
                "threshold": {
                    "line": {"color": "#fb7185", "width": 4},
                    "thickness": 0.75,
                    "value": profit_margin,
                },
            },
        )
    )
    right.plotly_chart(apply_chart_layout(gauge_fig), use_container_width=True)

    growth_fig = px.bar(
        yearly_summary,
        x="Year",
        y="Revenue_Growth",
        color="Revenue_Growth",
        color_continuous_scale=["#fb7185", "#1e3a8a", "#38bdf8"],
        title="Year-over-Year Revenue Growth %",
    )
    st.plotly_chart(apply_chart_layout(growth_fig, height=360), use_container_width=True)

with crop_tab:
    st.markdown('<p class="section-note">Crop profitability, yield quality, and portfolio contribution analysis.</p>', unsafe_allow_html=True)
    left, right = st.columns(2)

    crop_profit_fig = px.bar(
        crop_summary,
        x="Crop",
        y="Profit",
        color="Profit_Margin",
        text_auto=".2s",
        color_continuous_scale=["#fb7185", "#f59e0b", "#38bdf8"],
        title="Crop-wise Profitability Ranked by Margin",
    )
    left.plotly_chart(apply_chart_layout(crop_profit_fig), use_container_width=True)

    bubble_fig = px.scatter(
        crop_summary,
        x="Average_Yield",
        y="Profit_Margin",
        size="Revenue",
        color="Crop",
        hover_data=["Revenue", "Profit", "Production", "Area"],
        title="Crop Portfolio Matrix: Yield vs Margin vs Revenue",
    )
    right.plotly_chart(apply_chart_layout(bubble_fig), use_container_width=True)

    treemap_fig = px.treemap(
        crop_summary,
        path=["Crop"],
        values="Revenue",
        color="Profit_Margin",
        color_continuous_scale=["#fb7185", "#1e3a8a", "#38bdf8"],
        title="Revenue Contribution by Crop",
    )
    st.plotly_chart(apply_chart_layout(treemap_fig, height=470), use_container_width=True)

with region_tab:
    st.markdown('<p class="section-note">Regional performance leaderboard for strategic expansion and operational planning.</p>', unsafe_allow_html=True)
    left, right = st.columns([1.1, 1])

    region_fig = px.bar(
        region_summary,
        x="Region",
        y="Revenue",
        color="Profit",
        text_auto=".2s",
        color_continuous_scale=["#172554", "#22d3ee", "#38bdf8"],
        title="Region-wise Revenue and Profit Strength",
    )
    left.plotly_chart(apply_chart_layout(region_fig), use_container_width=True)

    region_bubble = px.scatter(
        region_summary,
        x="Production",
        y="Profit_Margin",
        size="Revenue",
        color="Region",
        hover_data=["Average_Yield", "Area", "Profit"],
        title="Regional Efficiency Matrix",
    )
    right.plotly_chart(apply_chart_layout(region_bubble), use_container_width=True)

    heatmap_data = filtered.pivot_table(
        index="Region",
        columns="Crop",
        values="Profit",
        aggfunc="sum",
        fill_value=0,
    )
    heatmap_fig = px.imshow(
        heatmap_data,
        aspect="auto",
        color_continuous_scale=["#312e81", "#1e3a8a", "#38bdf8"],
        title="Profit Heatmap: Region x Crop",
    )
    st.plotly_chart(apply_chart_layout(heatmap_fig, height=500), use_container_width=True)

with weather_tab:
    st.markdown('<p class="section-note">Yield sensitivity analysis across rainfall and temperature patterns.</p>', unsafe_allow_html=True)
    left, right = st.columns(2)

    weather_scatter = px.scatter(
        filtered,
        x="Rainfall_mm",
        y="Yield_Tonnes_Per_Hectare",
        color="Crop",
        size="Area_Hectares",
        hover_data=["Year", "Region", "Season", "Profit"],
        title="Rainfall Impact on Yield",
    )
    left.plotly_chart(apply_chart_layout(weather_scatter), use_container_width=True)

    temp_scatter = px.scatter(
        filtered,
        x="Temperature_C",
        y="Yield_Tonnes_Per_Hectare",
        color="Season",
        size="Production_Tonnes",
        hover_data=["Year", "Region", "Crop", "Revenue"],
        title="Temperature Impact on Yield",
    )
    right.plotly_chart(apply_chart_layout(temp_scatter), use_container_width=True)

    weather_summary = filtered.copy()
    weather_summary["Rainfall_Category"] = pd.cut(
        weather_summary["Rainfall_mm"],
        bins=[0, 600, 1000, 2000],
        labels=["Low Rainfall", "Normal Rainfall", "High Rainfall"],
    )
    rainfall_summary = (
        weather_summary.groupby("Rainfall_Category", observed=True)
        .agg(
            Average_Yield=("Yield_Tonnes_Per_Hectare", "mean"),
            Total_Production=("Production_Tonnes", "sum"),
            Total_Profit=("Profit", "sum"),
        )
        .reset_index()
    )
    rainfall_fig = px.bar(
        rainfall_summary,
        x="Rainfall_Category",
        y="Average_Yield",
        color="Total_Profit",
        text_auto=".2f",
        color_continuous_scale=["#fb7185", "#f59e0b", "#38bdf8"],
        title="Average Yield by Rainfall Category",
    )
    st.plotly_chart(apply_chart_layout(rainfall_fig, height=370), use_container_width=True)

with cost_tab:
    st.markdown('<p class="section-note">Cost control view across fertilizer, pesticide, irrigation, labor, and transport.</p>', unsafe_allow_html=True)
    cost_columns = [
        "Fertilizer_Cost",
        "Pesticide_Cost",
        "Irrigation_Cost",
        "Labor_Cost",
        "Storage_Transport_Cost",
    ]
    cost_summary = filtered[cost_columns].sum().reset_index()
    cost_summary.columns = ["Cost Category", "Amount"]
    cost_summary["Cost Category"] = cost_summary["Cost Category"].str.replace("_", " ", regex=False)

    left, right = st.columns(2)
    donut_fig = px.pie(
        cost_summary,
        names="Cost Category",
        values="Amount",
        hole=0.55,
        title="Operating Cost Distribution",
        color_discrete_sequence=["#38bdf8", "#22d3ee", "#f59e0b", "#2563eb", "#fb7185"],
    )
    left.plotly_chart(apply_chart_layout(donut_fig), use_container_width=True)

    cost_year = filtered.groupby("Year", as_index=False)[cost_columns].sum()
    cost_year_long = cost_year.melt(id_vars="Year", var_name="Cost Category", value_name="Amount")
    cost_year_long["Cost Category"] = cost_year_long["Cost Category"].str.replace("_", " ", regex=False)
    stack_fig = px.area(
        cost_year_long,
        x="Year",
        y="Amount",
        color="Cost Category",
        title="Yearly Cost Composition",
        color_discrete_sequence=["#38bdf8", "#22d3ee", "#f59e0b", "#2563eb", "#fb7185"],
    )
    right.plotly_chart(apply_chart_layout(stack_fig), use_container_width=True)

with data_tab:
    st.markdown('<p class="section-note">Filtered source table for audit, viva explanation, and export.</p>', unsafe_allow_html=True)
    st.download_button(
        label="Download Filtered Dataset CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="bindisa_filtered_agriculture_data.csv",
        mime="text/csv",
    )
    st.dataframe(filtered, use_container_width=True, height=560)

