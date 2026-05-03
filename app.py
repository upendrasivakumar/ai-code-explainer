import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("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"))

# --- Page config ---
st.set_page_config(page_title="AI Code Explainer", page_icon="🧠", layout="wide")
st.title("🧠 AI Code Explainer")
st.markdown("Paste any code snippet and get a clear, step-by-step explanation — choose your level and language.")

# --- Sidebar ---
st.sidebar.header("⚙️ Settings")

explanation_mode = st.sidebar.radio(
    "Explanation Mode",
    ["Beginner", "Advanced"],
    help="Beginner: plain English & analogies | Advanced: technical depth & complexity"
)

programming_language = st.sidebar.selectbox(
    "Programming Language",
    [
        "Auto-detect",
        "Python", "JavaScript", "TypeScript", "Java",
        "C", "C++", "C#", "Go", "Rust",
        "Ruby", "PHP", "Swift", "Kotlin",
        "SQL", "HTML/CSS", "Bash/Shell", "R", "MATLAB", "Other"
    ]
)

detect_bugs = st.sidebar.toggle("🐛 Enable Bug Detection", value=False,
    help="Adds a section that scans for potential bugs, issues, and code smells.")

output_language = st.sidebar.selectbox(
    "Output Language",
    ["English", "Hindi", "Spanish", "French", "German", "Telugu", "Tamil"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 💡 Tips for best results")
st.sidebar.markdown("""
- Paste complete functions or classes, not fragments
- Select the language manually for more accurate results
- Use **Beginner** mode if you're learning the concept for the first time
- Use **Advanced** mode for code reviews or interview prep
- Enable **Bug Detection** to catch errors before running the code
""")

# --- Helper: Build prompt ---
def build_prompt(code, language, mode, bug_detect, out_lang):
    lang_hint = f"The programming language is {language}." if language != "Auto-detect" else "Auto-detect the programming language from the code."

    mode_instruction = (
        "Use very simple language. Avoid jargon. When technical terms are unavoidable, explain them in plain words. "
        "Use real-world analogies and relatable comparisons. Keep each step short and encouraging. "
        "Assume the reader has never coded before."
        if mode == "Beginner" else
        "Assume the reader is an experienced developer. Discuss time and space complexity where relevant, "
        "design patterns used, potential edge-cases, and idiomatic language features. Be concise and precise."
    )

    bug_section = """
## 🐛 Bug & Issue Detection
After the explanation, add this section.
List any potential bugs, logic errors, security issues, or code smells you find.
For each issue state: what it is, why it matters, and how to fix it.
If the code looks clean, explicitly say so.
""" if bug_detect else ""

    return f"""You are an expert code educator and software engineer.
Analyze the code below and explain it clearly.
{lang_hint}
Respond in {out_lang}.
Explanation mode: {mode}. {mode_instruction}

Provide your response in this EXACT format with these EXACT section headers:

## 🔍 Language Detected
State the programming language and version if identifiable.

## 📌 Overview
One short paragraph: what this code does overall and what problem it solves.

## 🧩 Step-by-Step Walkthrough
Break the code into logical sections. Number each step.
Quote the relevant code block in a fenced code block before explaining it.
Explain what that block does and why it matters.

## 💡 Key Concepts Used
Bullet list of programming concepts, patterns, or language features this code demonstrates.
Include a one-line explanation for each concept.

## 📊 Complexity Analysis (if applicable)
Time complexity: O(?)
Space complexity: O(?)
Brief reason for each.

## 🎯 What You Should Take Away
2 to 3 sentences summarising the most important lessons from this code.
{bug_section}
---

CODE TO EXPLAIN:
```
{code[:5000]}
```
"""

# --- Main layout ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📝 Paste Your Code")
    code_input = st.text_area(
        "Paste any code here",
        height=380,
        placeholder="""# Example:
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(10))"""
    )

    word_count = len(code_input.split()) if code_input.strip() else 0
    line_count = len(code_input.splitlines()) if code_input.strip() else 0
    if code_input.strip():
        st.caption(f"📏 {line_count} lines · {word_count} tokens (approx)")

with col2:
    st.markdown("### 📖 Explanation")
    result_placeholder = st.empty()
    result_placeholder.info("Your explanation will appear here after you click **Explain Code**.")

# --- Analyze button ---
st.markdown("---")
explain_btn = st.button("✨ Explain Code", use_container_width=True, type="primary")

if explain_btn:
    if not code_input.strip():
        st.warning("⚠️ Please paste some code first.")
    elif len(code_input.strip()) < 10:
        st.warning("⚠️ Code snippet is too short. Please paste a complete snippet.")
    else:
        with st.spinner("Analyzing your code..."):
            prompt = build_prompt(
                code_input,
                programming_language,
                explanation_mode,
                detect_bugs,
                output_language
            )
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are an expert code educator who explains code clearly and accurately."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000
            )
            result = response.choices[0].message.content

        # --- Display mode badge ---
        badge_color = "#d4edda" if explanation_mode == "Beginner" else "#cce5ff"
        text_color = "#155724" if explanation_mode == "Beginner" else "#004085"
        border_color = "#28a745" if explanation_mode == "Beginner" else "#0056b3"
        emoji = "🌱" if explanation_mode == "Beginner" else "⚡"

        st.markdown(f"""
<div style="text-align: center; padding: 14px; border-radius: 10px;
     background: {badge_color}; border: 2px solid {border_color}; margin-bottom: 16px;">
    <p style="color: {text_color}; margin: 0; font-size: 16px; font-weight: 600;">
        {emoji} {explanation_mode} Mode Explanation · {programming_language}
        {"· 🐛 Bug Detection ON" if detect_bugs else ""}
    </p>
</div>
""", unsafe_allow_html=True)

        # --- Full explanation ---
        st.markdown("## 📋 Full Explanation")
        st.markdown(result)
        st.markdown("---")

        # --- Quick stats ---
        col3, col4, col5 = st.columns(3)
        col3.metric("Lines of Code", line_count)
        col4.metric("Mode", explanation_mode)
        col5.metric("Bug Detection", "ON ✅" if detect_bugs else "OFF")

        # --- Download ---
        st.download_button(
            label="⬇️ Download Explanation",
            data=result,
            file_name="code_explanation.md",
            mime="text/markdown",
            use_container_width=True
        )

# --- How to use ---
st.markdown("---")
with st.expander("📚 How to use this tool"):
    st.markdown("""
1. **Paste your code** — any language, any length (up to ~5000 characters for best results)
2. **Select the language** — or leave it as Auto-detect
3. **Choose a mode** — Beginner for plain English, Advanced for technical depth
4. **Enable Bug Detection** (optional) — finds potential bugs and suggests fixes
5. **Click Explain Code** — get your structured explanation instantly
6. **Download** — save the explanation as a Markdown file
""")