# import streamlit as st


# st.title("AI Career Guidance System")

# skill = st.text_input("Enter your skills")
# interest = st.text_input("Enter your interest")
# marks = st.slider("Enter your marks", 0, 100)

# if st.button("Predict Career"):
#     career = predict_career(skill, interest, marks)
#     st.write("Recommended Career:", career)
#     st.write("Required Skills:", career_roadmap.get(career, []))
import pandas as pd # panda is python library that are used to preprocessing and cleaning the data

# Read the csv file using pandas 

career_data = pd.read_csv("career_guidance_dataset_500_rows.csv" )

df= career_data
print(df["skills"].unique())
print(df["interest"].unique())
