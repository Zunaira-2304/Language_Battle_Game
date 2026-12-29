import html
import random
import time
import joblib
import pandas as pd
import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator

st.set_page_config(page_title="Language Battle", page_icon="🤖")

NAMES = {"ar": "Arabic", "bg": "Bulgarian", "de": "German", "el": "Greek",
         "en": "English", "es": "Spanish", "fr": "French", "hi": "Hindi",
         "it": "Italian", "ja": "Japanese", "nl": "Dutch", "pl": "Polish",
         "pt": "Portuguese", "ru": "Russian", "sw": "Swahili", "th": "Thai",
         "tr": "Turkish", "ur": "Urdu", "vi": "Vietnamese", "zh": "Chinese"}

COUNTRIES = {"ar": "Saudi Arabia, Egypt, UAE", "bg": "Bulgaria",
             "de": "Germany, Austria, Switzerland", "el": "Greece, Cyprus",
             "en": "UK, USA, Australia", "es": "Spain, Mexico, Argentina",
             "fr": "France, Canada, Belgium", "hi": "India",
             "it": "Italy, Switzerland", "ja": "Japan",
             "nl": "Netherlands, Belgium", "pl": "Poland",
             "pt": "Brazil, Portugal", "ru": "Russia, Belarus, Kazakhstan",
             "sw": "Tanzania, Kenya", "th": "Thailand",
             "tr": "Turkey, Cyprus", "ur": "Pakistan, India",
             "vi": "Vietnam", "zh": "China, Taiwan, Singapore"}

@st.cache_resource
def load():
    return joblib.load("language.joblib"), pd.read_csv("quiz.csv")

model, quiz = load()
s = st.session_state

def new_question():
    row = quiz.sample(1).iloc[0]
    wrong = random.sample([c for c in NAMES if c != row["labels"]], 3)
    s.text, s.answer = row["text"], row["labels"]
    s.options = random.sample(wrong + [s.answer], 4)
    s.result = None
    s.picks = {}

def restart():
    s.round, s.you, s.ai = 1, 0, 0
    new_question()

def play(choice):
    first, second = choice, model.predict([s.text])[0]
    s.you += int(first == s.answer)
    s.ai += int(second == s.answer)
    s.result = (first, second)
    s.animate = True

def pick(player, code):
    s.picks[player] = code
    if len(s.picks) == 2:  # both has answered the question 
        first, second = s.picks[1], s.picks[2]
        s.you += int(first == s.answer)
        s.ai += int(second == s.answer)
        s.result = (first, second)
        s.animate = False

@st.cache_data(show_spinner=False)
def meaning(text, source, target):
    if source == target:
        return text
    try:
        return GoogleTranslator(source="auto", target=target).translate(text)
    except Exception:  # Google mana kare to backup service
        codes = {"ar": "ar-SA", "bg": "bg-BG", "de": "de-DE", "el": "el-GR",
                 "en": "en-GB", "es": "es-ES", "fr": "fr-FR", "hi": "hi-IN",
                 "it": "it-IT", "ja": "ja-JP", "nl": "nl-NL", "pl": "pl-PL",
                 "pt": "pt-PT", "ru": "ru-RU", "sw": "sw-KE", "th": "th-TH",
                 "tr": "tr-TR", "ur": "ur-PK", "vi": "vi-VN", "zh": "zh-CN"}
        return MyMemoryTranslator(source=codes[source], target=codes[target]).translate(text)

def next_round():
    s.round += 1
    new_question()

if "round" not in s:
    restart()

BLUE, RED, GREEN = "#7dd3fc", "#fde047", "#4ade80"

st.markdown("""<style>
/* dropdown numbers size increase */
[role="option"], [role="option"] * {font-size: 40px !important; color: #000 !important;}
[role="option"] {min-height: 48px !important;}
/* "Choose or add an option" clearly visible */
div[data-testid="stSelectbox"] input::placeholder {color: #cbd5e1 !important;}
:root {--size:1.8;}  /* game size increase */
.stButton button {width:100%; border-radius:14px; padding:.8rem; font-weight:600;}
.box {border:2px solid #9995; border-radius:14px; padding:.8rem; margin:.4rem 0; text-align:center;}
.big {font-size:2.6rem; font-weight:800;}
.stApp {background-color:#070b1a; background-image:
  radial-gradient(circle at 15% 20%, #1d4ed855, transparent 40%),
  radial-gradient(circle at 85% 80%, #7c3aed55, transparent 40%),
  linear-gradient(#38bdf812 1px, transparent 1px),
  linear-gradient(90deg, #38bdf812 1px, transparent 1px);
  background-size:100% 100%, 100% 100%, 40px 40px, 40px 40px;}
header[data-testid="stHeader"] {background:transparent;}
.stApp, .stApp label, .stApp p {color:#e5e7eb;}
.title {font-size:3rem; font-weight:800; text-align:center; color:#67e8f9; text-shadow:0 0 18px #22d3ee99;}
.sub {text-align:center; color:#a5b4fc; letter-spacing:2px; margin-bottom:1rem;}
.box {background:#111a33cc;}
.stButton button {background:#111a33; border:1px solid #38bdf8;}
.stButton button:hover {box-shadow:0 0 14px #22d3ee;}
div[data-baseweb="select"] > div {background:#111a33; color:#e5e7eb;}
.block-container, [data-testid="stMainBlockContainer"] {max-width:900px !important; zoom:var(--size); padding-top:2.5rem;}
.title {font-size:4rem;} .sub {font-size:1.2rem;}
.box {font-size:1.35rem; padding:1rem;}
.big {font-size:3.4rem;}
.question {font-size:1.9rem; line-height:1.6; padding:1.8rem; border:2px solid #38bdf8; box-shadow:0 0 20px #22d3ee44;}
.stButton button {min-height:4rem;}
.stButton button p {font-size:1.4rem;}
div[data-testid="stRadio"] p, div[data-testid="stSelectbox"] p, div[data-testid="stProgress"] p {font-size:1.15rem;}
div[data-baseweb="select"] div {background-color:#111a33; color:#e5e7eb;}
.stApp [data-testid="stAlert"] p {color:#000; font-size:1.25rem;}
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div, div[data-testid="stSelectbox"] [role="group"] {min-height:3.6rem; border:2px solid #38bdf8; border-radius:14px;}
div[data-testid="stSelectbox"] div[data-baseweb="select"] *, div[data-testid="stSelectbox"] input {font-size:1.5rem !important;}
div[data-testid="stSelectbox"] input {min-height:3.4rem; background:#111a33; color:#e5e7eb;}
div[data-testid="stSelectbox"] {margin-bottom:1rem;}
div[data-testid="stAlert"] {margin:1.5rem 0;}
div[data-testid="stAlert"] p {text-align:center; font-weight:700;}
</style>""", unsafe_allow_html=True)

