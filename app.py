
import streamlit as st

st.set_page_config(
    page_title="Студент үлгерімі",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Студенттің үлгерім жүйесі")
st.caption("Үш пән бойынша орташа балды есептеу")
st.divider()

st.subheader("👤 Студент туралы ақпарат")

name = st.text_input("Студенттің аты-жөні", placeholder="Аты-жөніңізді енгізіңіз")

st.subheader("📚 Пәндер бойынша бағалар")

col1, col2 = st.columns(2)

with col1:
    math_grade = st.number_input(
        "📐 Математика",
        min_value=0,
        max_value=100,
        value=0
    )

    python_grade = st.number_input(
        "🐍 Python",
        min_value=0,
        max_value=100,
        value=0
    )

with col2:
    web_grade = st.number_input(
        "💻 Web бағдарламалау",
        min_value=0,
        max_value=100,
        value=0
    )

st.divider()

if st.button("📊 Орташа балды есептеу", use_container_width=True):

    if name.strip() == "":
        st.warning("Аты-жөніңізді енгізіңіз.")

    else:
        average = (math_grade + python_grade + web_grade) / 3

        st.subheader(f"📋 {name} студентінің нәтижесі")

        st.metric("Орташа балл", f"{average:.2f} / 100")

        st.progress(int(average))

        if average >= 85:
            st.success("Өте жақсы нәтиже! Жарайсыз!")

        elif average >= 70:
            st.info("Жақсы нәтиже! Осылай жалғастырыңыз!")

        elif average >= 50:
            st.warning("Қанағаттанарлық нәтиже.")

        else:
            st.error("Үлгерімді жақсарту қажет.")
