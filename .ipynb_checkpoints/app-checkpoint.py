import streamlit as st
import joblib

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Career Compass",
    page_icon="🚀",
    layout="wide"
)

# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#f1f5f9,#dbeafe);
    color:#111827;
}

/* Sidebar */

section[data-testid="stSidebar"]{
    background: linear-gradient(to bottom,#0f172a,#1e293b);
}

section[data-testid="stSidebar"] *{
    color:white;
}

/* Main spacing */

.block-container{
    padding-top:2rem;
    padding-left:4rem;
    padding-right:4rem;
}

/* Main Cards */

.main-card{
    background:white;
    border-radius:24px;
    padding:35px;
    box-shadow:0 8px 30px rgba(0,0,0,0.08);
    margin-bottom:25px;
}

/* Form Section */

.form-section{
    background:white;
    padding:30px;
    border-radius:22px;
    box-shadow:0 6px 20px rgba(0,0,0,0.06);
    margin-top:20px;
}

/* Feature Cards */

.feature-card{
    background:white;
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 4px 20px rgba(0,0,0,0.06);
    transition:0.3s;
}

.feature-card:hover{
    transform:translateY(-5px);
}

/* Metric Cards */

.metric-card{
    background:white;
    padding:20px;
    border-radius:18px;
    text-align:center;
    box-shadow:0 4px 15px rgba(0,0,0,0.06);
}

/* Prediction Card */

.prediction-card{
    background:linear-gradient(135deg,#6366f1,#8b5cf6);
    padding:35px;
    border-radius:22px;
    text-align:center;
    color:white;
    box-shadow:0 8px 25px rgba(99,102,241,0.3);
}

/* Buttons */

.stButton>button{
    width:100%;
    height:3.2em;
    border:none;
    border-radius:14px;
    background:linear-gradient(90deg,#6366f1,#8b5cf6);
    color:white;
    font-size:18px;
    font-weight:600;
}

.stButton>button:hover{
    background:linear-gradient(90deg,#4f46e5,#7c3aed);
    color:white;
}

/* Selectboxes */

div[data-baseweb="select"]{
    background:white;
    border-radius:12px;
}

/* Multi Select */

.stMultiSelect div{
    border-radius:12px;
}

/* Headers */

h1,h2,h3,h4{
    color:#111827;
    font-family:'Segoe UI';
}

</style>
""", unsafe_allow_html=True)

# =========================================
# LOAD MODEL
# =========================================

model = joblib.load('career_prediction_model.pkl')
tfidf = joblib.load('tfidf_vectorizer.pkl')

# =========================================
# SIDEBAR
# =========================================

st.sidebar.title("🚀 Career Compass")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Career Prediction",
        "About"
    ]
)

# =========================================
# HOME PAGE
# =========================================

if page == "Home":

    st.markdown("""
    <div class="main-card">
        <h1>🚀 Career Compass</h1>
        <h3>
        Discover career opportunities that match your skills,
        interests, and personality.
        </h3>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h1>🎯</h1>
            <h3>Career Match</h3>
            <p>Get personalized career recommendations.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h1>📚</h1>
            <h3>Learning Guidance</h3>
            <p>Explore skills needed for future growth.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <h1>💼</h1>
            <h3>Professional Growth</h3>
            <p>Discover modern career opportunities.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown("""
        <div class="metric-card">
            <h2>8+</h2>
            <p>Career Domains</p>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
        <div class="metric-card">
            <h2>15+</h2>
            <p>Skill Categories</p>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
        <div class="metric-card">
            <h2>100%</h2>
            <p>Interactive Experience</p>
        </div>
        """, unsafe_allow_html=True)

# =========================================
# CAREER PREDICTION PAGE
# =========================================

elif page == "Career Prediction":

    st.markdown("""
    <div class="main-card">
        <h1>🧠 Career Prediction</h1>
        <p>
        Complete your profile details to receive
        a personalized career recommendation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="form-section">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        education = st.selectbox(
            "🎓 Education",
            [
                "Bachelor's",
                "Master's",
                "PhD"
            ]
        )

        experience_level = st.selectbox(
            "📈 Experience Level",
            [
                "Beginner",
                "Intermediate",
                "Advanced"
            ]
        )

        personality_type = st.selectbox(
            "🧩 Personality Type",
            [
                "Analytical",
                "Creative",
                "Leadership",
                "Technical"
            ]
        )

    with col2:

        work_mode = st.selectbox(
            "🏢 Preferred Work Mode",
            [
                "Remote",
                "Hybrid",
                "Onsite"
            ]
        )

        skills = st.multiselect(
            "💻 Select Skills",
            [
                "Python",
                "SQL",
                "Machine Learning",
                "Deep Learning",
                "Power BI",
                "Excel",
                "React",
                "JavaScript",
                "HTML",
                "CSS",
                "Communication",
                "Leadership",
                "Marketing",
                "UI/UX",
                "Figma"
            ]
        )

        interests = st.multiselect(
            "❤️ Select Interests",
            [
                "Technology",
                "AI",
                "Business",
                "Design",
                "Marketing",
                "Analytics",
                "Management",
                "Creativity"
            ]
        )

    st.markdown('</div>', unsafe_allow_html=True)

    st.write("")

    if st.button("✨ Predict My Career"):

        skills_text = " ".join(skills)
        interests_text = " ".join(interests)

        input_data = (
            education + ' ' +
            skills_text + ' ' +
            interests_text + ' ' +
            experience_level + ' ' +
            personality_type + ' ' +
            work_mode
        )

        transformed_input = tfidf.transform([input_data])

        prediction = model.predict(transformed_input)[0]

        probabilities = model.predict_proba(transformed_input)

        confidence = probabilities.max()

        st.write("")

        st.markdown(f"""
        <div class="prediction-card">
            <h1 style="color:white;">🎯 Recommended Career</h1>
            <h2 style="color:white;">{prediction}</h2>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.progress(float(confidence))

        st.success(
            f"Career Match Score: {round(confidence * 100, 1)}%"
        )

        career_guidance = {

            "Data Analyst":
                "Learn SQL, Excel, Power BI, and data visualization.",

            "Data Scientist":
                "Focus on statistics, machine learning, and real-world projects.",

            "Machine Learning Engineer":
                "Master AI models, deployment, and deep learning.",

            "Front-end Developer":
                "Learn React, JavaScript, HTML, and CSS frameworks.",

            "Digital Marketer":
                "Improve SEO, social media strategy, and branding.",

            "Graphic Designer":
                "Practice UI/UX design and creative tools like Figma.",

            "Business Analyst":
                "Build communication, analytics, and business strategy skills.",

            "Project Manager":
                "Learn Agile, leadership, and project planning."
        }

        st.write("")

        st.markdown("""
        <div class="main-card">
            <h2>📚 Suggested Learning Path</h2>
        </div>
        """, unsafe_allow_html=True)

        if prediction in career_guidance:
            st.info(career_guidance[prediction])

# =========================================
# ABOUT PAGE
# =========================================

elif page == "About":

    # =========================================
    # EXTRA ABOUT PAGE CSS
    # =========================================

    st.markdown("""
    <style>

    .about-title{
        color:white !important;
        font-size:58px !important;
        font-weight:700 !important;
        margin-bottom:10px !important;
    }

    .about-subtitle{
        color:white !important;
        font-size:22px !important;
        opacity:0.95;
    }

    .about-card{
        background:white;
        padding:40px;
        border-radius:25px;
        box-shadow:0 6px 20px rgba(0,0,0,0.08);
        margin-top:10px;
    }

    .about-text{
        font-size:20px !important;
        line-height:2 !important;
        color:#374151 !important;
        text-align:justify !important;
    }

    .highlight{
        color:#6366f1;
        font-weight:700;
    }

    .highlight2{
        color:#8b5cf6;
        font-weight:700;
    }

    .tech-card{
        background:white;
        padding:30px;
        border-radius:22px;
        text-align:center;
        box-shadow:0 4px 18px rgba(0,0,0,0.06);
        transition:0.3s;
    }

    .tech-card:hover{
        transform:translateY(-6px);
    }

    .footer-card{
        background:white;
        padding:35px;
        border-radius:25px;
        text-align:center;
        box-shadow:0 6px 20px rgba(0,0,0,0.08);
        margin-top:20px;
    }

    </style>
    """, unsafe_allow_html=True)

    # =========================================
    # HERO SECTION
    # =========================================

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#4f46e5,#7c3aed);
        padding:65px;
        border-radius:30px;
        text-align:center;
        margin-bottom:35px;
        box-shadow:0 10px 30px rgba(0,0,0,0.15);
    ">

        <h1 class="about-title">
            🚀 Career Compass
        </h1>

        <p class="about-subtitle">
            AI Powered Career Recommendation System
        </p>

    </div>
    """, unsafe_allow_html=True)

    # =========================================
    # METRICS
    # =========================================

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.markdown("""
        <div class="metric-card">
            <h1>8+</h1>
            <p>Career Roles</p>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown("""
        <div class="metric-card">
            <h1>15+</h1>
            <p>Skills Covered</p>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown("""
        <div class="metric-card">
            <h1>AI</h1>
            <p>Prediction System</p>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown("""
        <div class="metric-card">
            <h1>100%</h1>
            <p>Interactive UI</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # =========================================
    # TABS
    # =========================================

    tab1, tab2, tab3 = st.tabs([
        "🌍 Overview",
        "⚙️ Technology",
        "❓ FAQ"
    ])

    # =========================================
    # OVERVIEW TAB
    # =========================================

    with tab1:

        st.markdown("""
        <div class="about-card">

            <h2 style="
                color:#4f46e5;
                text-align:center;
                margin-bottom:25px;
                font-size:38px;
            ">
                🌍 About the Platform
            </h2>

            <p class="about-text">

                🚀 <b>Career Compass</b> is an advanced
                AI-powered career recommendation platform
                designed to help students and professionals
                discover the best career opportunities
                based on their

                <span class="highlight">
                skills, interests, education,
                personality,
                </span>

                and work preferences.

                <br><br>

                The platform uses

                <span class="highlight2">
                Machine Learning
                </span>

                and intelligent analysis to provide
                personalized career predictions and
                learning guidance for future growth
                and professional success.

            </p>

        </div>
        """, unsafe_allow_html=True)

        st.write("")

        c1, c2 = st.columns(2)

        with c1:

            st.markdown("""
            <div class="feature-card">

                <h1>🎯</h1>

                <h3>Career Prediction</h3>

                <p>
                Smart AI recommendations based
                on user profile and interests.
                </p>

            </div>
            """, unsafe_allow_html=True)

        with c2:

            st.markdown("""
            <div class="feature-card">

                <h1>📚</h1>

                <h3>Learning Guidance</h3>

                <p>
                Personalized learning suggestions
                and career growth recommendations.
                </p>

            </div>
            """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="main-card">

            <h2>📌 Career Prediction Workflow</h2>

        </div>
        """, unsafe_allow_html=True)

        workflow_steps = [

            "1️⃣ User enters profile information",

            "2️⃣ Skills and interests are analyzed",

            "3️⃣ TF-IDF converts text into vectors",

            "4️⃣ Machine Learning predicts career",

            "5️⃣ Personalized guidance is displayed"

        ]

        for step in workflow_steps:

            st.markdown(f"""
            <div style="
                background:white;
                padding:18px;
                border-radius:18px;
                margin-bottom:15px;
                box-shadow:0 4px 15px rgba(0,0,0,0.06);
                font-size:18px;
            ">
                {step}
            </div>
            """, unsafe_allow_html=True)

    # =========================================
    # TECHNOLOGY TAB
    # =========================================

    with tab2:

        st.markdown("""
        <div class="main-card">
            <h2>⚙️ Technologies Used</h2>
        </div>
        """, unsafe_allow_html=True)

        t1, t2, t3 = st.columns(3)

        with t1:

            st.markdown("""
            <div class="tech-card">

                <h1>🐍</h1>

                <h3>Python</h3>

                <p>
                Core programming language used
                for backend development.
                </p>

            </div>
            """, unsafe_allow_html=True)

        with t2:

            st.markdown("""
            <div class="tech-card">

                <h1>🤖</h1>

                <h3>Machine Learning</h3>

                <p>
                Intelligent recommendation
                and prediction system.
                </p>

            </div>
            """, unsafe_allow_html=True)

        with t3:

            st.markdown("""
            <div class="tech-card">

                <h1>🎨</h1>

                <h3>Streamlit</h3>

                <p>
                Interactive frontend framework
                for modern UI design.
                </p>

            </div>
            """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="main-card">

            <h2>🧠 ML Components</h2>

            <ul style="
                font-size:18px;
                line-height:2;
                color:#374151;
            ">

                <li>TF-IDF Vectorizer</li>

                <li>Text Feature Extraction</li>

                <li>Machine Learning Classification</li>

                <li>Career Probability Prediction</li>

                <li>Skill & Interest Analysis</li>

            </ul>

        </div>
        """, unsafe_allow_html=True)

    # =========================================
    # FAQ TAB
    # =========================================

    with tab3:

        st.markdown("""
        <div class="main-card">
            <h2>❓ Frequently Asked Questions</h2>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("How does Career Compass work?"):

            st.write("""
            The platform analyzes skills,
            education, interests, and personality
            using Machine Learning algorithms.
            """)

        with st.expander("Can beginners use this platform?"):

            st.write("""
            Yes. It is designed for students,
            freshers, and professionals.
            """)

        with st.expander("Does it provide career guidance?"):

            st.write("""
            Yes. The system provides learning
            suggestions and growth guidance.
            """)

    # =========================================
    # FOOTER
    # =========================================

    st.write("")

    st.markdown("""
    <div class="footer-card">

        <h2 style="
            color:#4f46e5;
            margin-bottom:15px;
        ">
            🌟 Empowering Future Careers
        </h2>

        <p style="
            font-size:18px;
            color:#374151;
            line-height:1.8;
        ">

            Helping users make smarter career
            decisions with AI-powered recommendations
            and intelligent learning guidance.

        </p>

        <h3 style="
            color:#7c3aed;
            margin-top:20px;
        ">
            🚀 Career Compass
        </h3>

    </div>
    """, unsafe_allow_html=True)