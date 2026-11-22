
import re
import streamlit as st

from prompt_engine import generate_prompt, SCHEMA, PROMPTS
from gemini_service import generate_sql
from database import create_database, execute_query


st.set_page_config(
    page_title="Text2Query | AI SQL Workspace",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_database()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #0b1020;
    color: #e8eaf6;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: #10172a;
    border-right: 1px solid #252e46;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

h1, h2, h3, p, label {
    color: #e8eaf6 !important;
}

.hero {
    background: linear-gradient(120deg, #171d38, #242052, #182d4b);
    border: 1px solid #34365f;
    border-radius: 20px;
    padding: 30px 32px;
    margin-bottom: 25px;
}

.hero-tag {
    color: #b8a7ff;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
    margin: 10px 0 8px 0;
}

.hero-subtitle {
    color: #b6bfd8;
    font-size: 15px;
    line-height: 1.6;
}

.section-title {
    font-size: 19px;
    font-weight: 700;
    margin: 22px 0 12px 0;
    color: #ffffff;
}

.info-card {
    background: #141d32;
    border: 1px solid #293653;
    border-radius: 14px;
    padding: 17px;
    min-height: 95px;
}

.info-label {
    color: #9ba8c5;
    font-size: 12px;
    margin-bottom: 8px;
}

.info-value {
    color: #ffffff;
    font-size: 21px;
    font-weight: 700;
}

.prompt-card {
    background: #141d32;
    border: 1px solid #293653;
    border-radius: 12px;
    padding: 14px;
    margin-bottom: 10px;
}

.prompt-name {
    color: #c5b7ff;
    font-weight: 700;
    font-size: 14px;
}

.prompt-desc {
    color: #aab5ce;
    font-size: 12px;
    margin-top: 5px;
}

.panel {
    background: #141d32;
    border: 1px solid #293653;
    border-radius: 16px;
    padding: 20px;
    margin-top: 12px;
}

.stTextArea textarea {
    background: #10182b !important;
    color: #ffffff !important;
    border: 1px solid #344362 !important;
    border-radius: 12px !important;
    font-size: 14px !important;
}

.stTextArea textarea:focus {
    border: 1px solid #9175ff !important;
    box-shadow: 0 0 0 1px #9175ff !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #141d32;
    border-color: #344362;
    color: white;
    border-radius: 10px;
}

.stButton > button {
    background: linear-gradient(100deg, #7555ed, #4d72e8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 11px 20px;
    font-weight: 700;
    min-height: 45px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border: 1px solid #b8a7ff;
    color: white;
    transform: translateY(-1px);
}

.stDownloadButton > button {
    background: #202b45;
    color: #ffffff;
    border: 1px solid #475777;
    border-radius: 10px;
    min-height: 42px;
}

[data-testid="stMetric"] {
    background: #141d32;
    border: 1px solid #293653;
    border-radius: 12px;
    padding: 16px;
}

[data-testid="stMetricValue"] {
    color: #b9a6ff;
}

[data-testid="stDataFrame"] {
    border: 1px solid #293653;
    border-radius: 12px;
}

.stCodeBlock {
    border: 1px solid #344362;
    border-radius: 12px;
}

hr {
    border-color: #293653;
}

.caption {
    color: #929fba;
    font-size: 12px;
}

.footer {
    text-align: center;
    color: #71809f;
    font-size: 12px;
    padding: 25px 0 5px 0;
}
</style>
""", unsafe_allow_html=True)


# Session state

defaults = {
    "sql_editor": "",
    "selected_prompt": "",
    "last_question": "",
    "query_result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Sidebar

with st.sidebar:
    st.markdown("""
    <div style="padding: 5px 0 20px 0;">
        <div style="font-size:27px;font-weight:800;color:white;">
            🔮 Text2Query
        </div>
        <div style="color:#9ba8c5;font-size:12px;margin-top:5px;">
            AI SQL WORKSPACE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### ⚙️ Configuration")

    prompt_version = st.selectbox(
        "Prompt Engineering Version",
        list(PROMPTS.keys())
    )

    

    st.divider()

    st.markdown("### 🗄️ Database Schema")
    st.code(SCHEMA, language="sql")

    


# Header

st.markdown("""
<div class="hero">
    <div class="hero-tag"></div>
    <div class="hero-title">Natural Language → SQL</div>
    <div class="hero-subtitle">
        Transform everyday questions into SQL queries.
        Generate, inspect, validate and execute queries
        using Gemini AI and your SQLite database.
    </div>
</div>
""", unsafe_allow_html=True)




# Question input

st.markdown('<div class="section-title">01 / Ask your database</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="caption">Write your question in natural language. '
    'Choose a prompt version from the sidebar.</div>',
    unsafe_allow_html=True
)

question = st.text_area(
    "Your question",
    height=110,
    key="question_input",
    label_visibility="collapsed"
)

generate_col, hint_col = st.columns([1, 2])

with generate_col:
    generate_clicked = st.button(
        "✦  Generate SQL",
        type="primary",
        use_container_width=True
    )

with hint_col:
    st.markdown(
        '<div style="padding-top:13px;color:#8e9bb8;font-size:12px;">'
        
        '</div>',
        unsafe_allow_html=True
    )


if generate_clicked:

    st.session_state["sql_editor"] = ""
    st.session_state["query_result"] = None
    st.session_state["selected_prompt"] = ""
    st.session_state["last_question"] = ""

    if not question.strip():
        st.warning("Please enter a question first.")

    else:
        with st.spinner("Gemini is generating your SQL query..."):
            try:
                prompt = generate_prompt(
                    prompt_version,
                    question.strip()
                )

                sql = generate_sql(prompt)

                sql = re.sub(
                    r"^```(?:sql)?\s*|\s*```$",
                    "",
                    sql.strip(),
                    flags=re.IGNORECASE
                ).strip()

                if not sql:
                    raise ValueError(
                        "Gemini returned an empty SQL query."
                    )

                st.session_state["sql_editor"] = sql
                st.session_state["selected_prompt"] = prompt_version
                st.session_state["last_question"] = question.strip()

                st.success("SQL generated successfully.")

            except Exception as error:
                st.error(f"Generation failed: {error}")


# SQL editor

if st.session_state["sql_editor"]:

    st.markdown(
        '<div class="section-title">02 / Review generated SQL</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="panel">
        <div style="color:#aebbd5;font-size:12px;">
            NATURAL LANGUAGE INPUT
        </div>
        <div style="color:white;font-weight:600;margin-top:7px;">
            {st.session_state["last_question"]}
        </div>
        <div style="color:#a995ff;font-size:12px;margin-top:10px;">
            Prompt: {st.session_state["selected_prompt"]}
        </div>
    </div>
    """, unsafe_allow_html=True)

    edited_sql = st.text_area(
        "SQL Editor",
        height=160,
        key="sql_editor",
        label_visibility="collapsed"
    )

    execute_clicked = st.button(
        "▶  Validate & Execute SQL",
        type="primary",
        use_container_width=True
    )

    if execute_clicked:

        st.session_state["query_result"] = None

        try:
            result = execute_query(edited_sql)

            st.session_state["query_result"] = result

            st.success("SQL validation successful. Query executed.")

        except Exception as error:
            st.error(f"Execution failed: {error}")


# Results

if st.session_state["query_result"] is not None:

    result = st.session_state["query_result"]

    st.markdown(
        '<div class="section-title">03 / Query results</div>',
        unsafe_allow_html=True
    )

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric("Total Rows", len(result))

    with r2:
        st.metric("Total Columns", len(result.columns))

    with r3:
        st.metric("Execution Status", "Success")

    st.dataframe(
        result,
        use_container_width=True,
        hide_index=True
    )

    csv_data = result.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇  Download Results as CSV",
        data=csv_data,
        file_name="text2query_results.csv",
        mime="text/csv",
        use_container_width=True
    )


# Footer

st.markdown("""
<div class="footer">
   
</div>
""", unsafe_allow_html=True)