def box(content, color="#9995", extra=""):
    return f'<div class="box {extra}" style="border-color:{color}">{content}</div>'

def scores(area, you, ai):
    left, right = area.columns(2)
    for col, name, value, color in ((left, A, you, BLUE), (right, B, ai, RED)):
        col.markdown(box(f'<div style="color:{color}">{name}</div><div class="big" style="color:{color}">{value}</div>', color),
                     unsafe_allow_html=True)

def options(area, choice, guess=None, answer=None):
    cards = ""
    for code in s.options:
        tags, color = [], "#9995"
        if code == choice:
            tags.append(f'<b style="color:{BLUE}">{A}</b>')
            color = BLUE
        if code == guess:
            tags.append(f'<b style="color:{RED}">{B}</b>')
            color = RED if code != choice else "#9333ea"
        if code == answer:
            tags.append(f'<b style="color:{GREEN}">✓ Correct</b>')
        cards += box(f"{NAMES[code]} &nbsp; {' · '.join(tags)}", color)
    area.markdown(cards, unsafe_allow_html=True)

st.markdown('<div class="title">🤖 Language Battle</div><div class="sub">Human vs AI · Player vs Player</div>', unsafe_allow_html=True)
mode = st.radio("Choose game mode", ["Player vs AI", "2 Player"],
                key="mode", on_change=restart, horizontal=True)
A, B = ("Player 1", "Player 2") if mode == "2 Player" else ("You", "AI")
choice_rounds = st.selectbox("How many questions? (select or type 1 to 50)", ["5", "10", "15", "20"],
                             accept_new_options=True, on_change=restart)
text = str(choice_rounds).strip()
if text.isdecimal() and 1 <= int(text) <= 50:
    rounds = int(text)
else:
    st.warning("Please enter a number from 1 to 50. Using 5 for now.")
    rounds = 5
score_area = st.empty()
if s.round > rounds:
    scores(score_area, s.you, s.ai)
    if s.you > s.ai:
        st.success(f"🎉 {A} wins!")
        st.balloons()
    elif s.you < s.ai:
        if mode == "2 Player":
            st.success(f"🎉 {B} wins!")
        else:
            st.error("🤖 AI wins.")
    else:
        st.info("🤝 It's a tie!")
    st.button("Play again", on_click=restart)
    st.stop()

st.progress(s.round / rounds, text=f"Question {s.round} / {rounds}")
st.markdown(box(html.escape(s.text), "#38bdf8", "question"), unsafe_allow_html=True)

if not s.result:
    scores(score_area, s.you, s.ai)
    if mode == "2 Player":
        for player, col, name in zip((1, 2), st.columns(2), (A, B)):
            with col.container(border=True):
                st.markdown(f"**{name}**")
                if player in s.picks:
                    st.success("Answer locked 🔒")
                else:
                    for code in s.options:
                        st.button(NAMES[code], key=f"p{player}_{code}",
                                  on_click=pick, args=(player, code), use_container_width=True)
    else:
        for code in s.options:
            st.button(NAMES[code], key=code, on_click=play, args=(code,), use_container_width=True)
else:
    choice, guess = s.result
    area = st.empty()
    if s.animate:
        # first your answer then ai then correct answer
        scores(score_area, s.you - int(choice == s.answer), s.ai - int(guess == s.answer))
        options(area, choice)
        with st.spinner("AI is thinking..."):
            time.sleep(1.5)
        options(area, choice, guess)
        time.sleep(1)
        s.animate = False
    if mode == "2 Player":
        left, right = area.columns(2)
        options(left, choice, None, s.answer)
        options(right, None, guess, s.answer)
    else:
        options(area, choice, guess, s.answer)
    scores(score_area, s.you, s.ai)
    st.info(f"🌍 {NAMES[s.answer]} is mainly spoken in: {COUNTRIES[s.answer]}")
    target = st.radio("Show meaning in", ["Urdu", "English"], horizontal=True)
    try:
        st.info(" " + meaning(s.text, s.answer, {"Urdu": "ur", "English": "en"}[target]))
    except Exception as error:
        st.warning(f"Could not get the meaning: {type(error).__name__}: {error}")
    st.button("Next question ➡️", on_click=next_round, type="primary")

    
    