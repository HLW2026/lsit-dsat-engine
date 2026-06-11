import streamlit as st

from engine import (
    calculate_dif,
    get_fidelity,
    get_recommendation,
    get_risk_statement
)

from data import training_modules


# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="LSIT DSAT Engine", layout="wide")


# ----------------------------
# SIMPLE PASSWORD LOGIN
# ----------------------------
PASSWORD = "lsit2026"

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False


def login():
    st.title("LSIT Access Portal")
    st.caption("Enter access password to continue")

    password = st.text_input("Password", type="password")

    if st.button("Enter"):
        if password == PASSWORD:
            st.session_state["authenticated"] = True
            st.success("Access granted")
            st.rerun()
        else:
            st.error("Incorrect password")


if not st.session_state["authenticated"]:
    login()
    st.stop()


# ----------------------------
# MAIN APP
# ----------------------------
st.title("LSIT – DSAT Decision Engine (Final Version)")

st.caption("Decision Support Tool for Training Design (DSAT-aligned prototype)")
st.divider()

tab1, tab2, tab3, tab4 = st.tabs([
    "DSAT Analysis",
    "Training Status",
    "Documentation",
    "Outputs"
])


# ----------------------------
# TAB 1 — DSAT ANALYSIS
# ----------------------------
with tab1:

    st.header("DSAT Analysis")

    requirement = st.text_area("Training Requirement")

    d = st.slider("Difficulty", 1, 5, 3)
    i = st.slider("Importance", 1, 5, 3)
    f = st.slider("Frequency", 1, 5, 3)

    skill_type = st.selectbox(
        "Skill Type",
        ["Psychomotor", "Procedural", "Cognitive", "Decision Making", "Declarative"]
    )

    risk_level = st.selectbox(
        "Risk Level",
        ["Low", "Medium", "High", "Critical"]
    )

    if st.button("Run DSAT Analysis"):

        st.session_state["score"] = calculate_dif(d, i, f)
        st.session_state["fidelity"] = get_fidelity(st.session_state["score"])
        st.session_state["rec"] = get_recommendation(skill_type)
        st.session_state["risk"] = get_risk_statement(risk_level)

        st.success("Analysis Complete")


# ----------------------------
# TAB 2 — TRAINING STATUS
# ----------------------------
with tab2:

    st.header("Training Module Status")

    for module in training_modules:

        complete = sum(1 for l in module["lessons"] if l["status"] == "Complete")
        total = len(module["lessons"])

        if complete == total:
            status = "Complete"
        elif complete == 0:
            status = "Not Started"
        else:
            status = "In Progress"

        st.subheader(module["module"])
        st.info(f"Module Status: {status}")

        for lesson in module["lessons"]:
            st.write(f"- {lesson['name']} | {lesson['status']}")


# ----------------------------
# TAB 3 — DOCUMENTATION
# ----------------------------
with tab3:

    st.header("Supporting Documentation")

    for module in training_modules:
        for lesson in module["lessons"]:
            st.write(f"{lesson['name']} → {lesson['doc']}")


# ----------------------------
# TAB 4 — OUTPUTS
# ----------------------------
with tab4:

    st.header("DSAT Output Summary")

    if "score" in st.session_state:

        col1, col2 = st.columns(2)

        with col1:
            st.metric("DIF Score", st.session_state["score"])
            st.info("Fidelity Recommendation")
            st.success(st.session_state["fidelity"])

        with col2:
            st.info("Training Recommendation")
            st.success(st.session_state["rec"])

            st.warning(st.session_state["risk"])

        st.divider()

        st.subheader("Executive Summary")

        st.write(
            f"""
            This requirement has been analysed using DSAT principles.

            - DIF Score: {st.session_state['score']}
            - Fidelity Level: {st.session_state['fidelity']}
            - Recommended Approach: {st.session_state['rec']}
            - Risk Position: {st.session_state['risk']}
            """
        )

    else:
        st.info("Run DSAT analysis in Tab 1 to generate results")