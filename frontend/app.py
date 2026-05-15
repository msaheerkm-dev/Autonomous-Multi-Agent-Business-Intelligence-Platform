import streamlit as st
import time

from services.api_client import (
    start_workflow,
    get_status
)

from components.timeline import show_timeline
from components.status_panel import show_status


# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Multi-Agent BI Platform",
    layout="wide"
)


# =========================================
# TITLE
# =========================================

st.title("🚀 Autonomous Multi-Agent BI Platform")


# =========================================
# SIDEBAR
# =========================================

st.sidebar.header("Workflow Information")

st.sidebar.write("""
This platform autonomously coordinates:

- Research Agent
- Strategy Agent
- Critic Agent
- Planner Agent
- QA Agent
""")


# =========================================
# INPUT FIELDS
# =========================================

company = st.text_area(
    "Company Description",
    placeholder="Describe your company"
)

product = st.text_area(
    "Product Details",
    placeholder="Describe your product"
)

audience = st.text_area(
    "Target Audience",
    placeholder="Who is the audience?"
)

goals = st.text_area(
    "Business Goals",
    placeholder="What are your goals?"
)

constraints = st.text_area(
    "Constraints",
    placeholder="Budget, timeline, limitations"
)


# =========================================
# WORKFLOW TIMELINE
# =========================================

show_timeline()


# =========================================
# RUN BUTTON
# =========================================

if st.button("Run Workflow"):

    payload = {
        "company_description": company,
        "product_details": product,
        "target_audience": audience,
        "goals": goals,
        "constraints": constraints
    }

    with st.spinner("Launching AI Agents..."):

        response = start_workflow(payload)

        task_id = response.get("task_id")

        st.success("Workflow Started Successfully")

        st.write(f"Task ID: {task_id}")

        # =========================================
        # STATUS TRACKING
        # =========================================

        status_placeholder = st.empty()

        while True:

            status_data = get_status(task_id)

            status = status_data.get("status")

            status_placeholder.info(
                f"Current Status: {status}"
            )

            if status == "completed":

                break

            elif status == "failed":

                st.error("Workflow Failed")

                break

            time.sleep(2)

        # =========================================
        # FINAL OUTPUT
        # =========================================

        st.subheader("Workflow Completed")

        result_obj = status_data.get("result", {})
        
        # Format the result nicely
        import json
        if isinstance(result_obj, dict):
            result_text = json.dumps(result_obj, indent=2)
        else:
            result_text = str(result_obj)

        # Stream the output token by token
        def stream_data(text):
            # split by space to simulate tokens
            for word in text.split(" "):
                yield word + " "
                time.sleep(0.05)

        st.write_stream(stream_data(result_text))