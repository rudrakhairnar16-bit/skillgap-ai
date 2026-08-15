"""Premium Streamlit dashboard for SkillGap AI."""
import os

import streamlit as st
from dotenv import load_dotenv

from src.data_loader import load_resources, load_roles
from src.ollama_service import DEFAULT_MODEL, generate_roadmap
from src.skill_analyzer import analyze_skills


load_dotenv()
st.set_page_config(page_title="SkillGap AI", page_icon="✦", layout="wide", initial_sidebar_state="collapsed")
st.markdown(
    """<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
    .stApp {background: #f5f7fb; color: #17213a; font-family: 'DM Sans', sans-serif;}
    .block-container {max-width: 1160px; padding: 1.25rem 2rem 4rem;}
    #MainMenu, footer, header {visibility: hidden;}
    .brandbar {display:flex; justify-content:space-between; align-items:center; margin-bottom:1.3rem;}
    .brand {font:800 1.25rem 'Manrope',sans-serif; color:#192342; letter-spacing:-.04em;}
    .brand span {display:inline-flex; background:#6749eb; color:#fff; width:28px; height:28px; border-radius:9px; align-items:center; justify-content:center; margin-right:8px;}
    .status {font-size:.76rem; color:#367a58; background:#e8f7ef; padding:.42rem .7rem; border-radius:99px; font-weight:700;}
    .hero {background: radial-gradient(circle at 82% 15%, #8472ff 0, transparent 27%), linear-gradient(112deg,#101b3e,#273a8d 58%,#5e43d9); color:#fff; border-radius:26px; padding:2.7rem 3rem; margin-bottom:1.55rem; box-shadow:0 19px 40px rgba(37,48,123,.19);}
    .eyebrow {font-size:.72rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase; color:#aee7ff; margin-bottom:.8rem;}
    .hero h1 {font:800 2.65rem/1.1 'Manrope',sans-serif; margin:0 0 .75rem; letter-spacing:-.055em;}.hero p {font-size:1rem; margin:0; max-width:570px; color:#dfe6ff;}
    .input-wrap {background:#fff; padding:1.25rem 1.4rem .75rem; border-radius:19px; border:1px solid #e6eaf3; box-shadow:0 6px 20px rgba(37,47,75,.045); margin-bottom:1.6rem;}
    .label {font-size:.72rem; font-weight:800; letter-spacing:.11em; text-transform:uppercase; color:#747e94; margin:.2rem 0 .5rem;}
    .section-title {font:800 1.22rem 'Manrope',sans-serif; color:#17213a; letter-spacing:-.035em; margin:1.75rem 0 .85rem;}
    [data-testid="stMetric"] {background:#fff; border:1px solid #e6eaf3; border-radius:18px; padding:1rem 1.2rem; box-shadow:0 6px 18px rgba(37,47,75,.035);}
    [data-testid="stMetricLabel"] {font-size:.77rem; color:#737d93; font-weight:700;}[data-testid="stMetricValue"] {font-family:'Manrope',sans-serif; color:#192342;}
    .readiness-card {background:#fff; border:1px solid #e6eaf3; border-radius:20px; padding:1.35rem; height:100%; box-sizing:border-box; box-shadow:0 6px 18px rgba(37,47,75,.035);}
    .ring {width:124px;height:124px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:.5rem auto 1rem; background:conic-gradient(#6649eb var(--score), #e9ecf4 0);}.ring-inner {width:100px;height:100px;border-radius:50%;background:white;display:flex;align-items:center;justify-content:center;flex-direction:column;}.ring-inner b {font:800 1.7rem 'Manrope',sans-serif;color:#182344;}.ring-inner small {color:#788198;font-size:.7rem;}
    .mini-heading {font:800 .95rem 'Manrope',sans-serif; margin:0 0 .8rem;}.chips {line-height:2.3;}.chip {display:inline-block; background:#eef0ff; color:#4940a8; padding:.24rem .6rem; margin:0 .33rem .33rem 0; border-radius:7px; font-size:.8rem; font-weight:700;}.chip.missing {background:#fff1ed;color:#b85538;}
    .resource-card {background:#fff; border:1px solid #e6eaf3; border-radius:14px; padding:.85rem 1rem; margin-bottom:.5rem;}.resource-skill {font-size:.71rem; color:#7359de; text-transform:uppercase; letter-spacing:.08em; font-weight:800;}.resource-name {font-weight:700; color:#253152; margin-top:.13rem;}
    div.stButton > button {background:linear-gradient(120deg,#5141d3,#7659ed); border:0; border-radius:10px; color:#fff; font-weight:700; padding:.67rem 1.3rem; box-shadow:0 7px 14px rgba(92,70,220,.2);}div.stButton > button:hover {color:white; transform:translateY(-1px);}
    .caption {color:#7a8396;font-size:.84rem;}.stProgress > div > div {background:#6550e7;}
    </style>""",
    unsafe_allow_html=True,
)


