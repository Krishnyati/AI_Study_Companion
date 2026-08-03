import streamlit as st

def load_theme():

    st.markdown("""
    <style>

    /* ---------------- Main Background ---------------- */

    .stApp{
        background: linear-gradient(135deg,#EAF4FF,#F8FBFF);
    }

    /* ---------------- Main Container ---------------- */

    .block-container{
        padding-top:2rem;
        padding-bottom:2rem;
        padding-left:3rem;
        padding-right:3rem;
    }

    /* ---------------- Titles ---------------- */

    h1,h2,h3{
        color:#1E3A8A;
        font-weight:bold;
    }

    p{
        color:#444444;
        font-size:16px;
    }

    /* ---------------- Buttons ---------------- */

    .stButton>button{

        width:100%;
        height:48px;

        border:none;
        border-radius:12px;

        background:#2563EB;
        color:white;

        font-size:17px;
        font-weight:bold;

        transition:0.3s;

    }

    .stButton>button:hover{

        background:#1D4ED8;
        color:white;

        transform:scale(1.02);

    }

    /* ---------------- Text Input ---------------- */

    .stTextInput input{

        border-radius:12px;
        border:1px solid #D1D5DB;
        padding:10px;

    }

    /* ---------------- Text Area ---------------- */

    textarea{

        border-radius:12px !important;

    }

    /* ---------------- Select Box ---------------- */

    .stSelectbox div{

        border-radius:12px;

    }

    /* ---------------- File Uploader ---------------- */

    section[data-testid="stFileUploader"]{

        border-radius:15px;
        border:2px dashed #2563EB;
        background:white;
        padding:10px;

    }

    /* ---------------- Metric Cards ---------------- */

    div[data-testid="metric-container"]{

        background:white;

        border-radius:15px;

        padding:15px;

        box-shadow:0px 4px 12px rgba(0,0,0,0.08);

    }

    /* ---------------- Success ---------------- */

    .stSuccess{

        border-radius:12px;

    }

    /* ---------------- Error ---------------- */

    .stError{

        border-radius:12px;

    }

    /* ---------------- Warning ---------------- */

    .stWarning{

        border-radius:12px;

    }

    /* ---------------- Sidebar ---------------- */

    section[data-testid="stSidebar"]{

        background:#FFFFFF;

    }

    </style>
    """, unsafe_allow_html=True)