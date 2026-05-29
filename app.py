import base64
import mimetypes
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Maruti Suzuki | Drive The Future",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ASSET_DIR = Path(__file__).resolve().parent / "assets"


def encode_asset(filename: str) -> str:
    file_path = ASSET_DIR / filename
    if not file_path.exists():
        raise FileNotFoundError(f"Missing asset file: {file_path}")
    mime_type, _ = mimetypes.guess_type(file_path.name)
    mime_type = mime_type or "application/octet-stream"
    encoded = base64.b64encode(file_path.read_bytes()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"


asset_map = {
    "hero_banner": "5865ffa3-87da-42c1-9faa-75d428ff7084.png",
    "Swift": "swift.avif",
    "Baleno": "baleno.avif",
    "Fronx": "fronx.avif",
    "Brezza": "brezza.avif",
    "Grand Vitara": "grand-vitara.avif",
    "Jimny": "Jimny.avif",
    "Dzire": "Dzire-430X260.avif",
    "Ertiga": "ertiga.avif",
}

asset_urls = {key: encode_asset(filename) for key, filename in asset_map.items()}

hero_banner_uri = asset_urls["hero_banner"]

st.markdown(
    f"""
    <style>
    :root {{
        --accent: #E31837;
        --accent-soft: rgba(227, 24, 55, 0.18);
        --bg-main: #040404;
        --panel-bg: rgba(14, 14, 14, 0.88);
        --panel-border: rgba(255, 255, 255, 0.08);
        --text-main: #FFFFFF;
        --text-soft: rgba(255, 255, 255, 0.72);
        --shadow: 0 30px 80px rgba(0, 0, 0, 0.40);
    }}

    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
        margin: 0;
        padding: 0;
        background:#f5f7fa;
        color:#111827;
    }}

    .block-container {{
        padding-top: 0rem !important;
        margin-top: 0rem !important;
    }}

    .main-container {{
        padding-top: 0px !important;
        margin-top: 0px !important;
    }}

    .header {{
        width:100%;
        max-width:1440px;
        min-height:88px;
        height:88px;
        margin:0 auto;
        padding:0 26px;
        display:flex;
        align-items:center;
        justify-content:space-between;
        gap:20px;
        border-radius:999px;
        background:rgba(8, 8, 8, 0.84);
        border:1px solid rgba(255,255,255,0.12);
        box-shadow:0 20px 50px rgba(0,0,0,0.30);
        backdrop-filter:blur(10px);
        overflow:visible;
        position:relative;
        z-index:10;
    }}

    .header-left {{
        display:flex;
        align-items:center;
        min-height:100%;
        margin:0;
        padding:0;
    }}

    .brand-container {{
        display:flex;
        flex-direction:column;
        justify-content:center;
        align-items:flex-start;
        gap:5px;
        margin:0;
        padding:0;
    }}

    .brand-title {{
        margin:0;
        padding:0;
        color:#fff;
        font-size:1.08rem;
        line-height:1;
        letter-spacing:0.16em;
        text-transform:uppercase;
        font-weight:800;
    }}

    .brand-subtitle {{
        display:block;
        margin:0;
        padding:0;
        color:rgba(255,255,255,0.76);
        font-size:0.58rem;
        line-height:1;
        letter-spacing:0.16em;
        text-transform:uppercase;
        font-weight:600;
    }}

    .nav-links {{
        display:flex;
        align-items:center;
        justify-content:flex-end;
        gap:18px;
        height:100%;
        flex-wrap:nowrap;
    }}

    .nav-links a {{
        display:inline-flex;
        align-items:center;
        min-height:0;
        text-decoration:none;
        color:rgba(255,255,255,0.82);
        padding:0;
        border-radius:999px;
        font-size:0.66rem;
        letter-spacing:0.16em;
        text-transform:uppercase;
        transition:color 0.22s ease;
        line-height:1;
        font-weight:600;
    }}

    .nav-links a:hover {{
        color:#fff;
    }}

    [data-testid="stAppViewContainer"] > .main {{
        padding-top: 0 !important;
        background:
            radial-gradient(circle at top, rgba(227,24,55,0.18), transparent 25%),
            linear-gradient(180deg, #030303, #000000 35%, #010101);
        color: var(--text-main);
    }}

    .site-shell {{
        width:100%;
        max-width:1440px;
        margin:0 auto;
        padding:20px 24px 0;
    }}

    .hero-section {{
        margin-top:24px;
        min-height:72vh;
        border-radius:32px;
        border:1px solid rgba(255,255,255,0.08);
        box-shadow:0 32px 90px rgba(0,0,0,0.38);
        display:flex;
        align-items:stretch;
        background-image:
            linear-gradient(90deg, rgba(2,2,2,0.78) 20%, rgba(2,2,2,0.48) 52%, rgba(2,2,2,0.24) 100%),
            url("{hero_banner_uri}");
        background-size: cover;
        background-position: center 36%;
        background-repeat: no-repeat;
        overflow:hidden;
    }}

    .hero-overlay {{
        flex:1;
        display:grid;
        grid-template-columns:1.05fr 0.95fr;
        align-items:center;
        gap:32px;
        min-height:72vh;
        padding:32px 34px;
        background: linear-gradient(90deg, rgba(3,3,3,0.62), rgba(3,3,3,0.18));
    }}

    .hero-copy {{
        display:flex;
        flex-direction:column;
        justify-content:center;
        gap:18px;
        max-width:760px;
        min-height:100%;
        align-self:center;
        padding:28px 30px;
        border-radius:28px;
        background:rgba(0,0,0,0.38);
        border:1px solid rgba(255,255,255,0.1);
        box-shadow:0 18px 44px rgba(0,0,0,0.28);
        backdrop-filter:blur(4px);
    }}

    .hero-copy .eyebrow {{
        display:inline-flex;
        align-items:center;
        width:fit-content;
        padding:8px 12px;
        border-radius:999px;
        background:rgba(227,24,55,0.16);
        border:1px solid rgba(255,255,255,0.13);
        color:#ffe5e8;
        font-size:0.58rem;
        letter-spacing:0.2em;
        text-transform:uppercase;
        font-weight:700;
    }}

    .hero-copy h1 {{
        margin:0;
        font-size:64px;
        line-height:1.05;
        letter-spacing:-0.04em;
        color:#fff;
        font-weight:800;
    }}

    .hero-copy p {{
        margin:0;
        max-width:700px;
        color:rgba(255,255,255,0.85);
        font-size:18px;
        line-height:1.62;
        font-weight:500;
    }}

    .cta-row {{
        display:flex;
        gap:12px;
        flex-wrap:wrap;
        margin-top:6px;
    }}

    .cta-primary, .cta-secondary {{
        display:inline-flex;
        align-items:center;
        justify-content:center;
        min-height:48px;
        border-radius:999px;
        padding:0 18px;
        text-decoration:none;
        font-weight:800;
        font-size:0.84rem;
        transition:all 0.22s ease;
    }}

    .cta-primary {{
        background:linear-gradient(180deg, #ff5f69, var(--accent));
        color:#fff;
        box-shadow:0 14px 26px rgba(227,24,55,0.24);
    }}

    .cta-secondary {{
        background:rgba(255,255,255,0.08);
        border:1px solid rgba(255,255,255,0.16);
        color:#fff;
        backdrop-filter:blur(6px);
    }}

    .cta-primary:hover, .cta-secondary:hover {{
        filter:brightness(1.04);
    }}

    .hero-stat-grid {{
        display:grid;
        grid-template-columns:repeat(2,minmax(0,1fr));
        gap:12px;
        width:100%;
        max-width:540px;
        grid-auto-rows:1fr;
        margin-top:6px;
    }}

    .hero-stat-card {{
        min-height:88px;
        display:flex;
        flex-direction:column;
        justify-content:center;
        border-radius:20px;
        padding:16px 17px;
        background:rgba(11,11,11,0.74);
        border:1px solid rgba(255,255,255,0.12);
        backdrop-filter:blur(10px);
    }}

    .hero-visual {{
        display:flex;
        align-items:center;
        justify-content:center;
        min-height:100%;
    }}

    .hero-visual img {{
        width:100%;
        max-width:680px;
        height:auto;
        max-height:68vh;
        object-fit:contain;
        filter: drop-shadow(0 24px 60px rgba(0,0,0,0.40));
        border-radius:28px;
    }}

    .hero-stat-card .label {{
        display:block;
        color:rgba(255,255,255,0.72);
        font-size:0.67rem;
        letter-spacing:0.16em;
        text-transform:uppercase;
        margin-bottom:8px;
        font-weight:700;
    }}

    .hero-stat-card .value {{
        display:block;
        color:#fff;
        font-size:1.28rem;
        font-weight:800;
    }}

    .section-block {{
        padding:80px 0;
        margin:0;
    }}


    .section-heading {{
        display:flex;
        flex-direction:column;
        align-items:flex-start;
        gap:0;
        margin-bottom:0;
    }}

    .section-heading h2 {{
        margin:0 0 16px 0;
        color:#111827 !important;
        font-size:48px;
        line-height:1.1;
        font-weight:800;
        letter-spacing:-0.03em;
    }}

    .section-heading p {{
        margin:0;
        color:rgba(255,255,255,0.85) !important;
        max-width:760px;
        line-height:1.7;
        font-weight:500;
        font-size:18px;
    }}

    .card-grid,
    .feature-grid,
    .review-grid,
    .split-layout {{
        margin-top:40px;
    }}

    .card-grid {{
        display:grid;
        gap:20px;
        grid-template-columns:repeat(4,minmax(0,1fr));
        align-items:stretch;
    }}

    .card-panel {{
        border-radius:30px;
        padding:20px;
        background:rgba(18,18,21,0.96);
        border:1px solid rgba(255,255,255,0.1);
        box-shadow:0 24px 56px rgba(0,0,0,0.28);
        display:flex;
        flex-direction:column;
        height:100%;
        min-height:100%;
    }}

    .card-panel img {{
        width:100%;
        height:230px;
        object-fit:cover;
        border-radius:22px;
        margin-bottom:16px;
    }}

    .card-copy {{
        display:flex;
        flex-direction:column;
        gap:14px;
        flex:1;
    }}

    .eyebrow-soft {{
        display:inline-flex;
        align-items:center;
        width:fit-content;
        padding:6px 10px;
        border-radius:999px;
        background:rgba(227,24,55,0.16);
        border:1px solid rgba(255,255,255,0.08);
        color:#ffc0c8;
        font-size:0.54rem;
        letter-spacing:0.16em;
        text-transform:uppercase;
        font-weight:700;
    }}

    .model-name {{
        margin:0;
        color:#ffffff !important;
        font-size:36px;
        line-height:1.05;
        font-weight:700;
    }}

    .model-meta {{
        display:flex;
        justify-content:space-between;
        align-items:center;
        gap:10px;
        color:rgba(255,255,255,0.88);
        font-size:14px;
        font-weight:600;
    }}

    .model-list {{
        margin:0;
        padding-left:18px;
        color:rgba(255,255,255,0.9);
        line-height:1.55;
        flex:1;
        font-weight:500;
        display:flex;
        flex-direction:column;
        gap:6px;
    }}

    .model-list li + li {{ margin-top:0; }}

    .vehicle-card {{
        background:#2f2f34 !important;
        border:1px solid rgba(255,255,255,0.08);
    }}

    .vehicle-title {{
        color:#ffffff !important;
        font-size:36px;
        line-height:1.05;
        font-weight:800;
        opacity:1 !important;
        margin:0;
    }}

    .vehicle-price {{
        color:#ffffff !important;
        font-size:18px;
        font-weight:700;
    }}

    .vehicle-fuel {{
        color:#f0f0f0 !important;
        font-size:14px;
        font-weight:600;
    }}

    .vehicle-features {{
        color:#f2f2f2 !important;
        opacity:1 !important;
    }}

    .vehicle-features li {{
        color:#f2f2f2 !important;
    }}

    .learn-more {{
        margin-top:auto;
        display:inline-flex;
        align-items:center;
        justify-content:center;
        min-height:48px;
        width:100%;
        border-radius:14px;
        padding:0 14px;
        text-decoration:none;
        color:#111;
        background:#fff;
        font-weight:800;
        font-size:0.78rem;
    }}

    .feature-grid {{
        display:grid;
        grid-template-columns:repeat(5,minmax(0,1fr));
        gap:20px;
        align-items:stretch;
    }}

    .feature-card {{
        padding:20px;
        min-height:220px;
        display:flex;
        flex-direction:column;
        gap:14px;
        height:100%;
        background:rgba(18,18,21,0.96);
        border:1px solid rgba(255,255,255,0.1);
        border-radius:28px;
        box-shadow:0 20px 50px rgba(0,0,0,0.26);
    }}

    .feature-icon {{
        width:36px;
        height:36px;
        display:grid;
        place-items:center;
        border-radius:10px;
        background:linear-gradient(180deg, rgba(227,24,55,0.96), rgba(227,24,55,0.58));
        color:#fff;
        font-size:1rem;
    }}

    .feature-card h3 {{
        margin:0;
        color:#fff;
        font-size:28px;
        line-height:1.1;
        font-weight:700;
    }}

    .feature-card p {{
        margin:0;
        color:rgba(255,255,255,0.85);
        line-height:1.6;
        font-size:18px;
        font-weight:500;
    }}

    .review-grid {{
        display:grid;
        grid-template-columns:repeat(3,minmax(0,1fr));
        gap:20px;
        align-items:stretch;
    }}

    .review-card {{
        min-height:250px;
        display:flex;
        flex-direction:column;
        justify-content:space-between;
        background:rgba(18,18,21,0.96);
        border:1px solid rgba(255,255,255,0.1);
        border-radius:30px;
        padding:20px;
        box-shadow:0 20px 50px rgba(0,0,0,0.26);
    }}

    .review-head {{
        display:flex;
        align-items:center;
        gap:12px;
        margin-bottom:10px;
    }}

    .avatar {{
        width:36px;
        height:36px;
        border-radius:999px;
        display:grid;
        place-items:center;
        background:linear-gradient(180deg, #fff, #dedede);
        color:#111;
        font-weight:800;
        font-size:0.74rem;
    }}

    .review-meta strong {{
        color:#fff;
        display:block;
        font-size:1rem;
        font-weight:700;
    }}

    .review-meta span {{
        display:block;
        color:rgba(255,255,255,0.68);
        font-size:0.72rem;
        margin-top:3px;
    }}

    .stars {{
        color:#ffc857;
        letter-spacing:0.1em;
        font-size:0.84rem;
    }}

    .review-card p {{
        margin:10px 0 0 0;
        color:rgba(255,255,255,0.85);
        line-height:1.62;
        flex:1;
        font-size:18px;
        font-weight:500;
    }}

    .split-layout {{
        display:grid;
        grid-template-columns:repeat(2, minmax(0, 1fr));
        gap:20px;
        max-width:1440px;
        margin:0 auto;
        align-items:stretch;
    }}

    .calc-card, .locator-card, .form-card {{
        padding:22px;
        min-height:100%;
        display:flex;
        flex-direction:column;
        justify-content:space-between;
        gap:14px;
        background:rgba(18,18,21,0.96);
        border:1px solid rgba(255,255,255,0.1);
        border-radius:30px;
        box-shadow:0 20px 50px rgba(0,0,0,0.26);
    }}

    .summary-box {{
        margin-top:14px;
        border-radius:22px;
        background:#1e293b !important;
        border:1px solid #475569 !important;
        padding:14px 15px;
    }}

    .summary-row {{
        display:flex;
        justify-content:space-between;
        align-items:center;
        gap:12px;
        color:#ffffff !important;
        font-size:15px;
        margin-top:10px;
    }}

    .summary-row:first-child {{ margin-top:0; }}

    .summary-value {{
        color:ffffff !important;
        font-size:16px;
        font-weight:800;
    }}

    .dealer-list {{
        display:flex;
        flex-direction:column;
        gap:10px;
        margin-top:14px;
    }}

    .dealer-item {{
        border-radius:18px;
        padding:13px 14px;
        background:rgba(255,255,255,0.06);
        border:1px solid rgba(255,255,255,0.1);
        display:flex;
        justify-content:space-between;
        align-items:center;
        gap:12px;
    }}

    .dealer-item strong {{
        display:block;
        color:#fff;
        font-size:0.96rem;
    }}

    .dealer-item span {{
        display:block;
        margin-top:4px;
        color:rgba(255,255,255,0.76);
        font-size:0.72rem;
    }}

    .dealer-badge {{
        display:inline-flex;
        padding:6px 8px;
        border-radius:999px;
        background:rgba(227,24,55,0.16);
        color:#ffc3cc;
        font-size:0.52rem;
        letter-spacing:0.14em;
        text-transform:uppercase;
    }}

    .stTextInput > div > div > input,
    .stSelectbox > div > div > div,
    .stDateInput > div > div > input,
    .stTextArea > div > textarea,
    .stNumberInput > div > div > input {{
        background:rgba(255,255,255,0.06) !important;
        color:#fff !important;
        border:1px solid rgba(255,255,255,0.14) !important;
        border-radius:12px !important;
    }}

    .section-copy {{
        color:#f1f5f9 !important;
        margin:10px 0 0 0;
        line-height:1.6;
        font-size:18px;
        font-weight:500;
    }}

    .footer-panel {{
        margin-top:0;
        border-radius:30px;
        padding:18px 20px;
        background:rgba(10,10,10,0.92);
        border:1px solid rgba(255,255,255,0.1);
        display:grid;
        grid-template-columns:1.15fr auto auto;
        align-items:center;
        gap:18px;
    }}

    .footer-brand {{
        display:flex;
        flex-direction:column;
        gap:8px;
    }}

    .footer-brand-copy strong {{
        display:block;
        color:#fff;
        font-size:0.96rem;
        letter-spacing:0.16em;
        text-transform:uppercase;
        font-weight:800;
    }}

    .footer-brand-copy span {{
        display:block;
        margin-top:3px;
        color:rgba(255,255,255,0.74);
        font-size:0.58rem;
        letter-spacing:0.16em;
        text-transform:uppercase;
        font-weight:500;
    }}

    .footer-copy p {{
        margin:0;
        color:rgba(255,255,255,0.85);
        line-height:1.5;
        font-size:15px;
    }}

    .footer-center {{
        display:flex;
        justify-content:center;
    }}

    .footer-right {{
        display:flex;
        justify-content:flex-end;
        text-align:right;
    }}

    .social-row {{
        display:flex;
        justify-content:center;
        gap:10px;
    }}

    .social-row span {{
        width:30px;
        height:30px;
        border-radius:999px;
        display:grid;
        place-items:center;
        background:rgba(255,255,255,0.08);
        border:1px solid rgba(255,255,255,0.12);
        color:#fff;
        font-size:0.68rem;
        font-weight:800;
    }}

    @media (max-width:1280px) {{
        .hero-overlay {{ grid-template-columns:1fr; min-height:auto; padding:24px; }}
        .hero-copy {{ padding:22px; }}
        .hero-visual {{ margin-top:12px; }}
        .hero-copy h1 {{ font-size:56px; }}
        .card-grid {{ grid-template-columns:repeat(2,1fr); }}
        .feature-grid {{ grid-template-columns:repeat(3,1fr); }}
        .review-grid {{ grid-template-columns:repeat(2,1fr); }}
        .split-layout {{ grid-template-columns:1fr; }}
    }}

    @media (max-width:900px) {{
        .header {{
            min-height:88px;
            height:auto;
            padding:12px 18px;
            border-radius:28px;
            align-items:center;
            flex-wrap:wrap;
        }}
        .header-left {{ min-height:auto; }}
        .nav-links {{
            width:100%;
            justify-content:flex-start;
            flex-wrap:wrap;
            gap:10px 14px;
        }}
        .hero-copy h1 {{ font-size:48px; }}
    }}

    @media (max-width:640px) {{
        .site-shell {{ padding-left:14px; padding-right:14px; }}
        .header {{ padding:12px 14px; }}
        .brand-title {{ font-size:1rem; }}
        .brand-subtitle {{ font-size:0.52rem; }}
        .nav-links a {{ font-size:0.58rem; }}
        .hero-section {{ border-radius:24px; }}
        .hero-overlay {{ padding:18px; }}
        .hero-copy h1 {{ font-size:40px; }}
        .hero-copy p {{ font-size:16px; }}
        .hero-stat-grid {{ grid-template-columns:1fr; }}
        .card-grid, .feature-grid, .review-grid {{ grid-template-columns:1fr; }}
        .footer-panel {{ grid-template-columns:1fr; align-items:flex-start; }}
        .footer-center, .footer-right {{ justify-content:flex-start; text-align:left; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div id="home"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="site-shell">
        <div class="header">
            <div class="header-left">
                <div class="brand-container">
                    <strong class="brand-title">Maruti Suzuki</strong>
                    <span class="brand-subtitle">Premium Mobility</span>
                </div>
            </div>
            <div class="nav-links">
                <a href="#home">Home</a>
                <a href="#models">Cars</a>
                <a href="#why-maruti">Services</a>
                <a href="#reviews">About</a>
                <a href="#contact">Contact</a>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="site-shell">
        <section class="hero-section">
            <div class="hero-overlay">
                <div class="hero-copy">
                    <div class="eyebrow">✨ Premium Mobility • Maruti Suzuki</div>
                    <h1>Drive The Future With Maruti Suzuki</h1>
                    <p>India's most trusted automobile brand with innovation, safety and performance. Discover refined design, dependable engineering, and a premium ownership experience across every road.</p>
                    <div class="cta-row">
                        <a class="cta-primary" href="#models">Explore Cars</a>
                        <a class="cta-secondary" href="#contact">Book Test Drive</a>
                    </div>
                    <div class="hero-stat-grid">
                        <div class="hero-stat-card"><span class="label">Experience</span><span class="value">40+ Years</span></div>
                        <div class="hero-stat-card"><span class="label">Customers</span><span class="value">25M+</span></div>
                        <div class="hero-stat-card"><span class="label">Centers</span><span class="value">4,000+</span></div>
                        <div class="hero-stat-card"><span class="label">Innovation</span><span class="value">Smart Tech</span></div>
                    </div>
                </div>
                <div class="hero-visual">
                    <img src="{asset_urls['Grand Vitara']}" alt="Maruti Grand Vitara" />
                </div>
            </div>
        </section>
    </div>
    """,
    unsafe_allow_html=True,
)

featured_cars = [
    {
        "name": "Swift",
        "price": "₹6.49 Lakh*",
        "fuel": "Petrol | CNG",
        "features": ["1.2L Dual Jet Engine", "7-inch SmartPlay Studio", "6 Airbags"],
        "image": asset_urls["Swift"],
    },
    {
        "name": "Baleno",
        "price": "₹6.66 Lakh*",
        "fuel": "Petrol | Hybrid",
        "features": ["CVT Automatic", "Premium Cabin", "Advanced Safety"],
        "image": asset_urls["Baleno"],
    },
    {
        "name": "Fronx",
        "price": "₹7.51 Lakh*",
        "fuel": "Petrol",
        "features": ["SUV Styling", "LED Lighting", "Connected Tech"],
        "image": asset_urls["Fronx"],
    },
    {
        "name": "Brezza",
        "price": "₹8.34 Lakh*",
        "fuel": "Petrol | Diesel",
        "features": ["360° View Camera", "Comfort Seats", "Stability Control"],
        "image": asset_urls["Brezza"],
    },
    {
        "name": "Grand Vitara",
        "price": "₹10.70 Lakh*",
        "fuel": "Petrol | Hybrid",
        "features": ["All-Grip AWD", "Panoramic Sunroof", "Adaptive Cruise"],
        "image": asset_urls["Grand Vitara"],
    },
    {
        "name": "Jimny",
        "price": "₹12.74 Lakh*",
        "fuel": "Petrol",
        "features": ["4WD Adventure", "Waterproof Cabin", "Rugged Design"],
        "image": asset_urls["Jimny"],
    },
    {
        "name": "Dzire",
        "price": "₹6.79 Lakh*",
        "fuel": "Petrol | CNG",
        "features": ["Compact Sedan", "Fuel Saver", "City Comfort"],
        "image": asset_urls["Dzire"],
    },
    {
        "name": "Ertiga",
        "price": "₹8.84 Lakh*",
        "fuel": "Petrol | CNG",
        "features": ["7-Seater MPV", "Flexible Cabin", "Family Comfort"],
        "image": asset_urls["Ertiga"],
    },
]

st.markdown('<div id="models"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Latest Models</h2>
                <p>Premium hatchbacks, sedans, SUVs, and MPVs built for Indian roads with premium comfort, safety, and performance.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="card-grid">', unsafe_allow_html=True)
model_cols = st.columns(4, gap="large")
for index, car in enumerate(featured_cars):
    with model_cols[index % 4]:
        st.markdown(
            f"""
            <div class="card-panel vehicle-card">
                <img src="{car['image']}" alt="{car['name']}" />
                <div class="card-copy">
                    <div class="eyebrow-soft">{car['name']}</div>
                    <h3 class="model-name vehicle-title">{car['name']}</h3>
                    <div class="model-meta">
                        <span class="vehicle-price">{car['price']}</span>
                        <span class="vehicle-fuel">{car['fuel']}</span>
                    </div>
                    <ul class="model-list vehicle-features">
                        <li>{car['features'][0]}</li>
                        <li>{car['features'][1]}</li>
                        <li>{car['features'][2]}</li>
                    </ul>
                    <a class="learn-more" href="#contact">Learn More</a>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div id="why-maruti"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Why Maruti Suzuki</h2>
                <p>Trusted across generations for engineering quality, service assurance, and cars designed for every Indian road.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

why_items = [
    ("🛡️", "Safety", "Advanced airbags, stability control, and driver assistance features across the lineup."),
    ("⚙️", "Reliability", "Long-life engineering built for high usage, harsh roads, and dependable performance."),
    ("🔧", "Service Network", "4,000+ service centers backed by trained professionals and genuine parts."),
    ("⛽", "Fuel Efficiency", "Smart engines and efficient drivetrains designed to reduce running costs."),
    ("💡", "Technology", "Connected infotainment, intuitive controls, and modern comfort features."),
]

st.markdown('<div class="feature-grid">', unsafe_allow_html=True)
feature_cols = st.columns(5, gap="large")
for index, (icon, title, description) in enumerate(why_items):
    with feature_cols[index % 5]:
        st.markdown(
            f"""
            <div class="card-panel feature-card">
                <div class="feature-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div id="reviews"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Customer Reviews</h2>
                <p>Ownership experiences from customers who value reliability, comfort, and premium support.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

reviews = [
    {"name": "Kavya Rao", "city": "Bengaluru", "quote": "The Grand Vitara feels premium and confident. The cabin is polished, the service support is excellent, and the efficiency is impressive."},
    {"name": "Aarav Mehta", "city": "Mumbai", "quote": "The Baleno is ideal for city commutes. It blends comfort, modern technology, and low running costs in a dependable package."},
    {"name": "Priya Nair", "city": "Chennai", "quote": "The Ertiga gives us comfort and space without compromising on fuel efficiency. The after-sales support has been seamless."},
]

st.markdown('<div class="review-grid">', unsafe_allow_html=True)
review_cols = st.columns(3, gap="large")
for index, review in enumerate(reviews):
    with review_cols[index % 3]:
        st.markdown(
            f"""
            <div class="card-panel review-card">
                <div class="review-head">
                    <div class="avatar">{review['name'].split()[0][0]}{review['name'].split()[1][0]}</div>
                    <div class="review-meta">
                        <strong>{review['name']}</strong>
                        <span>{review['city']}</span>
                    </div>
                </div>
                <div class="stars">★★★★★</div>
                <p>{review['quote']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Dealer Locator & Test Drive</h2>
                <p>Find your nearest authorized dealer and book a premium test drive with our product specialists.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="split-layout">', unsafe_allow_html=True)
split_cols = st.columns([1, 1], gap="large")
with split_cols[0]:
    st.markdown(
        """
        <div class="card-panel calc-card">
            <div class="eyebrow-soft">Finance Calculator</div>
            <h3 class="model-name">Estimate Your EMI</h3>
            <p class="section-copy">Compare loan amounts, interest rates, and tenure to plan your purchase with confidence.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("finance_calculator"):
        loan_amount = st.number_input("Car Loan Amount (₹)", min_value=100000, max_value=5000000, value=800000, step=10000)
        annual_rate = st.slider("Interest Rate (%)", min_value=6.0, max_value=18.0, value=9.5, step=0.1)
        tenure_years = st.slider("Loan Tenure (Years)", min_value=1, max_value=7, value=5, step=1)
        calc_submitted = st.form_submit_button("Calculate EMI", use_container_width=True)

        if calc_submitted:
            monthly_rate = annual_rate / 100 / 12
            total_months = tenure_years * 12
            emi = loan_amount * monthly_rate * ((1 + monthly_rate) ** total_months) / (((1 + monthly_rate) ** total_months) - 1)
            total_payable = emi * total_months
            total_interest = total_payable - loan_amount
            st.session_state["finance_result"] = {
                "emi": emi,
                "total_payable": total_payable,
                "total_interest": total_interest,
            }

    result = st.session_state.get("finance_result")
    st.markdown(
        f"""
        <div class="summary-box">
            <div class="summary-row"><span>Estimated Monthly EMI</span><span class="summary-value">₹{result['emi']:,.0f}</span></div>
            <div class="summary-row"><span>Total Payable</span><span class="summary-value">₹{result['total_payable']:,.0f}</span></div>
            <div class="summary-row"><span>Total Interest</span><span class="summary-value">₹{result['total_interest']:,.0f}</span></div>
        </div>
        """
        if result else
        """
        <div class="summary-box">
            <div class="summary-row"><span>Estimated Monthly EMI</span><span class="summary-value">₹0</span></div>
            <div class="summary-row"><span>Total Payable</span><span class="summary-value">₹0</span></div>
            <div class="summary-row"><span>Total Interest</span><span class="summary-value">₹0</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with split_cols[1]:
    st.markdown(
        """
        <div class="card-panel locator-card">
            <div class="eyebrow-soft">Dealer Locator</div>
            <h3 class="model-name">Authorized Centers</h3>
            <p class="section-copy">Explore premium sales and service points across major cities.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    dealer_map = {
        "Mumbai": [
            ("Maruti Suzuki Arena - Andheri", "Sales + Service", "9:00 AM - 7:00 PM"),
            ("Maruti Suzuki True Value - Thane", "Finance + Pre-owned", "10:00 AM - 6:00 PM"),
        ],
        "Delhi": [
            ("Maruti Suzuki Arena - Gurgaon", "SUV & Sedan Specialist", "9:00 AM - 8:00 PM"),
            ("Maruti Suzuki - Najafgarh", "Test Drive + Service", "9:00 AM - 6:30 PM"),
        ],
        "Bengaluru": [
            ("Maruti Suzuki Arena - Whitefield", "Premium Mobility", "9:00 AM - 7:00 PM"),
            ("Maruti Suzuki - Electronic City", "Corporate Support", "10:00 AM - 6:00 PM"),
        ],
    }

    dealer_city = st.selectbox("Choose City", list(dealer_map.keys()), index=0)
    dealer_items = dealer_map[dealer_city]

    dealer_html = "".join(
        f"""
        <div class="dealer-item">
            <div>
                <strong>{name}</strong>
                <span>{tag}</span>
            </div>
            <div class="dealer-badge">{hours}</div>
        </div>
        """
        for name, tag, hours in dealer_items
    )
    st.markdown(
        f"""
        <div class="dealer-list">{dealer_html}</div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="card-panel form-card">
            <div class="eyebrow-soft">Test Drive Booking</div>
            <h3 class="model-name">Request a Demo</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("test_drive_form"):
        name = st.text_input("Full Name", placeholder="Aarav Mehta")
        email = st.text_input("Email Address", placeholder="aarav@example.com")
        phone = st.text_input("Phone Number", placeholder="+91 98765 43210")
        preferred_city = st.text_input("City", placeholder="Mumbai")
        preferred_model = st.selectbox("Preferred Model", [car["name"] for car in featured_cars])
        preferred_date = st.date_input("Preferred Test Drive Date")
        notes = st.text_area("Notes", placeholder="Any specific variant or finance assistance")
        submitted = st.form_submit_button("Book Test Drive", use_container_width=True)

        if submitted:
            st.success(f"Thank you {name}. Your {preferred_model} test drive request for {preferred_city} has been received.")

st.markdown('</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="footer-panel">
        <div class="footer-brand">
            <div class="footer-brand-copy">
                <strong>MARUTI SUZUKI</strong>
                <span>Premium Mobility</span>
            </div>
            <div class="footer-copy">
                <p>Contact: customer.care@marutisuzuki.com | +91 1800 200 4000</p>
                <p>Head Office: Plot No. 1, Nelson Mandela Road, New Delhi, India.</p>
            </div>
        </div>
        <div class="footer-center">
            <div class="social-row">
                <span>f</span>
                <span>X</span>
                <span>in</span>
                <span>▶</span>
            </div>
        </div>
        <div class="footer-right">
            <div class="footer-copy">
                <p>© 2026 Maruti Suzuki India Limited. All rights reserved.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
