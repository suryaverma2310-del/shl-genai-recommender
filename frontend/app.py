import streamlit as st
from backend.genai_recommender import recommend

st.set_page_config(page_title="SHL GenAI Assessment Recommendation Engine")

st.title("🔍 SHL GenAI Assessment Recommendation Engine")

query = st.text_input(
    "Enter hiring requirement",
    "Looking for Java developer assessments with coding skills"
)

top_k = st.slider("Number of recommendations", 1, 10, 5)

if st.button("Get Recommendations"):
    results = recommend(query, top_k)

    st.subheader("Recommended Assessments")
    for _, row in results.iterrows():
        st.write(row["Query"])
        st.markdown(f"[Open Assessment]({row['Assessment_url']})")
