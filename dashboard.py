import streamlit as st  
from src.database import log_intake
from src.database import get_history_intake
from src.database import get_today_total_intake
from src.agent import water_intake     
import datetime
from datetime import date
import pandas as pd

if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False
    
if not st.session_state.tracker_started:
    st.title("Welcome to your AI Water Tracker App")
    st.markdown("""
    Track your daily hydration levels using AI and stay hydrated and healthy!
    """)
    
    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.rerun()

else:
    st.title("AI Water Tracker Dashboard")
    
    #sidebar : takes input
    st.sidebar.header("Log your water intake")
    user_id = st.sidebar.text_input("User ID",value="user_123")
    intake_ml = st.sidebar.number_input("Water Intake (ml)",min_value=0,step=100)
    
    if st.sidebar.button("Submit"):
        if user_id and intake_ml:
            log_intake(user_id,intake_ml)
            st.success(f"Logged {intake_ml}ml for {user_id}")
            
            todays_total_intake_ml = get_today_total_intake(user_id)
            
            agent = water_intake()
            feedback = agent.analyze(todays_total_intake_ml)
            st.info(f"AI Feedback : {feedback}")
            
    #divider
    st.markdown("---")
    
    #history
    st.header("Water intake history")
    
    if user_id:
        history = get_history_intake(user_id)
        if history:
            dates = [date.fromisoformat(row[1]) for row in history]
            values = [row[0] for row in history]
            
            df = pd.DataFrame({
                "Date" : dates,
                "Water Intake (ml)" : values
            })
            
            st.dataframe(df)
            st.line_chart(df,x="Date",y="Water Intake (ml)")
        else:
            st.warning("No water intake data found. Please log your intake first")