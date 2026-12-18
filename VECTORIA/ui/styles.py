"""Global CSS: white page, navy text and structure, purple + soft pink highlights, glass buttons."""
import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@500;600&family=Inter:wght@400;500;600;700&display=swap');
:root{--navy:#142B4A;--blue:#244B78;--purple:#8B7CF6;--lilac:#EDEAFF;--pink:#8B7CF6;--pink-soft:#EDEAFF;--pink-line:#D9D3FB;
--text:#202938;--muted:#778196;--border:#E7EAF0;--soft:#F7F8FC;
--sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","Inter","Helvetica Neue",Arial,sans-serif;
--display:-apple-system,BlinkMacSystemFont,"SF Pro Display","Inter","Helvetica Neue",Arial,sans-serif;
--hand:"Caveat","Nothing You Could Do","Patrick Hand",cursive;
--lift:none;}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:#FFFFFF;}
.stApp,.stApp p,.stApp label,.stApp li,.stApp input,.stApp textarea,.stApp button,.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp table,.stApp [data-baseweb="select"] div{font-family:var(--sans);color:var(--text);}
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5{font-family:var(--display);color:var(--navy);letter-spacing:-0.01em;}
[data-testid="stHeader"]{background:transparent;}
#MainMenu,footer{visibility:hidden;}
.block-container{padding-top:2.2rem;padding-bottom:4rem;max-width:1240px;}
[data-testid="stSidebar"]{background:#F7F8FC;border-right:1px solid var(--border);}
[data-testid="stSidebar"] .block-container{padding-top:1.5rem;}
.brand{font-family:var(--display);font-weight:700;font-size:1.35rem;color:var(--navy);letter-spacing:0.12em;margin-bottom:0.1rem;}
.brand-sub{color:var(--muted);font-size:0.82rem;line-height:1.35;margin-bottom:1.4rem;}
[data-testid="stSidebar"] [role="radiogroup"]{gap:0.4rem;}
[data-testid="stSidebar"] [role="radiogroup"] label{background:rgba(255,255,255,.7);backdrop-filter:blur(8px);border:1px solid var(--border);border-radius:12px;padding:0.55rem 0.8rem;width:100%;transition:border-color .2s ease;}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{border-color:var(--purple);}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:#142B4A;border-color:var(--navy);}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p,[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) *{color:#FFFFFF !important;}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child{display:none;}
[data-testid="stSidebar"] [role="radiogroup"] p{font-size:0.92rem;font-weight:500;}
.side-foot{color:var(--muted);font-size:0.75rem;margin-top:2rem;line-height:1.5;}
.hero{padding:1.2rem 0 1.6rem 0;}
.hero .mark{font-weight:700;letter-spacing:0.28em;font-size:0.8rem;color:var(--blue);}
.hero h1{font-size:3.6rem;line-height:1.05;margin:0.5rem 0 0.9rem 0;font-weight:700;color:var(--navy);letter-spacing:-0.035em;}
.hero .sub{font-size:1.2rem;color:var(--muted);max-width:640px;line-height:1.5;margin:0;}
.hand{font-family:var(--hand);font-size:1.75rem;color:var(--purple);line-height:1.1;}
.hero .hand{margin-top:1.1rem;transform:rotate(-1.5deg);display:inline-block;}
.page-head{margin-bottom:1.4rem;}
.page-head h1{font-size:2.2rem;font-weight:700;margin:0.1rem 0 0.3rem 0;color:var(--navy);letter-spacing:-0.03em;}
.page-head p{color:var(--muted);margin:0;max-width:760px;}
/* cards */
[data-testid="stVerticalBlockBorderWrapper"]{border-color:var(--border) !important;border-radius:18px !important;background:rgba(255,255,255,.88);}
[class*="st-key-card_"],[class*="st-key-team_"]{background:#FFFFFF;border:1px solid var(--border);border-top:4px solid var(--purple);border-radius:20px;padding:1.5rem 1.3rem 1.4rem 1.3rem;}
.icon-chip{width:50px;height:50px;border-radius:14px;background:var(--lilac);display:flex;align-items:center;justify-content:center;margin:0.2rem 0 1.2rem 0;}
.card-title{font-family:var(--display);font-size:1.35rem;font-weight:650;color:var(--navy);margin:0 0 0.6rem 0;min-height:3.7rem;line-height:1.35;}
.card-text{color:var(--muted);font-size:0.96rem;line-height:1.55;margin:0 0 1.4rem 0;min-height:6.3rem;}
.chips{display:flex;flex-wrap:wrap;gap:0.55rem;margin:0.5rem 0 1.6rem 0;}
.chip{border:1px solid var(--pink-line);background:var(--soft);color:var(--navy);border-radius:999px;padding:0.34rem 0.95rem;font-size:0.86rem;font-weight:500;}
.section-label{font-family:var(--display);font-weight:650;color:var(--navy);font-size:1.08rem;margin:0.2rem 0 0.7rem 0;}
.section-label::after{content:"";display:block;width:34px;height:3px;border-radius:3px;background:var(--purple);margin-top:0.35rem;}
.big-title{font-family:var(--display);font-weight:700;color:var(--navy);font-size:1.7rem;letter-spacing:-0.02em;margin:2.2rem 0 0.2rem 0;}
.big-sub{color:var(--muted);margin:0 0 1.2rem 0;}
.num{display:inline-flex;align-items:center;justify-content:center;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--navy);color:#FFFFFF !important;font-size:0.8rem;font-weight:700;margin-right:0.55rem;}
.step-row{display:flex;align-items:center;font-family:var(--display);font-weight:650;color:var(--navy);font-size:1.02rem;margin:1.1rem 0 0.2rem 0;}
.st-key-result_panel{background:var(--soft);border:1px solid var(--border);border-left:4px solid var(--purple);border-radius:12px;padding:0.3rem 1rem;margin:0.2rem 0 0.4rem 0;}
.interp{color:var(--text);line-height:1.6;font-size:0.97rem;}
.note{background:var(--lilac);border:1px solid #D9D3FB;border-left:4px solid var(--purple);border-radius:14px;padding:1.1rem 1.3rem;color:var(--navy);font-size:0.94rem;line-height:1.65;}
.note b{color:var(--navy);}
.pill{display:inline-block;background:#142B4A;color:#fff !important;border-radius:999px;padding:0.25rem 0.9rem;font-size:0.82rem;font-weight:600;}
.pill,.pill *{color:#FFFFFF !important;}
.hint{color:var(--muted);font-size:0.84rem;margin:-0.2rem 0 0.6rem 0;}
/* glass buttons */
.stButton > button,.stDownloadButton > button{border-radius:14px;border:1px solid rgba(139,124,246,.45);background:rgba(237,234,255,.55);backdrop-filter:blur(12px) saturate(160%);-webkit-backdrop-filter:blur(12px) saturate(160%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.7);color:var(--navy);font-weight:600;padding:0.55rem 1.1rem;transition:background .2s ease,border-color .2s ease;}
.stButton > button:hover,.stDownloadButton > button:hover{border-color:var(--purple);background:rgba(237,234,255,.95);color:var(--navy);}
.stButton > button *,.stDownloadButton > button *{color:var(--navy) !important;}
.stButton > button[kind="primary"],.stButton > button[data-testid="stBaseButton-primary"]{background:rgba(20,43,74,.93);border:1px solid rgba(255,255,255,.4);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);}
.stButton > button[kind="primary"] *,.stButton > button[data-testid="stBaseButton-primary"] *{color:#FFFFFF !important;}
.stButton > button[kind="primary"]:hover,.stButton > button[data-testid="stBaseButton-primary"]:hover{background:#244B78;border-color:var(--purple);}
/* inputs */
[data-baseweb="select"]{cursor:pointer;}
[data-baseweb="select"] input{caret-color:transparent;cursor:pointer;}
[data-baseweb="select"] > div:hover{border-color:var(--pink) !important;}
[data-baseweb="select"] svg{color:var(--navy);fill:var(--navy);}
[data-testid="stNumberInput"] input{border-radius:10px;}
[data-baseweb="input"],[data-baseweb="select"] > div{border-radius:10px !important;border-color:var(--border) !important;background:#fff !important;}
[data-testid="stSlider"] [role="slider"]{background:var(--navy);box-shadow:none;}
[data-testid="stFileUploader"] section{border-radius:14px;border:1px dashed #C9CFDB;background:var(--soft);}
[data-testid="stAlert"]{border-radius:12px;}
[data-testid="stExpander"] details{border-radius:14px;border:1px solid var(--border);background:#FFFFFF;}
[data-testid="stExpander"] summary{font-weight:600;color:var(--navy);}
.stApp .katex{font-size:1.08em;color:var(--text);}
/* image hover: float and zoom */
[data-testid="stImage"],[data-testid="stImageContainer"],[data-testid="stElementContainer"]:has([data-testid="stImage"]){overflow:visible !important;}
[data-testid="stImage"] img{border-radius:14px;border:1px solid var(--border);}
[data-testid="stImage"] [data-testid="stCaptionContainer"],[data-testid="stImageCaption"]{color:var(--muted);}
/* team */
.member{text-align:center;}
.avatar{width:104px;height:104px;border-radius:50%;margin:0.2rem auto 1rem auto;padding:4px;background:var(--purple);}
.avatar > div{width:100%;height:100%;border-radius:50%;background:#FFFFFF;overflow:hidden;display:flex;align-items:center;justify-content:center;font-family:var(--display);font-weight:700;font-size:1.7rem;color:var(--navy);}
.avatar img{width:100%;height:100%;object-fit:cover;display:block;}
.m-name{font-family:var(--display);font-weight:650;font-size:1.02rem;color:var(--navy);margin-bottom:0.8rem;min-height:3rem;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.3;}
.m-meta{text-align:left;margin:0 0 1rem 0;font-size:0.92rem;}
.m-meta div{display:flex;justify-content:space-between;padding:0.3rem 0;border-bottom:1px dashed var(--border);}
.m-meta span{color:var(--muted);}
.m-meta b{color:var(--text);font-weight:600;}
.idbox{background:var(--lilac);border:1px solid var(--pink-line);border-radius:14px;padding:0.9rem 1rem;min-height:5rem;display:flex;flex-direction:column;justify-content:center;}
.idlabel{font-size:0.8rem;color:var(--muted);margin-bottom:0.25rem;}
.idnum{font-family:var(--display);font-weight:700;font-size:1.12rem;letter-spacing:0.03em;white-space:nowrap;color:var(--navy);}
/* force a light look even when the visitor's browser or Streamlit theme is dark */
:root,html,body{color-scheme:light;}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],[data-testid="stHeader"],[data-testid="stSidebar"] > div{color:#202938;}
.stApp [data-baseweb="input"],.stApp [data-baseweb="input"] > div,.stApp [data-baseweb="base-input"],.stApp [data-baseweb="select"] > div,.stApp [data-baseweb="select"] > div > div,.stApp [data-baseweb="textarea"]{background:#FFFFFF !important;color:#202938 !important;}
.stApp input,.stApp textarea{background:#FFFFFF !important;color:#202938 !important;-webkit-text-fill-color:#202938 !important;caret-color:#202938;}
.stApp [data-baseweb="select"] *,.stApp [data-baseweb="input"] *{color:#202938 !important;}
.stApp [data-testid="stNumberInput"] button{background:#F7F8FC !important;color:#202938 !important;}
.stApp [data-testid="stNumberInput"] button *{color:#202938 !important;}
[data-baseweb="popover"],[data-baseweb="popover"] > div,[data-baseweb="menu"],[data-baseweb="popover"] ul,[data-baseweb="popover"] li{background:#FFFFFF !important;color:#202938 !important;}
[data-baseweb="popover"] li *{color:#202938 !important;}
[data-baseweb="popover"] li:hover,[data-baseweb="popover"] li[aria-selected="true"]{background:#EDEAFF !important;}
.stApp [role="radiogroup"] label p,.stApp [data-testid="stWidgetLabel"] p,.stApp label p{color:#202938 !important;}
.stApp [data-baseweb="radio"] > div:first-child{background-color:#FFFFFF !important;border-color:#8B7CF6 !important;}
.stApp [data-baseweb="radio"] input:checked + div,.stApp [data-baseweb="radio"] [aria-checked="true"] > div:first-child{background-color:#142B4A !important;border-color:#142B4A !important;}
.stApp [data-testid="stFileUploader"] section,.stApp [data-testid="stFileUploader"] section *{background:#F7F8FC !important;color:#202938 !important;}
.stApp [data-testid="stFileUploader"] button{background:#FFFFFF !important;border:1px solid #D9D3FB !important;}
.stApp [data-testid="stFileUploader"] button *{background:transparent !important;}
.stApp [data-testid="stExpander"] details,.stApp [data-testid="stExpander"] summary{background:#FFFFFF !important;color:#142B4A !important;}
.stApp [data-testid="stAlert"]{background:#EDEAFF !important;}
.stApp [data-testid="stAlert"] *{color:#142B4A !important;}
.stApp [data-testid="stTable"] *,.stApp table,.stApp th,.stApp td{background:#FFFFFF !important;color:#202938 !important;}
.stApp [data-testid="stSlider"] p,.stApp [data-testid="stSlider"] div{color:#202938;}
.stApp [data-testid="stToggle"] p{color:#202938 !important;}
[data-testid="stSidebar"]{background:#F7F8FC !important;}
.stApp [data-testid="stCaptionContainer"],.stApp [data-testid="stCaptionContainer"] *{color:#778196 !important;}
.stApp [data-baseweb="select"] div{background-color:#FFFFFF !important;}
.stApp [data-baseweb="input"],.stApp [data-baseweb="base-input"],.stApp [data-baseweb="select"] > div{border:1px solid #D9DEE8 !important;border-radius:10px !important;}
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stVerticalBlockBorderWrapper"] > div,[data-testid="stVerticalBlockBorderWrapper"] > div > div{border-color:#E7EAF0 !important;}
.stApp [role="radiogroup"] label > div:first-child{background-color:#FFFFFF !important;border:2px solid #8B7CF6 !important;}
.stApp [role="radiogroup"] label:has(input:checked) > div:first-child{background-color:#142B4A !important;border-color:#142B4A !important;}
.stApp [data-testid="stCheckbox"] label > span,.stApp [data-testid="stToggle"] [data-baseweb="checkbox"] > div:first-child{background-color:#C9CFDB;}
.stApp [data-testid="stToggle"] [data-baseweb="checkbox"] input:checked ~ div:first-of-type,.stApp [data-testid="stToggle"] label:has(input:checked) [data-baseweb="checkbox"] > div:first-child{background-color:#142B4A !important;}
.stApp [data-testid="stSlider"] [role="slider"]{background:#142B4A !important;}
.stApp [data-testid="stSelectbox"] [role="group"],.stApp [data-testid="stNumberInputContainer"],.stApp [data-testid="stTextInputRootElement"]{background:#FFFFFF !important;border:1px solid #D9DEE8 !important;border-radius:10px !important;}
.stApp [data-testid="stSelectbox"] [role="group"] *,.stApp [data-testid="stNumberInputContainer"] input{color:#202938 !important;}
.stApp [data-testid="stSelectbox"] [role="group"] button{background:transparent !important;}
.stApp [data-testid="stSelectbox"] [role="group"] svg{color:#142B4A !important;}
.stApp [data-testid="stSelectbox"] [role="group"] svg path:first-of-type{fill:none !important;}
.stApp [data-testid="stSelectbox"] [role="group"] svg path:not(:first-of-type){fill:#142B4A !important;}
.stApp [data-testid="stNumberInputContainer"] button{background:#F7F8FC !important;color:#202938 !important;border:0 !important;}
.stApp [data-testid="stNumberInputContainer"] button svg,.stApp [data-testid="stNumberInputContainer"] button svg *{fill:#202938 !important;color:#202938 !important;}
.stApp [data-testid="stRadioOption"] > div > div:first-child{background-color:#FFFFFF !important;border:2px solid #8B7CF6 !important;}
.stApp [data-testid="stRadioOption"]:has(input:checked) > div > div:first-child{background-color:#142B4A !important;border-color:#142B4A !important;}
.stApp [data-testid="stToggle"] label > div:first-of-type,.stApp [data-testid="stCheckbox"] label > span:first-of-type{background-color:#C9CFDB !important;}
.stApp [data-testid="stToggle"] label:has(input:checked) > div:first-of-type,.stApp [data-testid="stCheckbox"] label:has(input:checked) > span:first-of-type{background-color:#142B4A !important;}
body > div [role="listbox"],body > div [role="listbox"] li,[data-testid="stSelectboxVirtualDropdown"],[data-testid="stSelectboxVirtualDropdown"] *,ul[role="listbox"] *{background-color:#FFFFFF !important;color:#202938 !important;}
[role="option"]:hover,[role="option"][aria-selected="true"]{background-color:#EDEAFF !important;}
.stApp [data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"],.stApp [data-testid="stSliderThumb"],.stApp [role="slider"]{background-color:#142B4A !important;border-color:#142B4A !important;}
.stApp [data-testid="stSliderThumbValue"]{color:#202938 !important;background:transparent !important;}
.stApp [data-testid="stTickBarMin"],.stApp [data-testid="stTickBarMax"]{color:#778196 !important;}
.stApp [data-testid="stDataFrame"]{background:#FFFFFF;border:1px solid #E7EAF0;border-radius:12px;}
.stApp [data-testid="stVerticalBlock"],.stApp [data-testid="stExpanderDetails"],.stApp [data-testid="stExpander"] details{border-color:#E7EAF0 !important;}
.stApp label:has(input[role="switch"]) > div:first-of-type{background-color:#C9CFDB !important;}
.stApp label:has(input[role="switch"]:checked) > div:first-of-type{background-color:#142B4A !important;}
div:has(> [data-testid="stSelectboxVirtualDropdown"]),div:has(> ul[role="listbox"]),ul[role="listbox"]{border:1px solid #D9DEE8 !important;border-radius:10px !important;background-color:#FFFFFF !important;}
@media (max-width:768px){.hero h1{font-size:2.4rem;}.page-head h1{font-size:1.7rem;}}
"""


def inject() -> None:
    css = "\n".join(line.strip() for line in CSS.splitlines() if line.strip())
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
