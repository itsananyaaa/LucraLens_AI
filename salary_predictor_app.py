import pandas as pd
import pickle
import streamlit as st

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="LucraLens AI", layout="centered")

# ------------------ CUSTOM STYLE ------------------
st.markdown("""
<style>

/* FORCE GEORGIA FONT EVERYWHERE */
html, body, [class*="css"], .stApp, p, div, span, label, input, textarea {
    font-family: Georgia, serif !important;
}

/* BACKGROUND */
body {
    background-color: #3b0a0a;
}

.stApp {
    background: linear-gradient(135deg, #3b0a0a, #1a0000);
    color: white;
}

/* HEADINGS */
h1, h2, h3 {
    color: #d4af37;
    text-align: center;
    font-family: Georgia, serif;
}

/* BUTTON STYLE */
.stButton>button {
    background-color: #d4af37;
    color: black;
    font-weight: bold;
    border-radius: 10px;
    height: 3em;
    width: 250px;
    font-family: Georgia, serif;
    margin: auto;
    display: block;
    transition: 0.2s;
}

.stButton>button:hover {
    background-color: #f5d76e;
    transform: scale(1.05);
}

/* INPUT STYLING */
.stSelectbox, .stTextInput, .stSlider {
    border-radius: 10px;
    font-family: Georgia, serif;
}
</style>
""", unsafe_allow_html=True)

# ------------------ LOAD MODEL ------------------
model = pickle.load(open("model.pkl", "rb"))
model_cols = pickle.load(open("model_columns.pkl", "rb"))

# ------------------ TITLE ------------------
st.title("💎 LucraLens AI")
st.subheader("AI-powered Salary Intelligence System")

st.divider()

# ------------------ INPUT SECTION ------------------
col1, col2 = st.columns(2)

with col1:
    experience_level = st.selectbox("Experience Level", ["EN", "MI", "SE", "EX"])
    employment_type = st.selectbox("Employment Type", ["FT", "PT", "CT", "FL"])
    company_size = st.selectbox("Company Size", ["S", "M", "L"])

with col2:
    job_titles = [
        'Data Scientist', 'Data Analyst', 'Machine Learning Engineer',
        'AI Researcher', 'Software Engineer', 'ML Ops Engineer',
        'Data Engineer', 'Research Scientist'
    ]
    job_title = st.selectbox("Job Title", job_titles)

    employee_residence = st.text_input("Employee Country Code (e.g., US, IN, UK)")
    company_location = st.text_input("Company Country Code (e.g., US, IN, UK)")

remote_ratio = st.slider(
    "Remote Work Ratio (%)",
    0, 100, 0,
    help="0 = Onsite, 100 = Fully Remote"
)

st.divider()

# ------------------ CENTERED BUTTON ------------------
colA, colB, colC = st.columns([1, 2, 1])

with colB:
    predict = st.button("Predict Salary!")

# ------------------ PREDICTION ------------------
if predict:

    input_data = pd.DataFrame({
        "experience_level": [experience_level],
        "employment_type": [employment_type],
        "job_title": [job_title],
        "company_size": [company_size],
        "employee_residence": [employee_residence],
        "company_location": [company_location],
        "remote_ratio": [remote_ratio]
    })

    input_encoded = pd.get_dummies(input_data)
    input_encoded = input_encoded.reindex(columns=model_cols, fill_value=0)

    prediction = model.predict(input_encoded)

    st.markdown("---")
    st.success(f"💰 Estimated Salary: ${int(prediction[0]):,}")

    st.markdown("### 🔎 Insight")
    st.info("This prediction is based on historical global tech salary patterns using ML models.")
    st.markdown("""
<style>

.dataset-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
    gap:18px;
    margin-top:20px;
}

.dataset-card{
    background:#E6C45A;
    color:black;
    border-radius:14px;
    padding:18px;
    box-shadow:0px 6px 18px rgba(0,0,0,0.25);
    transition:0.25s ease;
    font-family:Georgia, serif;
}

.dataset-card:hover{
    transform:translateY(-5px);
    box-shadow:0px 10px 22px rgba(0,0,0,0.35);
}

.dataset-card h4{
    text-align:center;
    font-weight:bold;
    margin-bottom:12px;
    font-size:20px;
    color:black;
}

.dataset-card p{
    font-size:15px;
    line-height:1.5;
    margin:0;
}

</style>

<h3 style="text-align:center;color:#d4af37;font-family:Georgia,serif;">
Dataset Features
</h3>

<div class="dataset-grid">

<div class="dataset-card">
<h4>work_year</h4>
<p>The year in which the employee received the salary.</p>
</div>

<div class="dataset-card">
<h4>experience_level</h4>
<p>
<b>EN</b> – Entry-level / Junior<br>
<b>MI</b> – Mid-level / Intermediate<br>
<b>SE</b> – Senior-level / Expert<br>
<b>EX</b> – Executive / Director
</p>
</div>

<div class="dataset-card">
<h4>employment_type</h4>
<p>
<b>FT</b> – Full-time<br>
<b>PT</b> – Part-time<br>
<b>CT</b> – Contract<br>
<b>FL</b> – Freelance
</p>
</div>

<div class="dataset-card">
<h4>job_title</h4>
<p>The employee's role during the work year.</p>
</div>

<div class="dataset-card">
<h4>salary</h4>
<p>The total gross salary paid before conversion.</p>
</div>

<div class="dataset-card">
<h4>salary_currency</h4>
<p>Salary currency represented using the ISO 4217 currency code.</p>
</div>

<div class="dataset-card">
<h4>salary_in_usd</h4>
<p>Salary converted into US Dollars for consistent comparison.</p>
</div>

<div class="dataset-card">
<h4>employee_residence</h4>
<p>The employee's country of residence (ISO 3166 country code).</p>
</div>

<div class="dataset-card">
<h4>remote_ratio</h4>
<p>
<b>0</b> – On-site<br>
<b>50</b> – Hybrid / Partially Remote<br>
<b>100</b> – Fully Remote
</p>
</div>

<div class="dataset-card">
<h4>company_location</h4>
<p>The country where the employer's main office is located.</p>
</div>

<div class="dataset-card">
<h4>company_size</h4>
<p>
<b>S</b> – Less than 50 employees<br>
<b>M</b> – 50–250 employees<br>
<b>L</b> – More than 250 employees
</p>
</div>

</div>

""", unsafe_allow_html=True)