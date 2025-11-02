# Streamlit demo app for AI + IoT Smart Campus System (Dashboard Edition)
# Save this file as app.py and run with: streamlit run app.py

import streamlit as st
import pandas as pd
from datetime import datetime
import random

st.set_page_config(page_title="Smart Campus — Dashboard", layout="wide", page_icon="🎓")

# --- Custom styles ---
st.markdown(
    """<style>
    .hero {background: linear-gradient(90deg,#0f172a,#0b1220); color: white; padding: 48px; border-radius: 12px}
    .feature {padding: 18px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.06)}
    .muted {color: #7f8a9a}
    </style>""",
    unsafe_allow_html=True,
)

# --- Header / Hero ---
with st.container():
    col1, col2 = st.columns([2,1])
    with col1:
        st.markdown('<div class="hero">', unsafe_allow_html=True)
        st.title("Smart Campus — AI + IoT Dashboard")
        st.subheader("Automated Attendance & Smart Energy Monitoring")
        st.markdown("<p class='muted'>Real-time insights for faculty and administration — save time, reduce costs, and go green.</p>", unsafe_allow_html=True)
        if st.button("Request a Demo"):
            st.success("Thanks — we'll contact you to schedule a demo.")
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.image("https://picsum.photos/seed/smartcampus/800/500", use_column_width=True)

st.write("---")

# --- Dashboard section ---
st.header("📊 Attendance & Energy Dashboard")

# Sample attendance data
data = {
    'Student Name': ['Aarav', 'Diya', 'Ishan', 'Meera', 'Ravi', 'Simran', 'Vikram', 'Priya'],
    'Attendance (%)': [random.randint(70,100) for _ in range(8)],
    'Energy Saved (kWh)': [round(random.uniform(5,20), 2) for _ in range(8)],
}
df = pd.DataFrame(data)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Average Attendance")
    avg_att = df['Attendance (%)'].mean()
    st.metric(label="Current Month Attendance", value=f"{avg_att:.1f}%", delta="+2.4% vs last month")

with col2:
    st.subheader("Energy Savings")
    total_savings = df['Energy Saved (kWh)'].sum()
    st.metric(label="Total Energy Saved", value=f"{total_savings:.2f} kWh", delta="-5% this week")

st.bar_chart(df.set_index('Student Name')['Attendance (%)'])
st.line_chart(df.set_index('Student Name')['Energy Saved (kWh)'])

st.write("---")

# --- Features ---
st.header("Key Insights")
cols = st.columns(3)
with cols[0]:
    st.markdown("### 🎯 Automated Attendance")
    st.write("AI-based face recognition system records attendance instantly, eliminating manual effort.")
with cols[1]:
    st.markdown("### 💡 Energy Efficiency")
    st.write("IoT sensors manage lights, fans, and projectors based on occupancy — saving power automatically.")
with cols[2]:
    st.markdown("### 📈 Smart Analytics")
    st.write("Monitor class participation, energy usage trends, and efficiency reports from a single dashboard.")

st.write("---")

# --- Contact / Lead capture (non-functional demo) ---
st.header("Get in Touch")
with st.form("contact_form"):
    name = st.text_input("Your name")
    org = st.text_input("Organization / College")
    email = st.text_input("Email")
    message = st.text_area("Brief message / goals")
    submitted = st.form_submit_button("Send & Request Demo")
    if submitted:
        st.success(f"Thanks {name}! We've received your request. (Demo app — no backend attached)")

st.write("---")

# --- Footer ---
st.markdown("### Contact & Follow")
st.write("Email: sales@smartcampus.example (placeholder)")
st.write("Phone: +91-XXXXXXXXXX")
st.write("LinkedIn: https://linkedin.com/company/smartcampus (placeholder)")

st.caption(f"Generated: {datetime.now().isoformat()}")
