import streamlit as st


def show_status(status):

    st.success(f"Workflow Status: {status}")