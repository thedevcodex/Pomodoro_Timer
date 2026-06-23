import streamlit as st
import time

st.title("Welcome to Pomodoro timer")

timer_container = st.container()
footer_container = st.container()

st.subheader("How To Use")
st.write("Enter the number of minutes, click Start Timer, and work on your task until the timer ends. When the countdown reaches zero, you'll see a 'Time's up!' message. ⏰")
with timer_container:
    def timer():
        ti = st.number_input("Enter Minutes: ",min_value=1,max_value=25)
        
        if st.button("Start Timer",type="primary"):
            seconds = ti*60
            placeholder = st.empty()
            while seconds>=0:
                mins = seconds // 60
                secs = seconds % 60
                placeholder.info(f"{mins:02d}:{secs:02d}")
                time.sleep(1)
                seconds-=1
            st.warning("Time's up!")

timer()

with footer_container:
    st.divider()
    st.caption("Developed by TheDevCodex 💻")

