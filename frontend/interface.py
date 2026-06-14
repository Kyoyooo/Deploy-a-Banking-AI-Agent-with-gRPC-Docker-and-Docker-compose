import os

import requests
import streamlit as st


API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(page_title="Banking AI-Agent", page_icon="B", layout="wide")

st.title("Banking AI-Agent")

with st.sidebar:
    st.subheader("Gateway")
    st.code(API_BASE_URL)
    if st.button("Health Check"):
        try:
            st.json(requests.get(f"{API_BASE_URL}/health", timeout=10).json())
        except requests.RequestException as exc:
            st.error(str(exc))

sample = "My card was stolen and I see an unauthorized transaction."
query = st.text_area("Customer message", value=sample, height=140)

run_clicked = st.button("Run Agent", type="primary")

if run_clicked:
    try:
        response = requests.post(
            f"{API_BASE_URL}/run-agent",
            json={"query": query},
            timeout=180,
        )
        response.raise_for_status()
        result = response.json()
    except requests.RequestException as exc:
        st.error(f"Gateway request failed: {exc}")
    else:
        st.subheader("Final Response")
        st.write(result["final_response"])

        metric_cols = st.columns(3)
        metric_cols[0].metric("Decision", result["decision"])
        metric_cols[1].metric("Next Action", result["next_action"])
        metric_cols[2].metric("Request ID", result["request_id"][:8])

        st.subheader("Workflow Trace")
        st.json(result["trace"], expanded=True)
