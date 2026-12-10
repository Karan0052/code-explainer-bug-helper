import streamlit as st
from review import MODEL, TASKS, generate, static_check

st.set_page_config(page_title="Code Explainer & Bug Helper", layout="wide")
examples = {
    "Average of a list": ("Python", """def average(nums):
    total = 0
    for i in range(1, len(nums)):
        total += nums[i]
    return total / len(nums)

print(average([2, 4, 6]))
"""),
    "Largest negative number": ("Python", """def largest(values):
    result = 0
    for value in values:
        if value > result:
            result = value
    return result

print(largest([-8, -2, -5]))
"""),
    "Adding a string and a number": ("JavaScript", """function add(a, b) {
  return a + b;
}
console.log(add("5", 3));"""),
}
languages = ["Python", "JavaScript", "TypeScript", "Java", "C", "C++", "C#", "Go", "Rust", "PHP", "SQL", "Other"]


def load_example():
    language, code = examples[st.session_state.example]
    st.session_state.language = language
    st.session_state.code = code


st.title("Code Explainer & Bug Helper")
st.caption("Paste a snippet for an AI review on this computer. The app reads your code without executing it.")
with st.sidebar:
    st.header("Review settings")
    model = MODEL
    st.caption(f"Model: {MODEL}")
    mode = st.selectbox("Review mode", list(TASKS))
    st.header("Examples")
    st.selectbox("Choose a snippet", list(examples), key="example")
    st.button("Load example", on_click=load_example)

editor, review = st.columns(2)
with editor:
    st.subheader("Source code")
    language = st.selectbox("Language", languages, key="language")
    code = st.text_area("Paste or edit code", key="code", height=330, max_chars=6000)
    submitted = st.button("Analyze code", type="primary")
with review:
    st.subheader("Review")
    selection = (code, language, mode, model)
    if submitted and not code.strip():
        st.warning("Paste code or load an example first.")
    elif submitted:
        findings = static_check(code) if language == "Python" else "Static checks are available for Python only."
        st.session_state.result = (selection, findings, "", "")
        st.caption("Static check")
        st.code(findings, language=None)
        try:
            with st.spinner("Loading or running the local model…"):
                answer = st.write_stream(generate(code, language, mode, model, findings))
            st.session_state.result = (selection, findings, answer, "")
        except RuntimeError as error:
            st.error(str(error))
            st.session_state.result = (selection, findings, "", str(error))
    elif "result" in st.session_state and st.session_state.result[0] == selection:
        _, findings, answer, error = st.session_state.result
        st.caption("Static check")
        st.code(findings, language=None)
        if error:
            st.error(error)
        else:
            st.markdown(answer)
    else:
        st.caption("Choose Analyze code to review the current snippet.")
