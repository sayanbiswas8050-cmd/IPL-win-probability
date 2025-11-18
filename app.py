import streamlit as st
import pickle
import pandas as pd

st.title("IPL Match Prediction")

teams =['Rajasthan Royals', 'Royal Challengers Bangalore',
       'Sunrisers Hyderabad', 'Delhi Capitals', 'Chennai Super Kings',
       'Gujarat Titans', 'Lucknow Super Giants', 'Kolkata Knight Riders',
       'Punjab Kings', 'Mumbai Indians']

cities =['Ahmedabad', 'Kolkata', 'Mumbai', 'Navi Mumbai', 'Pune', 'Dubai',
       'Sharjah', 'Abu Dhabi', 'Delhi', 'Chennai', 'Hyderabad',
       'Visakhapatnam', 'Chandigarh', 'Bengaluru', 'Jaipur', 'Indore',
       'Bangalore', 'Raipur', 'Ranchi', 'Cuttack', 'Dharamsala', 'Nagpur',
       'Johannesburg', 'Centurion', 'Durban', 'Bloemfontein',
       'Port Elizabeth', 'Kimberley', 'East London', 'Cape Town']

stadiums = ['Narendra Modi Stadium', 'Eden Gardens', 'Wankhede Stadium',
       'Brabourne Stadium', 'Dr DY Patil Sports Academy',
       'Maharashtra Cricket Association Stadium',
       'Dubai International Cricket Stadium', 'Sharjah Cricket Stadium',
       'Zayed Cricket Stadium', 'Arun Jaitley Stadium',
       'MA Chidambaram Stadium', 'Sheikh Zayed Stadium',
       'Rajiv Gandhi International Stadium',
       'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium',
       'Punjab Cricket Association IS Bindra Stadium',
       'M.Chinnaswamy Stadium', 'Sawai Mansingh Stadium',
       'Holkar Cricket Stadium', 'M Chinnaswamy Stadium',
       'Feroz Shah Kotla',
       'Shaheed Veer Narayan Singh International Stadium',
       'JSCA International Stadium Complex',
       'Punjab Cricket Association Stadium', 'Sardar Patel Stadium',
       'Barabati Stadium', 'Himachal Pradesh Cricket Association Stadium',
       'Subrata Roy Sahara Stadium',
       'Vidarbha Cricket Association Stadium', 'New Wanderers Stadium',
       'SuperSport Park', 'Kingsmead', 'OUTsurance Oval',
       "St George's Park", 'De Beers Diamond Oval', 'Buffalo Park',
       'Newlands']

pipe = pickle.load(open(r"D:\ML project\IPL win probability prediction\pipe.pkl","rb"))

col1,col2 =st.columns(2)

with col1:
    batting_team = st.selectbox("Select the batting team",sorted(teams))

with col2:
    bowling_team = st.selectbox("select the bowling team",sorted(teams))

selected_city =st.selectbox("Select the city",sorted(cities))
selected_stadium = st.selectbox("Select the stadium",sorted(stadiums))

target = st.number_input("Target")

col3,col4,col5 = st.columns(3)
with col3:
    score = st.number_input("Score")
with col4:
    overs = st.number_input("Over_completed")
with col5:
    wicket = st.number_input("Number of Wickets")


if st.button("Predict"):
    need_runs = target - score
    left_balls = 120 - (overs *6)
    wickets = 10 - wicket
    CRR = score/overs 
    RRR = (need_runs*6)/left_balls

    user_input_df = pd.DataFrame({'BattingTeam':[batting_team],'BowlingTeam':[bowling_team],'City':[selected_city],
                                  'stadium':[selected_stadium],'balls_left':[left_balls],'need_runs':[need_runs],
                                  'wickets_left':[wickets],'target':[target],'CRR':[CRR],'RRR':[RRR]})
    st.table(user_input_df)
    result = pipe.predict_proba(user_input_df)
    lose = result[0][0]
    win = result[0][1]
    st.text(batting_team + " win probability : " + str(round(win,2))+ '%')
    st.text(bowling_team + " win probability : " + str(round(lose,2))+ '%')