def skill_chips(skills: list[str], kind: str = "") -> str:
    if not skills:
        return '<span class="caption">No skills in this group yet.</span>'
    return '<div class="chips">' + "".join(f'<span class="chip {kind}">{skill}</span>' for skill in skills) + "</div>"


roles = load_roles()
resources = load_resources()
role_names = sorted(roles["role"].unique())
st.markdown('<div class="brandbar"><div class="brand"><span>✦</span>SkillGap AI</div><div class="status">● LOCAL AI READY</div></div>', unsafe_allow_html=True)
st.markdown('<div class="hero"><div class="eyebrow">Career intelligence for students</div><h1>Build the skills your future role needs.</h1><p>Turn your current knowledge into a focused, practical plan—one skill, one project, one week at a time.</p></div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="input-wrap"><div class="label">Create your skill profile</div>', unsafe_allow_html=True)
    input_a, input_b, input_c = st.columns([1, 1.7, .85], gap="medium")
    with input_a:
        target_role = st.selectbox("Your target role", role_names)
    with input_b:
        current_skills = st.text_input("Skills you already know", "Python, Pandas, SQL", help="Separate each skill with a comma.")
    with input_c:
        st.write("")
        generate_with_ai = st.checkbox("AI roadmap", value=True)
        analyze = st.button("Analyze profile  →", type="primary")
    st.markdown('</div>', unsafe_allow_html=True)

if not analyze:
    st.markdown('<p class="caption">Start with skills you can explain or use in a small project. Your result stays local to your computer.</p>', unsafe_allow_html=True)
    st.stop()

result = analyze_skills(target_role, current_skills, roles)
score = result["readiness_score"]
st.markdown('<div class="section-title">Your career snapshot</div>', unsafe_allow_html=True)
summary, match_count, gap_count, effort = st.columns([1.25, 1, 1, 1], gap="medium")
with summary:
    st.markdown(f'<div class="readiness-card"><div class="mini-heading">Role readiness</div><div class="ring" style="--score:{score * 3.6}deg"><div class="ring-inner"><b>{score}%</b><small>aligned</small></div></div><div class="caption">Based on the weighted {target_role} skill profile.</div></div>', unsafe_allow_html=True)
with match_count:
    st.metric("Matched skills", len(result["matched_skills"]))
with gap_count:
    st.metric("Skills to build", len(result["missing_skills"]))
with effort:
    level = "Strong start" if score >= 60 else "On your way" if score >= 30 else "Foundation phase"
    st.metric("Current stage", level)

st.markdown('<div class="section-title">Where to focus</div>', unsafe_allow_html=True)
strengths, priorities = st.columns([1, 1.12], gap="medium")
with strengths:
    st.markdown('<div class="readiness-card"><div class="mini-heading">✓ Skills you already match</div>', unsafe_allow_html=True)
    st.markdown(skill_chips(result["matched_skills"]), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
with priorities:
    st.markdown('<div class="readiness-card"><div class="mini-heading">◎ Priorities to build next</div>', unsafe_allow_html=True)
    st.markdown(skill_chips(result["missing_skills"], "missing"), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">Curated learning resources</div>', unsafe_allow_html=True)
recommended = resources[resources["skill"].isin(result["missing_skills"])]
if recommended.empty:
    st.info("No additional resources are required for this demo profile.")
else:
    for row in recommended.itertuples(index=False):
        with st.container():
            card, link = st.columns([5, 1])
            with card:
                st.markdown(f'<div class="resource-card"><div class="resource-skill">{row.skill}</div><div class="resource-name">{row.resource}</div></div>', unsafe_allow_html=True)
            with link:
                st.link_button("Open resource", row.url, use_container_width=True)

if generate_with_ai and result["missing_skills"]:
    st.markdown('<div class="section-title">Your four-week roadmap</div>', unsafe_allow_html=True)
    with st.spinner("Your local AI is creating a focused roadmap. The first request may take a few minutes..."):
        roadmap, error = generate_roadmap(result)
    if error:
        st.warning(f"Roadmap could not be generated yet: {error}")
        with st.expander("Show a quick starter plan", expanded=True):
            for week, skill in enumerate(result["missing_skills"][:4], start=1):
                st.write(f"**Week {week} · {skill}** — learn the fundamentals and complete one small exercise.")
    else:
        st.markdown(roadmap)
