import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

SAMPLE = pd.DataFrame({
    "Risk Group": ["Low", "Moderate", "High"],
    "Students": [58, 27, 15]
})

def show_dashboard(page, username):
    if page == "Overview":
        st.title("Student Success Overview")
        st.write("Welcome to the student retention monitoring dashboard.")
        c1, c2, c3 = st.columns(3)
        c1.metric("Students monitored", "1,250", "+8.2%")
        c2.metric("Low-risk students", "725", "58%")
        c3.metric("High-risk students", "188", "15%")
        left, right = st.columns(2)
        with left:
            st.subheader("Student risk distribution")
            st.plotly_chart(px.pie(SAMPLE, names="Risk Group", values="Students",
                                   hole=0.48, title="Sample risk distribution"),
                            use_container_width=True)
        with right:
            st.subheader("Monthly engagement (sample)")
            monthly = pd.DataFrame({"Month":["Jan","Feb","Mar","Apr","May","Jun"],
                                    "Engagement":[72,75,70,78,82,85]})
            st.plotly_chart(px.line(monthly, x="Month", y="Engagement", markers=True,
                                    title="Engagement score trend"),
                            use_container_width=True)
        st.info("Demonstration dashboard: displayed figures are sample data, not real student records.")
    elif page == "Risk Assessment":
        st.title("Student Dropout Risk Assessment")
        st.write("Enter sample academic and engagement indicators to view a simulated risk estimate.")
        with st.form("risk_form"):
            a,b = st.columns(2)
            with a:
                attendance = st.slider("Attendance (%)", 0, 100, 75)
                gpa = st.slider("Current GPA", 0.0, 4.0, 2.7, 0.1)
                failed = st.number_input("Number of failed courses", 0, 12, 1)
            with b:
                study = st.slider("Weekly study hours", 0, 50, 12)
                engagement = st.select_slider("Engagement level", options=["Low","Medium","High"], value="Medium")
                support = st.selectbox("Academic support access", ["Yes","No"])
            submit = st.form_submit_button("Estimate dropout risk", use_container_width=True)
        if submit:
            score = max(0, min(100, int((100-attendance)*0.35 + (4-gpa)*12 +
                      failed*4 + max(0,15-study)*1.2 +
                      {"Low":12,"Medium":5,"High":0}[engagement] +
                      (5 if support=="No" else 0))))
            risk = "High" if score >= 55 else "Moderate" if score >= 30 else "Low"
            st.subheader("Assessment result")
            st.metric("Estimated risk score", f"{score}/100")
            st.progress(score)
            st.warning(f"Simulated result: **{risk} risk**")
            st.caption("This is a rule-based demonstration only. It is not a trained or validated machine-learning model.")
            if risk == "High":
                st.write("Suggested action: arrange an academic advisor meeting and review attendance and course support.")
            elif risk == "Moderate":
                st.write("Suggested action: monitor progress and offer tutoring or study-planning support.")
            else:
                st.write("Suggested action: continue current learning support and monitor progress.")
    else:
        st.title("About the Project")
        st.markdown("""
        **Project title:** AI-Based Student Dropout Risk Prediction System  
        **Student:** Aizaz Khan  
        **Course:** Programming for AI  
        **Assignment:** Lab #9  

        **Problem:** Educational institutions need early indicators to identify students who may
        discontinue their studies, so that support can be offered in time.

        **ML task:** Classification (future implementation).  
        **Proposed dataset:** UCI *Predict Students' Dropout and Academic Success* dataset.  
        **Dataset source:** https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success

        **Current lab scope:** Interactive Streamlit interface, SQLite registration/login,
        input validation, charts, navigation, and simulated outputs. Model training is not
        included at this stage.
        """)
        st.success("Authentication is required before the dashboard can be accessed.")
