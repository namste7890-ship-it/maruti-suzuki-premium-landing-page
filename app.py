import streamlit as st

st.set_page_config(
    page_title="Maruti Suzuki | Premium Mobility",
    page_icon="🚗",
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        --maruti-red: #E31837;
        --maruti-red-soft: rgba(227,24,55,0.18);
        --maruti-black: #111111;
        --maruti-black-soft: #171717;
        --maruti-white: #FFFFFF;
        --maruti-gray: #B8B8B8;
        --maruti-border: rgba(255,255,255,0.08);
        --panel-bg: rgba(16,16,16,0.88);
        --shadow-soft: 0 24px 60px rgba(0,0,0,0.35);
        --shadow-red: 0 18px 40px rgba(227,24,55,0.22);
    }

    * { box-sizing: border-box; }
    body, html { margin: 0; padding: 0; }
    [data-testid="stAppViewContainer"] > .main {
        background:
            radial-gradient(circle at top, rgba(227,24,55,0.17), transparent 26%),
            linear-gradient(180deg, #040404, #010101 38%, #000000);
        color: var(--maruti-white);
    }

    .top-nav {
        position: sticky;
        top: 12px;
        z-index: 999;
        margin: 14px auto 0 auto;
        max-width: 1320px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        padding: 14px 18px;
        border-radius: 999px;
        border: 1px solid rgba(255,255,255,0.12);
        background: rgba(11,11,11,0.80);
        backdrop-filter: blur(12px);
        box-shadow: 0 16px 40px rgba(0,0,0,0.28);
    }

    .brand-wrap {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .logo-badge {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: grid;
        place-items: center;
        font-weight: 800;
        letter-spacing: 0.08em;
        color: #fff;
        background: linear-gradient(180deg, #f04350, var(--maruti-red));
    }

    .brand-copy strong {
        display: block;
        color: #fff;
        font-size: 0.95rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }

    .brand-copy span {
        display: block;
        margin-top: 3px;
        color: rgba(255,255,255,0.64);
        font-size: 0.57rem;
        letter-spacing: 0.18em;
        text-transform: uppercase;
    }

    .nav-links {
        display: flex;
        gap: 8px;
        align-items: center;
        flex-wrap: wrap;
    }

    .nav-links a {
        text-decoration: none;
        color: rgba(255,255,255,0.78);
        padding: 10px 12px;
        border-radius: 999px;
        font-size: 0.72rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        transition: 0.22s ease;
    }

    .nav-links a:hover {
        color: #fff;
        background: rgba(255,255,255,0.08);
    }

    .site-shell {
        max-width: 1320px;
        margin: 0 auto;
        padding: 18px 8px 36px 8px;
    }

    .hero-section {
        margin-top: 18px;
        border-radius: 30px;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.08);
        background:
            linear-gradient(90deg, rgba(0,0,0,0.88) 24%, rgba(0,0,0,0.52) 60%, rgba(0,0,0,0.32) 100%),
            url('https://images.unsplash.com/photo-1549399542-7e3f8b79c341?auto=format&fit=crop&w=1600&q=80') center/cover;
        box-shadow: var(--shadow-soft);
    }

    .hero-grid {
        display: grid;
        grid-template-columns: 1.2fr 0.76fr;
        min-height: 75vh;
        align-items: center;
        gap: 24px;
        padding: 34px;
    }

    .hero-copy h1 {
        margin: 0;
        color: var(--maruti-white);
        font-size: clamp(3.1rem, 6.5vw, 5.4rem);
        line-height: 0.9;
        letter-spacing: -0.04em;
    }

    .hero-copy .eyebrow {
        display: inline-flex;
        align-items: center;
        padding: 8px 12px;
        border-radius: 999px;
        background: rgba(227,24,55,0.16);
        border: 1px solid rgba(255,255,255,0.16);
        color: #ffdade;
        font-size: 0.62rem;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        margin-bottom: 16px;
    }

    .hero-copy p {
        margin: 16px 0 0 0;
        max-width: 680px;
        color: rgba(255,255,255,0.74);
        font-size: 1.03rem;
        line-height: 1.65;
    }

    .hero-actions {
        display: flex;
        gap: 10px;
        flex-wrap: wrap;
        margin-top: 20px;
    }

    .btn-primary, .btn-secondary {
        border-radius: 999px;
        padding: 13px 16px;
        text-decoration: none;
        font-weight: 800;
        font-size: 0.84rem;
        border: 1px solid transparent;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .btn-primary {
        background: linear-gradient(180deg, #f14551, var(--maruti-red));
        color: #fff;
        box-shadow: var(--shadow-red);
    }

    .btn-secondary {
        background: rgba(255,255,255,0.08);
        border-color: rgba(255,255,255,0.18);
        color: #fff;
        backdrop-filter: blur(4px);
    }

    .btn-primary:hover, .btn-secondary:hover {
        transform: translateY(-1px);
    }

    .hero-panel {
        display: flex;
        flex-direction: column;
        gap: 12px;
    }

    .hero-summary {
        border-radius: 26px;
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(10,10,10,0.72);
        backdrop-filter: blur(10px);
        padding: 18px;
        box-shadow: var(--shadow-soft);
    }

    .hero-summary .summary-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
    }

    .hero-summary .summary-head h2 {
        margin: 0;
        font-size: 1.05rem;
        color: #fff;
    }

    .hero-summary .summary-head span {
        padding: 5px 8px;
        border-radius: 999px;
        background: rgba(227,24,55,0.16);
        color: #ffc3ca;
        font-size: 0.54rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }

    .hero-stat-grid {
        display: grid;
        grid-template-columns: repeat(2,1fr);
        gap: 10px;
    }

    .stat-item {
        border-radius: 18px;
        padding: 14px;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.08);
    }

    .stat-item .value {
        display: block;
        color: #fff;
        font-weight: 800;
        font-size: 1.35rem;
    }

    .stat-item .label {
        display: block;
        margin-top: 6px;
        color: rgba(255,255,255,0.62);
        font-size: 0.7rem;
        letter-spacing: 0.18em;
        text-transform: uppercase;
    }

    .section-block {
        margin-top: 22px;
    }

    .section-heading {
        display: flex;
        justify-content: space-between;
        align-items: end;
        gap: 16px;
        margin-bottom: 14px;
    }

    .section-heading h2 {
        margin: 0;
        color: #fff;
        font-size: 2rem;
    }

    .section-heading p {
        margin: 6px 0 0 0;
        color: rgba(255,255,255,0.62);
        max-width: 760px;
        line-height: 1.55;
    }

    .model-grid, .why-grid, .review-grid {
        display: grid;
        gap: 14px;
    }

    .model-grid {
        grid-template-columns: repeat(4, 1fr);
    }

    .why-grid {
        grid-template-columns: repeat(4, 1fr);
    }

    .review-grid {
        grid-template-columns: repeat(3, 1fr);
    }

    .card-panel {
        border-radius: 24px;
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(14,14,14,0.84);
        box-shadow: var(--shadow-soft);
        padding: 16px;
        display: flex;
        flex-direction: column;
        height: 100%;
    }

    .card-panel img {
        width: 100%;
        height: 180px;
        object-fit: cover;
        border-radius: 18px;
        margin-bottom: 12px;
    }

    .card-panel .eyebrow-soft {
        display: inline-flex;
        align-items: center;
        width: fit-content;
        padding: 5px 8px;
        border-radius: 999px;
        background: rgba(227,24,55,0.14);
        color: #ffc4ca;
        font-size: 0.52rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }

    .model-name {
        margin: 10px 0 0 0;
        color: #fff;
        font-size: 1.18rem;
    }

    .model-meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        margin-top: 10px;
        color: rgba(255,255,255,0.72);
        font-size: 0.78rem;
    }

    .model-details {
        margin-top: 12px;
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }

    .pill {
        border-radius: 999px;
        padding: 5px 9px;
        background: rgba(255,255,255,0.06);
        color: rgba(255,255,255,0.78);
        font-size: 0.61rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .model-list {
        margin-top: 10px;
        margin-bottom: 0;
        padding-left: 18px;
        color: rgba(255,255,255,0.76);
        line-height: 1.6;
        flex: 1;
    }

    .model-list li + li {
        margin-top: 4px;
    }

    .learn-more {
        margin-top: 14px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        border-radius: 12px;
        width: 100%;
        padding: 10px 12px;
        text-decoration: none;
        color: #111;
        background: #fff;
        font-weight: 800;
        font-size: 0.77rem;
    }

    .why-card {
        min-height: 200px;
        gap: 12px;
    }

    .why-icon {
        width: 36px;
        height: 36px;
        border-radius: 10px;
        display: grid;
        place-items: center;
        background: linear-gradient(180deg, rgba(227,24,55,0.95), rgba(227,24,55,0.58));
        color: #fff;
        font-size: 0.95rem;
    }

    .why-card h3 {
        margin: 0;
        color: #fff;
        font-size: 1.05rem;
    }

    .why-card p {
        margin: 0;
        color: rgba(255,255,255,0.68);
        line-height: 1.55;
    }

    .review-card {
        min-height: 220px;
    }

    .review-head {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 12px;
    }

    .avatar {
        width: 34px;
        height: 34px;
        border-radius: 999px;
        display: grid;
        place-items: center;
        background: linear-gradient(180deg, #fff, #d4d4d4);
        color: #111;
        font-weight: 800;
        font-size: 0.72rem;
    }

    .review-name {
        display: flex;
        flex-direction: column;
    }

    .review-name strong {
        color: #fff;
        font-size: 0.85rem;
    }

    .review-name span {
        color: rgba(255,255,255,0.56);
        font-size: 0.68rem;
    }

    .stars {
        color: #ffc857;
        letter-spacing: 0.1em;
        margin-top: 6px;
    }

    .review-card p {
        margin: 0;
        color: rgba(255,255,255,0.72);
        line-height: 1.6;
        flex: 1;
    }

    .split-layout {
        display: grid;
        grid-template-columns: 1.05fr 0.95fr;
        gap: 14px;
    }

    .calculator-card, .locator-card, .drive-card {
        padding: 18px;
    }

    .summary-box {
        padding: 16px;
        border-radius: 20px;
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        margin-top: 12px;
    }

    .summary-box .metric-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 10px;
        gap: 12px;
        color: rgba(255,255,255,0.74);
    }

    .summary-box .metric-value {
        color: #fff;
        font-size: 1.18rem;
        font-weight: 800;
    }

    .dealer-list {
        display: flex;
        flex-direction: column;
        gap: 10px;
        margin-top: 12px;
    }

    .dealer-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        padding: 12px 13px;
        border-radius: 16px;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.08);
    }

    .dealer-item strong {
        display: block;
        color: #fff;
        font-size: 0.95rem;
    }

    .dealer-item span {
        display: block;
        margin-top: 4px;
        color: rgba(255,255,255,0.62);
        font-size: 0.72rem;
    }

    .dealer-item .tag {
        display: inline-flex;
        padding: 6px 8px;
        border-radius: 999px;
        background: rgba(227,24,55,0.16);
        color: #ffc4ca;
        font-size: 0.54rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
    }

    .stSelectbox > div > div > div,
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stDateInput > div > div > input,
    .stTextArea > div > textarea {
        background: rgba(255,255,255,0.04) !important;
        color: #fff !important;
        border: 1px solid rgba(255,255,255,0.12) !important;
        border-radius: 12px !important;
    }

    .stMarkdown label, .stMarkdown p, .stMarkdown h3,
    .stSelectbox label,
    .stTextInput label,
    .stNumberInput label,
    .stDateInput label,
    .stTextArea label {
        color: rgba(255,255,255,0.88) !important;
    }

    .footer-section {
        margin-top: 24px;
        border-radius: 28px;
        padding: 18px 18px 16px 18px;
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(10,10,10,0.9);
        display: flex;
        justify-content: space-between;
        gap: 16px;
        align-items: center;
    }

    .footer-copy p {
        margin: 0;
        color: rgba(255,255,255,0.68);
        line-height: 1.5;
    }

    .social-badges {
        display: flex;
        gap: 10px;
        flex-wrap: wrap;
    }

    .social-badges span {
        display: inline-grid;
        place-items: center;
        width: 30px;
        height: 30px;
        border-radius: 999px;
        background: rgba(255,255,255,0.07);
        color: #fff;
        font-size: 0.64rem;
        font-weight: 800;
        border: 1px solid rgba(255,255,255,0.1);
    }

    @media (max-width: 1000px) {
        .hero-grid, .split-layout { grid-template-columns: 1fr; }
        .model-grid { grid-template-columns: repeat(2, 1fr); }
        .why-grid { grid-template-columns: repeat(2, 1fr); }
        .review-grid { grid-template-columns: 1fr; }
    }

    @media (max-width: 640px) {
        .top-nav { border-radius: 24px; align-items: flex-start; }
        .nav-links { width: 100%; }
        .model-grid, .why-grid { grid-template-columns: 1fr; }
        .footer-section { flex-direction: column; align-items: flex-start; }
        .site-shell { padding: 16px 6px 30px 6px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="top-nav">
        <div class="brand-wrap">
            <div class="logo-badge">MS</div>
            <div class="brand-copy">
                <strong>Maruti Suzuki</strong>
                <span>Premium Mobility</span>
            </div>
        </div>
        <div class="nav-links">
            <a href="#home">Home</a>
            <a href="#models">Latest Models</a>
            <a href="#why-maruti">Why Maruti</a>
            <a href="#reviews">Customer Reviews</a>
            <a href="#finance">Finance</a>
            <a href="#locator">Dealer Locator</a>
            <a href="#test-drive">Test Drive</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div id="home"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="site-shell">
        <section class="hero-section">
            <div class="hero-grid">
                <div class="hero-copy">
                    <div class="eyebrow">India's Most Trusted Automotive Brand</div>
                    <h1>Drive The Future With Maruti Suzuki</h1>
                    <p>Delivering smart mobility, advanced safety, and premium comfort through a line-up engineered for India's roads. Experience refined design, superior efficiency, and nationwide service confidence.</p>
                    <div class="hero-actions">
                        <a class="btn-primary" href="#models">Explore Models</a>
                        <a class="btn-secondary" href="#test-drive">Book Test Drive</a>
                    </div>
                </div>
                <div class="hero-panel">
                    <div class="hero-summary">
                        <div class="summary-head">
                            <h2>Corporate Performance</h2>
                            <span>2026</span>
                        </div>
                        <div class="hero-stat-grid">
                            <div class="stat-item"><span class="value">40+</span><span class="label">Years of Trust</span></div>
                            <div class="stat-item"><span class="value">25M+</span><span class="label">Customers</span></div>
                            <div class="stat-item"><span class="value">4,000+</span><span class="label">Service Centers</span></div>
                            <div class="stat-item"><span class="value">45</span><span class="label">Models Across India</span></div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </div>
    """,
    unsafe_allow_html=True,
)

latest_models = [
    {
        "name": "Swift",
        "starting_price": "₹6.49 Lakh*",
        "fuel": "Petrol | CNG",
        "image": "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=900&q=80",
        "features": ["1.2L Dual Jet Engine", "SmartPlay Studio", "6 Airbags"],
        "variant": "Hatchback",
    },
    {
        "name": "Baleno",
        "starting_price": "₹6.66 Lakh*",
        "fuel": "Petrol | Hybrid",
        "image": "https://images.unsplash.com/photo-1502877338535-766e1452684a?auto=format&fit=crop&w=900&q=80",
        "features": ["CVT Automatic", "Premium Cabin", "Advanced Safety"],
        "variant": "Sedan",
    },
    {
        "name": "Fronx",
        "starting_price": "₹7.51 Lakh*",
        "fuel": "Petrol",
        "image": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?auto=format&fit=crop&w=900&q=80",
        "features": ["SUV Styling", "LED Lighting", "Connected Tech"],
        "variant": "Compact SUV",
    },
    {
        "name": "Brezza",
        "starting_price": "₹8.34 Lakh*",
        "fuel": "Petrol | Diesel",
        "image": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?auto=format&fit=crop&w=900&q=80",
        "features": ["360° View Camera", "Comfort Seats", "Stability Control"],
        "variant": "SUV",
    },
    {
        "name": "Grand Vitara",
        "starting_price": "₹10.70 Lakh*",
        "fuel": "Petrol | Hybrid",
        "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=900&q=80",
        "features": ["All-Grip AWD", "Panoramic Sunroof", "Adaptive Cruise"],
        "variant": "Premium SUV",
    },
    {
        "name": "Jimny",
        "starting_price": "₹12.74 Lakh*",
        "fuel": "Petrol",
        "image": "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=900&q=80",
        "features": ["4WD Adventure", "Waterproof Cabin", "Rugged Design"],
        "variant": "Off-Roader",
    },
    {
        "name": "Dzire",
        "starting_price": "₹6.79 Lakh*",
        "fuel": "Petrol | CNG",
        "image": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?auto=format&fit=crop&w=900&q=80",
        "features": ["Compact Sedan", "Fuel Saver", "City Comfort"],
        "variant": "Sedan",
    },
    {
        "name": "Ertiga",
        "starting_price": "₹8.84 Lakh*",
        "fuel": "Petrol | CNG",
        "image": "https://images.unsplash.com/photo-1494905998402-395d579af36f?auto=format&fit=crop&w=900&q=80",
        "features": ["7-Seater MPV", "Flexible Cabin", "Family Comfort"],
        "variant": "Multi-Purpose Vehicle",
    },
]

st.markdown('<div id="models"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Latest Models</h2>
                <p>Modern mobility solutions across hatchback, sedan, SUV, and MPV segments with premium design, low running costs, and a connected ownership experience.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

model_cols = st.columns(4)
for index, model in enumerate(latest_models):
    with model_cols[index % 4]:
        st.markdown(
            f"""
            <div class="card-panel">
                <img src="{model['image']}" alt="{model['name']}" />
                <div class="eyebrow-soft">{model['variant']}</div>
                <h3 class="model-name">{model['name']}</h3>
                <div class="model-meta">
                    <span>{model['starting_price']}</span>
                    <span>{model['fuel']}</span>
                </div>
                <ul class="model-list">
                    <li>{model['features'][0]}</li>
                    <li>{model['features'][1]}</li>
                    <li>{model['features'][2]}</li>
                </ul>
                <a class="learn-more" href="#test-drive">Learn More</a>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div id="why-maruti"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Why Maruti Suzuki</h2>
                <p>Trusted engineering, a nationwide service ecosystem, and vehicles built for performance, efficiency, and changes in the road ahead.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

why_items = [
    ("🛡️", "Safety First", "Advanced airbags, electronic stability, and braking systems across every segment."),
    ("⚙️", "Reliability", "Durable drivetrains and long-term ownership confidence for Indian roads."),
    ("🔧", "Service Network", "4,000+ service centers and trained specialists for every service milestone."),
    ("⛽", "Fuel Efficiency", "Smart engines engineered to reduce running costs and maximize mileage."),
]

why_cols = st.columns(4)
for index, (icon, title, description) in enumerate(why_items):
    with why_cols[index % 4]:
        st.markdown(
            f"""
            <div class="card-panel why-card">
                <div class="why-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div id="reviews"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Customer Reviews</h2>
                <p>Real ownership stories from drivers who value comfort, service quality, and the confidence of a Maruti Suzuki experience.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

reviews = [
    {
        "name": "Kavya Rao",
        "location": "Bengaluru",
        "quote": "The Grand Vitara delivers a commanding road presence. The premium interiors, efficient performance, and service support feel truly premium.",
    },
    {
        "name": "Aarav Mehta",
        "location": "Mumbai",
        "quote": "Baleno continues to be the perfect city sedan for me—comfortable, refined, and simple to maintain. The ownership experience is excellent.",
        
    },
    {
        "name": "Priya Nair",
        "location": "Chennai",
        "quote": "The Ertiga has been a game changer for our family. Spacious, dependable, and backed by a superb service network.",
    },
]

review_cols = st.columns(3)
for index, review in enumerate(reviews):
    with review_cols[index % 3]:
        st.markdown(
            f"""
            <div class="card-panel review-card">
                <div class="review-head">
                    <div class="avatar">{review['name'].split()[0][0]}{review['name'].split()[1][0]}</div>
                    <div class="review-name">
                        <strong>{review['name']}</strong>
                        <span>{review['location']}</span>
                    </div>
                </div>
                <div class="stars">★★★★★</div>
                <p>{review['quote']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div id="finance"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Finance Calculator</h2>
                <p>Estimate your monthly EMI and total ownership cost with a simple financing planning tool built for confident purchasing decisions.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

finance_col, finance_summary = st.columns([1.05, 0.95])

with finance_col:
    with st.container():
        st.markdown(
            """
            <div class="card-panel calculator-card">
                <div class="eyebrow-soft">Loan Planning</div>
                <h3 class="model-name">Estimate Your EMI</h3>
                <p style="color: rgba(255,255,255,0.7); margin: 8px 0 0 0; line-height: 1.55;">Select your budget, tenure, and rate to understand monthly repayments on your preferred Maruti model.</p>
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

with finance_summary:
    result = st.session_state.get("finance_result")
    st.markdown(
        """
        <div class="card-panel calculator-card">
            <div class="eyebrow-soft">Finance Summary</div>
            <h3 class="model-name">Repayment Snapshot</h3>
            <p style="color: rgba(255,255,255,0.7); margin: 8px 0 0 0; line-height: 1.55;">Your financing outlook updates instantly as you adjust purchase price and tenure.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if result:
        st.markdown(
            f"""
            <div class="summary-box">
                <div class="metric-row"><span>Estimated Monthly EMI</span><span class="metric-value">₹{result['emi']:,.0f}</span></div>
                <div class="metric-row"><span>Total Payable</span><span class="metric-value">₹{result['total_payable']:,.0f}</span></div>
                <div class="metric-row"><span>Total Interest</span><span class="metric-value">₹{result['total_interest']:,.0f}</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="summary-box">
                <div class="metric-row"><span>Estimated Monthly EMI</span><span class="metric-value">₹0</span></div>
                <div class="metric-row"><span>Total Payable</span><span class="metric-value">₹0</span></div>
                <div class="metric-row"><span>Total Interest</span><span class="metric-value">₹0</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div id="locator"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Dealer Locator</h2>
                <p>Find your nearest Maruti Suzuki dealership and connect with authorized sales, service, and finance specialists in your city.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

locator_data = {
    "Mumbai": [
        ("Maruti Suzuki Arena - Andheri", "Service + Sales • 24/7 Assistance", "Open 9:00 AM - 7:00 PM"),
        ("Maruti Suzuki True Value - Thane", "Pre-owned + Finance Support", "Open 10:00 AM - 6:00 PM"),
    ],
    "Delhi": [
        ("Maruti Suzuki Arena - Gurgaon", "Highline SUV & Sedan Experience", "Open 9:00 AM - 8:00 PM"),
        ("Maruti Suzuki - Najafgarh", "Test Drive & Service", "Open 9:00 AM - 6:30 PM"),
    ],
    "Bengaluru": [
        ("Maruti Suzuki Arena - Whitefield", "Smart Mobility & Service", "Open 9:00 AM - 7:00 PM"),
        ("Maruti Suzuki - Electronic City", "Fleet & Corporate Mobility", "Open 10:00 AM - 6:00 PM"),
    ],
    "Chennai": [
        ("Maruti Suzuki Arena - Anna Nagar", "Family Mobility & Premium Sales", "Open 9:00 AM - 7:30 PM"),
        ("Maruti Suzuki - Velachery", "After-Sales & Finance", "Open 9:00 AM - 6:00 PM"),
    ],
}

locator_city = st.selectbox("Choose City", list(locator_data.keys()), index=0)
selected_dealers = locator_data[locator_city]

locator_cols = st.columns(2)
with locator_cols[0]:
    st.markdown(
        f"""
        <div class="card-panel locator-card">
            <div class="eyebrow-soft">Network</div>
            <h3 class="model-name">{locator_city} Dealerships</h3>
            <p style="color: rgba(255,255,255,0.72); margin: 10px 0 0 0; line-height: 1.6;">Select a location to view partner dealerships with direct sales, service, and finance support.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with locator_cols[1]:
    dealer_items = "".join(
        f"""
        <div class="dealer-item">
            <div>
                <strong>{dealer_name}</strong>
                <span>{dealer_tag}</span>
            </div>
            <div class="tag">{dealer_time}</div>
        </div>
        """
        for dealer_name, dealer_tag, dealer_time in selected_dealers
    )
    st.markdown(
        f"""
        <div class="card-panel locator-card">
            <div class="eyebrow-soft">Live Coverage</div>
            <h3 class="model-name">Authorized Center Details</h3>
            <div class="dealer-list">{dealer_items}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div id="test-drive"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="site-shell section-block">
        <div class="section-heading">
            <div>
                <h2>Test Drive Form</h2>
                <p>Book a personalized experience with a Maruti Suzuki specialist. Choose your preferred model and preferred city for a premium showroom consultation.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

form_cols = st.columns([1.0, 0.95])
with form_cols[0]:
    with st.form("maruti_test_drive_form"):
        name = st.text_input("Full Name", placeholder="Aarav Mehta")
        email = st.text_input("Email Address", placeholder="aarav@example.com")
        phone = st.text_input("Phone Number", placeholder="+91 98765 43210")
        city = st.text_input("City", placeholder="Mumbai")
        preferred_model = st.selectbox("Preferred Model", [model["name"] for model in latest_models])
        booking_time = st.date_input("Preferred Test Drive Date")
        notes = st.text_area("Additional Requirements", placeholder="Preferred variant, finance assistance, or demo details")
        submitted = st.form_submit_button("Request Test Drive", use_container_width=True)

        if submitted:
            st.success(f"Thank you {name}. Your {preferred_model} test drive request has been received. Our team will contact you shortly.")

with form_cols[1]:
    st.markdown(
        """
        <div class="card-panel drive-card">
            <div class="eyebrow-soft">Why Choose a Test Drive</div>
            <h3 class="model-name">Corporate Ownership Experience</h3>
            <p style="color: rgba(255,255,255,0.72); line-height: 1.6; margin: 10px 0 0 0;">Evaluate comfort, safety, performance, and premium features with expert support. Every test drive is structured to match your daily commute and driving style.</p>
            <div class="summary-box" style="margin-top: 14px;">
                <div class="metric-row"><span>Service Consultation</span><span class="metric-value">Included</span></div>
                <div class="metric-row"><span>Finance Advisory</span><span class="metric-value">Available</span></div>
                <div class="metric-row"><span>Premium Showroom Access</span><span class="metric-value">Priority</span></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="footer-section">
        <div class="footer-copy">
            <div class="brand-wrap" style="margin-bottom: 10px;">
                <div class="logo-badge">MS</div>
                <div class="brand-copy">
                    <strong>Maruti Suzuki</strong>
                    <span>Premium Mobility</span>
                </div>
            </div>
            <p>Contact: customer.care@marutisuzuki.com | +91 1800 200 4000</p>
            <p>Head Office: Plot No. 1, Nelson Mandela Road, New Delhi, India.</p>
        </div>
        <div class="footer-copy">
            <div class="social-badges">
                <span>f</span>
                <span>X</span>
                <span>in</span>
                <span>▶</span>
            </div>
            <p style="margin-top: 10px;">© 2026 Maruti Suzuki India Limited. All rights reserved.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
