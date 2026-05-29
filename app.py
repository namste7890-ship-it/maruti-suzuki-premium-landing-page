import streamlit as st

st.set_page_config(
    page_title="Maruti Suzuki | Drive The Future",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root {
        --bg-primary: #050505;
        --bg-secondary: #0b0b0b;
        --bg-card: rgba(16, 16, 16, 0.88);
        --bg-soft: rgba(24, 24, 24, 0.72);
        --border-subtle: rgba(255,255,255,0.08);
        --accent: #d91d22;
        --accent-strong: #b31419;
        --text-main: #ffffff;
        --text-soft: #d0d0d0;
        --shadow-strong: 0 30px 80px rgba(0,0,0,0.45);
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
        margin: 0;
        background:
            radial-gradient(circle at top, rgba(217,29,34,0.12), transparent 25%),
            linear-gradient(180deg, #020202, #010101 38%, #000000);
        color: var(--text-main);
    }

    [data-testid="stAppViewContainer"] > .main {
        background: transparent;
    }

    .premium-shell {
        padding-bottom: 40px;
    }

    .top-nav {
        position: sticky;
        top: 0;
        z-index: 999;
        margin: 18px auto 0 auto;
        max-width: 1320px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 14px 18px;
        border: 1px solid var(--border-subtle);
        border-radius: 999px;
        background: rgba(6,6,6,0.78);
        backdrop-filter: blur(14px);
        box-shadow: 0 10px 30px rgba(0,0,0,0.28);
    }

    .brand-block {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .brand-mark {
        width: 30px;
        height: 30px;
        display: grid;
        place-items: center;
        border-radius: 50%;
        background: linear-gradient(135deg, var(--accent), #ff5b60);
        color: #fff;
        font-weight: 800;
        font-size: 0.78rem;
    }

    .logo-text {
        display: flex;
        flex-direction: column;
        line-height: 1;
    }

    .logo-text strong {
        color: #fff;
        font-size: 1rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }

    .logo-text span {
        color: rgba(255,255,255,0.65);
        font-size: 0.58rem;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        margin-top: 5px;
    }

    .top-nav-links {
        display: flex;
        gap: 10px;
        align-items: center;
        flex-wrap: wrap;
    }

    .top-nav-links a {
        text-decoration: none;
        color: rgba(255,255,255,0.78);
        font-size: 0.78rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        padding: 10px 12px;
        border-radius: 999px;
        transition: all 0.25s ease;
    }

    .top-nav-links a:hover {
        color: #fff;
        background: rgba(255,255,255,0.08);
    }

    .hero-section {
        max-width: 1320px;
        margin: 22px auto 0 auto;
        min-height: 82vh;
        border-radius: 30px;
        overflow: hidden;
        position: relative;
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: var(--shadow-strong);
        background:
            linear-gradient(110deg, rgba(0,0,0,0.82) 20%, rgba(0,0,0,0.34) 52%, rgba(0,0,0,0.76) 100%),
            url('https://images.unsplash.com/photo-1541899481282-d53bffe3c35d?auto=format&fit=crop&w=1600&q=80') center/cover;
    }

    .hero-overlay {
        display: grid;
        grid-template-columns: 1.2fr 0.75fr;
        gap: 18px;
        align-items: end;
        min-height: 82vh;
        padding: 34px;
    }

    .hero-copy {
        display: flex;
        flex-direction: column;
        gap: 18px;
        max-width: 760px;
        align-self: center;
    }

    .hero-copy .eyebrow {
        display: inline-flex;
        align-items: center;
        width: fit-content;
        gap: 10px;
        padding: 8px 12px;
        border-radius: 999px;
        background: rgba(217,29,34,0.16);
        border: 1px solid rgba(255,255,255,0.15);
        color: #ffd6d7;
        font-size: 0.68rem;
        letter-spacing: 0.22em;
        text-transform: uppercase;
    }

    .hero-copy h1 {
        margin: 0;
        font-size: clamp(3.3rem, 7.6vw, 5.6rem);
        line-height: 0.94;
        letter-spacing: -0.04em;
        color: #fff;
        text-shadow: 0 10px 24px rgba(0,0,0,0.3);
    }

    .hero-copy p {
        margin: 0;
        max-width: 660px;
        color: rgba(255,255,255,0.78);
        font-size: 1.08rem;
        line-height: 1.55;
    }

    .cta-row {
        display: flex;
        gap: 12px;
        flex-wrap: wrap;
        margin-top: 6px;
    }

    .cta-primary, .cta-secondary {
        border-radius: 999px;
        padding: 13px 18px;
        text-decoration: none;
        font-weight: 800;
        border: 1px solid transparent;
        transition: all 0.22s ease;
    }

    .cta-primary {
        background: linear-gradient(180deg, #ff575f, #d91d22);
        color: #fff;
        box-shadow: 0 10px 24px rgba(217,29,34,0.28);
    }

    .cta-secondary {
        border-color: rgba(255,255,255,0.24);
        color: #fff;
        background: rgba(255,255,255,0.06);
        backdrop-filter: blur(5px);
    }

    .hero-stats {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 12px;
        align-self: end;
    }

    .stat-card {
        border-radius: 20px;
        padding: 16px 18px;
        backdrop-filter: blur(10px);
        background: rgba(6,6,6,0.72);
        border: 1px solid rgba(255,255,255,0.1);
        box-shadow: 0 12px 30px rgba(0,0,0,0.28);
    }

    .stat-card .label {
        display: block;
        color: rgba(255,255,255,0.64);
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.22em;
        margin-bottom: 8px;
    }

    .stat-card .value {
        display: block;
        color: #fff;
        font-size: 1.5rem;
        font-weight: 800;
    }

    .section {
        max-width: 1320px;
        margin: 20px auto 0 auto;
    }

    .section-header {
        display: flex;
        align-items: end;
        justify-content: space-between;
        margin-bottom: 14px;
        gap: 16px;
    }

    .section-header h2 {
        margin: 0;
        font-size: 2.1rem;
        color: #fff;
    }

    .section-header p {
        margin: 6px 0 0 0;
        color: rgba(255,255,255,0.65);
        max-width: 700px;
    }

    .card-grid, .feature-grid, .testimonial-grid {
        display: grid;
        gap: 16px;
    }

    .card-grid {
        grid-template-columns: repeat(3, 1fr);
    }

    .feature-grid {
        grid-template-columns: repeat(5, 1fr);
    }

    .testimonial-grid {
        grid-template-columns: repeat(3, 1fr);
    }

    .panel {
        background: rgba(14,14,14,0.82);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 24px;
        box-shadow: 0 18px 40px rgba(0,0,0,0.24);
        backdrop-filter: blur(10px);
    }

    .car-card {
        padding: 16px;
        display: flex;
        flex-direction: column;
        gap: 12px;
    }

    .car-card img {
        width: 100%;
        height: 190px;
        object-fit: cover;
        border-radius: 18px;
    }

    .car-meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
    }

    .car-title {
        margin: 0;
        color: #fff;
        font-size: 1.2rem;
    }

    .price-tag {
        display: inline-flex;
        align-items: center;
        padding: 6px 9px;
        border-radius: 999px;
        background: rgba(217,29,34,0.16);
        color: #ffb0b3;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
    }

    .meta-row {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }

    .pill {
        padding: 6px 9px;
        border-radius: 999px;
        background: rgba(255,255,255,0.06);
        color: rgba(255,255,255,0.8);
        font-size: 0.67rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .feature-list {
        display: flex;
        flex-direction: column;
        gap: 8px;
        color: rgba(255,255,255,0.78);
        font-size: 0.9rem;
    }

    .learn-more {
        margin-top: auto;
        border-radius: 999px;
        padding: 10px 12px;
        border: 1px solid rgba(255,255,255,0.16);
        background: #fff;
        color: #111;
        text-decoration: none;
        font-weight: 800;
        text-align: center;
    }

    .why-card, .stat-banner, .testimonial-card, .booking-panel {
        padding: 18px;
    }

    .why-card {
        display: flex;
        flex-direction: column;
        gap: 10px;
        min-height: 160px;
    }

    .why-icon {
        width: 36px;
        height: 36px;
        display: grid;
        place-items: center;
        border-radius: 10px;
        background: linear-gradient(180deg, rgba(217,29,34,0.78), rgba(217,29,34,0.4));
        color: #fff;
        font-size: 1rem;
    }

    .why-card h3, .testimonial-card h3, .booking-panel h3 {
        margin: 0;
        color: #fff;
    }

    .why-card p, .testimonial-card p, .booking-panel p, .footer-copy {
        margin: 0;
        color: rgba(255,255,255,0.72);
        line-height: 1.5;
    }

    .stats-strip {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
    }

    .stat-banner {
        display: flex;
        flex-direction: column;
        gap: 8px;
    }

    .stat-banner .number {
        color: #fff;
        font-size: 2rem;
        font-weight: 900;
    }

    .stat-banner .descriptor {
        color: rgba(255,255,255,0.66);
        font-size: 0.9rem;
    }

    .testimonial-card {
        display: flex;
        flex-direction: column;
        gap: 12px;
    }

    .quote-mark {
        color: rgba(217,29,34,0.9);
        font-size: 1.4rem;
        font-weight: 900;
    }

    .customer {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-top: auto;
    }

    .avatar {
        width: 36px;
        height: 36px;
        display: grid;
        place-items: center;
        border-radius: 999px;
        background: linear-gradient(180deg, rgba(255,255,255,0.88), rgba(255,255,255,0.45));
        color: #111;
        font-weight: 800;
    }

    .form-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 12px;
        margin-top: 14px;
    }

    .booking-panel .stTextInput > div > div > input,
    .booking-panel .stSelectbox > div > div > div,
    .booking-panel .stTextArea > div > textarea {
        background: rgba(255,255,255,0.04);
        color: #fff;
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 12px;
    }

    .booking-panel label, .booking-panel .stMarkdown {
        color: rgba(255,255,255,0.82);
    }

    .footer-panel {
        margin: 18px auto 0 auto;
        max-width: 1320px;
        border-radius: 26px;
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(7,7,7,0.94);
        padding: 18px 18px 14px 18px;
        display: flex;
        justify-content: space-between;
        gap: 16px;
        align-items: center;
    }

    .footer-meta {
        display: flex;
        flex-direction: column;
        gap: 8px;
    }

    .social-row {
        display: flex;
        gap: 10px;
        align-items: center;
    }

    .social-icon {
        width: 30px;
        height: 30px;
        border-radius: 999px;
        display: grid;
        place-items: center;
        color: #fff;
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.1);
        font-size: 0.72rem;
        font-weight: 800;
    }

    @media (max-width: 1000px) {
        .hero-overlay { grid-template-columns: 1fr; }
        .card-grid { grid-template-columns: repeat(2, 1fr); }
        .feature-grid { grid-template-columns: repeat(2, 1fr); }
        .testimonial-grid { grid-template-columns: 1fr; }
        .stats-strip { grid-template-columns: 1fr; }
    }

    @media (max-width: 640px) {
        .top-nav { border-radius: 24px; align-items: flex-start; }
        .top-nav-links { width: 100%; justify-content: flex-start; }
        .card-grid { grid-template-columns: 1fr; }
        .form-grid { grid-template-columns: 1fr; }
        .footer-panel { flex-direction: column; align-items: flex-start; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Navigation
st.markdown(
    """
    <div class="top-nav">
        <div class="brand-block">
            <div class="brand-mark">MS</div>
            <div class="logo-text">
                <strong>Maruti Suzuki</strong>
                <span>Premium Mobility</span>
            </div>
        </div>
        <div class="top-nav-links">
            <a href="#home">Home</a>
            <a href="#cars">Cars</a>
            <a href="#services">Services</a>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container():
    st.markdown('<div id="home"></div>', unsafe_allow_html=True)
    st.markdown(
        """
        <section class="hero-section">
            <div class="hero-overlay">
                <div class="hero-copy">
                    <div class="eyebrow">✨ Luxury Performance • Premium Innovation</div>
                    <h1>Drive The Future With Maruti Suzuki</h1>
                    <p>India's most trusted automobile brand with innovation, safety and performance. Experience a refined drive built for modern roads and ambitious journeys.</p>
                    <div class="cta-row">
                        <a class="cta-primary" href="#cars">Explore Cars</a>
                        <a class="cta-secondary" href="#contact">Book Test Drive</a>
                    </div>
                </div>
                <div class="hero-stats">
                    <div class="stat-card">
                        <span class="label">Experience</span>
                        <span class="value">40+ Years</span>
                    </div>
                    <div class="stat-card">
                        <span class="label">Innovation</span>
                        <span class="value">Smart Tech</span>
                    </div>
                    <div class="stat-card">
                        <span class="label">Road Presence</span>
                        <span class="value">25M+</span>
                    </div>
                    <div class="stat-card">
                        <span class="label">Service</span>
                        <span class="value">4000+ Centers</span>
                    </div>
                </div>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

# Featured Cars Section
st.markdown('<div id="cars"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="section">
        <div class="section-header">
            <div>
                <h2>Featured Cars</h2>
                <p>Discover premium hatchbacks, sedans, SUVs and compact crossovers engineered for comfort, safety and control.</p>
            </div>
        </div>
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
        "image": "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=900&q=80",
    },
    {
        "name": "Baleno",
        "price": "₹6.66 Lakh*",
        "fuel": "Petrol | Hybrid",
        "features": ["Smooth CVT Automatic", "Smart Cruise Control", "9-inch Infotainment"],
        "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=900&q=80",
    },
    {
        "name": "Brezza",
        "price": "₹8.34 Lakh*",
        "fuel": "Petrol | Diesel",
        "features": ["Bold SUV Design", "360° Camera", "Electronic Stability"],
        "image": "https://images.unsplash.com/photo-1502877338535-766e1452684a?auto=format&fit=crop&w=900&q=80",
    },
    {
        "name": "Fronx",
        "price": "₹7.51 Lakh*",
        "fuel": "Petrol",
        "features": ["Rugged City SUV", "LED Headlamps", "Premium Upholstery"],
        "image": "https://images.unsplash.com/photo-1489824904134-891ab64532f1?auto=format&fit=crop&w=900&q=80",
    },
    {
        "name": "Grand Vitara",
        "price": "₹10.70 Lakh*",
        "fuel": "Petrol | Strong Hybrid",
        "features": ["All-Grip AWD", "Panoramic Sunroof", "Adaptive Cruise"],
        "image": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?auto=format&fit=crop&w=900&q=80",
    },
    {
        "name": "Jimny",
        "price": "₹12.74 Lakh*",
        "fuel": "Petrol",
        "features": ["Off-Road Ready", "Manual 4WD", "Adventure Cabin"],
        "image": "https://images.unsplash.com/photo-1485291571150-772bcfc10da5?auto=format&fit=crop&w=900&q=80",
    },
]

cols = st.columns(3)
for i, car in enumerate(featured_cars):
    with cols[i % 3]:
        st.markdown(
            f"""
            <div class="panel car-card">
                <img src="{car['image']}" alt="{car['name']}" />
                <div class="car-meta">
                    <div>
                        <p class="price-tag">{car['price']}</p>
                        <h3 class="car-title">{car['name']}</h3>
                    </div>
                </div>
                <div class="meta-row">
                    <span class="pill">{car['fuel']}</span>
                </div>
                <div class="feature-list">
                    <div>• {car['features'][0]}</div>
                    <div>• {car['features'][1]}</div>
                    <div>• {car['features'][2]}</div>
                </div>
                <a class="learn-more" href="#contact">Learn More</a>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Why Choose Section
st.markdown('<div id="services"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="section">
        <div class="section-header">
            <div>
                <h2>Why Choose Maruti Suzuki</h2>
                <p>Trusted across generations for dependable engineering, low maintenance, and a nationwide support network.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

why_choose = [
    ("🛡️", "Safety", "Advanced safety packages with airbags, ABS, ESC and intelligent braking across the lineup."),
    ("⚙️", "Reliability", "Engineered for Indian roads with durable performance and long lifecycle ownership."),
    ("🔧", "Service Network", "Over 4,000 service centers and a trusted workshop ecosystem for every mile."),
    ("⛽", "Fuel Efficiency", "Best-in-class mileage and lower running costs for city and highway drives."),
    ("💡", "Technology", "Smart infotainment, connected mobility, and intuitive driver assistance features."),
]

feature_cols = st.columns(5)
for col, (icon, title, description) in zip(feature_cols, why_choose):
    with col:
        st.markdown(
            f"""
            <div class="panel why-card">
                <div class="why-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Statistics Section
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="section">
        <div class="section-header">
            <div>
                <h2>Maruti Suzuki in Numbers</h2>
                <p>A legacy of trust, intelligent mobility, and customer-first service across the country.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

stats = [
    ("40+", "Years Trust", "Built over decades of dependable performance"),
    ("25M+", "Customers", "A nationwide family of motorists and drivers"),
    ("4000+", "Service Centers", "Reliable service support across every region"),
]

stat_cols = st.columns(3)
for col, (number, label, descriptor) in zip(stat_cols, stats):
    with col:
        st.markdown(
            f"""
            <div class="panel stat-banner">
                <div class="number">{number}</div>
                <div class="descriptor">{label}</div>
                <p class="footer-copy">{descriptor}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Testimonials
st.markdown(
    """
    <div class="section">
        <div class="section-header">
            <div>
                <h2>Customer Testimonials</h2>
                <p>Drivers love the comfort, confidence, and premium service experience that comes with Maruti Suzuki.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

reviews = [
    ("“The Baleno feels luxurious, efficient, and incredibly easy to drive in the city. The service experience has always been premium.”", "Neha Sharma", "Urban Driver"),
    ("“The Grand Vitara gives us a premium SUV feel with excellent reliability. Every trip feels confident and comfortable.”", "Rohit Menon", "Family Owner"),
    ("“From booking to delivery, every interaction felt polished. Maruti Suzuki still delivers value and trust.”", "Anita Verma", "First-Time Buyer"),
]

review_cols = st.columns(3)
for col, (quote, name, role) in zip(review_cols, reviews):
    with col:
        st.markdown(
            f"""
            <div class="panel testimonial-card">
                <div class="quote-mark">“</div>
                <p>{quote}</p>
                <div class="customer">
                    <div class="avatar">{name[0]}</div>
                    <div>
                        <h3 style="font-size: 0.96rem;">{name}</h3>
                        <p style="font-size: 0.78rem; color: rgba(255,255,255,0.6);">{role}</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Booking Form
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="section">
        <div class="section-header">
            <div>
                <h2>Book a Test Drive</h2>
                <p>Experience Maruti Suzuki up close. Share your details and our team will help schedule your premium test drive.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container():
    st.markdown(
        """
        <div class="panel booking-panel">
            <h3>Test Drive Booking Form</h3>
            <p>Fill in your preferred details to request a personalized consultation.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with st.form("test_drive_form"):
    cols_form = st.columns(2)
    with cols_form[0]:
        name = st.text_input("Name", placeholder="Aarav Mehta")
        email = st.text_input("Email", placeholder="aarav@example.com")
    with cols_form[1]:
        phone = st.text_input("Phone", placeholder="+91 98765 43210")
        city = st.text_input("City", placeholder="Mumbai")

    preferred_car = st.selectbox(
        "Preferred Car",
        ["Swift", "Baleno", "Brezza", "Fronx", "Grand Vitara", "Jimny"],
    )

    submitted = st.form_submit_button("Book Test Drive", use_container_width=True)

    if submitted:
        st.success(
            f"Thank you {name}! Your test drive request for the {preferred_car} in {city} has been received. Our team will contact you shortly."
        )

# Footer
st.markdown(
    """
    <div class="footer-panel">
        <div class="footer-meta">
            <div class="brand-block" style="margin-bottom: 2px;">
                <div class="brand-mark">MS</div>
                <div class="logo-text">
                    <strong>Maruti Suzuki</strong>
                    <span>Premium Mobility</span>
                </div>
            </div>
            <p class="footer-copy">Premium contact: support@marutisuzuki.in | +91 1800 200 4000</p>
            <p class="footer-copy">Head Office: Plot 1, Nelson Mandela Road, New Delhi — India's trusted automotive partner.</p>
        </div>
        <div class="footer-meta">
            <div class="social-row">
                <div class="social-icon">f</div>
                <div class="social-icon">X</div>
                <div class="social-icon">in</div>
                <div class="social-icon">▶</div>
            </div>
            <p class="footer-copy">© 2026 Maruti Suzuki India Limited. All rights reserved.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
