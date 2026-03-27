import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="ReguFlow AI", page_icon="⚖️", layout="centered")

# 2. Advanced CSS for High Visibility (Sidebar Fix + Main Area Contrast)
st.markdown("""
    <style>
    /* Main Background Gradient */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    
    /* 1. SIDEBAR VISIBILITY FIX */
    /* Target sidebar background to ensure it's light enough for dark text */
    [data-testid="stSidebar"] {
        background-color: #f0f2f6 !important;
    }

    /* Target all text in the sidebar to be high-contrast Navy Blue */
    section[data-testid="stSidebar"] .stMarkdown p, 
    section[data-testid="stSidebar"] label, 
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] li {
        color: #001f3f !important; 
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    /* Sidebar Headers */
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3 {
        color: #001f3f !important;
        border-bottom: 2px solid #a2d2ff;
        padding-bottom: 5px;
    }

    /* 2. MAIN BODY VISIBILITY */
    /* Force main area questions and labels to White for contrast against dark bg */
    [data-testid="stWidgetLabel"] p, .stMarkdown p, label {
        color: #ffffff !important; 
        font-size: 1.1rem !important;
    }

    /* Target Radio Button text specifically */
    div[data-testid="stMarkdownContainer"] p {
        color: #ffffff !important;
    }

    /* 3. HEADERS & BUTTONS */
    h1, h2, h3, h4 {
        color: #a2d2ff !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    
    /* Pastel Pink Buttons */
    .stButton>button {
        background-color: #ffafbd !important; 
        color: #0f0c29 !important;
        font-weight: bold !important;
        border-radius: 50px !important;
        border: none !important;
        padding: 10px 25px !important;
    }

    /* Question Card Styling */
    .stRadio {
        background: rgba(255, 255, 255, 0.1);
        padding: 25px;
        border-radius: 15px;
        border: 1px solid rgba(162, 210, 255, 0.3);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar - Project Credentials (Vertical & High Visibility)
st.sidebar.title("Project Credentials")

st.sidebar.subheader("College")
st.sidebar.markdown("Rohini College of Engineering and Technology")

st.sidebar.subheader("Department")
st.sidebar.markdown("Biomedical Engineering")

st.sidebar.subheader("Guide")
st.sidebar.markdown("Mrs. K. Dhanees Surya Jenifer")

st.sidebar.subheader("Team Members")
st.sidebar.markdown("1. **Bharath S**")
st.sidebar.markdown("2. **Jaiharish M R**")
st.sidebar.markdown("3. **Mathan Bharathi**")

# 4. Main App Content
st.title("ReguFlow AI")
st.markdown("#### Smart Chatbot for Medical Device Risk Classification")
st.write("---")

# Initialize Session State to track steps
if 'step' not in st.session_state:
    st.session_state.step = 0
    st.session_state.data = {}

# 5. The 4-Question Sequential Inquiry (CDSCO MDR 2017)
if st.session_state.step == 0:
    st.markdown("### Q1: Critical Use")
    ans = st.radio("Is the medical device **Life-Sustaining or Implantable**?", ["Select", "Yes", "No"], key="q1")
    if ans != "Select":
        st.session_state.data['life'] = (ans == "Yes")
        # Jump to result if Class D (Life-sustaining)
        st.session_state.step = 4 if ans == "Yes" else 1
        st.rerun()

elif st.session_state.step == 1:
    st.markdown("### Q2: Body Entry")
    ans = st.radio("Is the device **Invasive** (enters body via orifice/surface)?", ["Select", "Yes", "No"], key="q2")
    if ans != "Select":
        st.session_state.data['invasive'] = (ans == "Yes")
        st.session_state.step = 2
        st.rerun()

elif st.session_state.step == 2:
    st.markdown("### Q3: Power Source")
    ans = st.radio("Is it an **Active** device (uses electrical/other energy)?", ["Select", "Yes", "No"], key="q3")
    if ans != "Select":
        st.session_state.data['active'] = (ans == "Yes")
        st.session_state.step = 3
        st.rerun()

elif st.session_state.step == 3:
    st.markdown("### Q4: Clinical Contact")
    ans = st.radio("Does it contact **Injured Skin or Internal Organs**?", ["Select", "Yes", "No"], key="q4")
    if ans != "Select":
        st.session_state.data['injured'] = (ans == "Yes")
        st.session_state.step = 4
        st.rerun()

# 6. Result Generation & Form Mapping
if st.session_state.step == 4:
    st.markdown("## Classification Result")
    d = st.session_state.data
    
    # Logic Engine mapping parameters to CDSCO Classes
    if d.get('life'):
        res, forms, rule = "Class D (High Risk)", "MD-7 & MD-9", "Rule 4(2)"
    elif d.get('invasive') and d.get('active'):
        res, forms, rule = "Class C (Moderate High Risk)", "MD-7 & MD-9", "Rule 3(w)"
    elif d.get('injured') or d.get('active') or d.get('invasive'):
        res, forms, rule = "Class B (Moderate Low Risk)", "MD-3 & MD-5", "Rule 3(i)"
    else:
        res, forms, rule = "Class A (Low Risk)", "MD-3 & MD-5", "Rule 3(a)"

    # Visual Result Boxes
    st.success(f"**Classification:** {res}")
    st.info(f"**Forms Required:** {forms}")
    st.warning(f"**Regulatory Basis:** {rule} of MDR 2017")
    
    st.write("---")
    if st.button("Start New Analysis"):
        st.session_state.step = 0
        st.session_state.data = {}
        st.rerun()