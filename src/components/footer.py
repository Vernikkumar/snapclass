import streamlit as st

def footer_home():
    st.markdown("""
        <div style="margin-top:2rem; text-align:center;">
            <p style="font-weight:bold; color:white;">
                Developed by <b>Vernik</b>
            </p>
        </div>
    """, unsafe_allow_html=True)

def footer_dashboard():
    st.markdown("""
        <div style="margin-top:2rem; text-align:center;">
            <p style="font-weight:bold; color:black;">
                Developed by <b>Vernik</b>
            </p>
        </div>
    """, unsafe_allow_html=True)