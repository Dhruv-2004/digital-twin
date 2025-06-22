import streamlit as st
from dotenv import load_dotenv
import os
import openai
import requests
import pandas as pd
from openai import OpenAI

st.set_page_config(page_title="Life Twin – Causal Insights")

st.title("👤 Personalized Digital Twin")
st.subheader("Causal Insights from Your Life Data")

# Load .env
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")


st.write("## 1️⃣ Estimate Causal Effect")

if st.button("Run Causal Analysis (Sleep ➝ Steps)"):
    with st.spinner("Contacting causal engine..."):
        res = requests.get("http://localhost:8000/causal/sleep-to-steps")
        if res.status_code == 200:
            st.success("Causal estimate calculated!")
            st.metric("Estimated Effect of 1 Hour Sleep", f"{res.json()['causal_estimate']:.2f} steps")
            st.code(res.json()['refutation'], language="markdown")
        else:
            st.error("Failed to retrieve causal estimate.")

st.write("## 2️⃣ Ask for Explanation (LLM)")

query = st.text_input("What do you want to ask?", "Why does sleep affect my steps?")
if st.button("Ask LLM"):
    with st.spinner("Thinking..."):
        try:
            client = OpenAI(
                base_url="https://models.github.ai/inference",
                api_key=openai_api_key,
            )
            response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are an expert in health data, causality, and life optimization."},
                    {"role": "user", "content": query}
                ],
                model="openai/o4-mini"
            )
            answer = response.choices[0].message.content
            st.write("💡 **LLM Explanation:**")
            st.markdown(answer)
        except Exception as e:
            st.error(f"Error calling OpenAI: {e}")

st.write("## 3️⃣ Upload Your Data (Coming Soon)")

uploaded_file = st.file_uploader("Upload a CSV", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write(df.head())
    st.info("📦 This will be connected to causal modeling soon.")

with st.sidebar:
    st.markdown("### 📌 Project Info")
    st.markdown("Built by Dhruv Suvagiya")
    st.markdown("[GitHub Repo](https://github.com/Dhruv-2004/digital-twin)")

st.write("## 4️⃣ Sleep vs. Exercise Simulation")

minutes = st.slider("Increase sleep duration (min)", 10, 120, 60, step=10)

if st.button("Simulate Effect on Exercise"):
    res = requests.get("http://localhost:8000/counterfactual/exercise", params={"extra_sleep": minutes})
    if res.status_code == 200:
        data = res.json()
        st.metric(label="Estimated Δ Exercise/week", value=f"{data['delta']} units")
        st.write(f"💤 Extra Sleep: +{data['extra_sleep_minutes']} min")
        st.write(f"📉 Original Exercise: {data['original_avg_exercise']} → {data['simulated_avg_exercise']}")
    else:
        st.error("API call failed.")

