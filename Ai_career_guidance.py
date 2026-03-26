# importing library for load the dataset 

import pandas as pd # panda is python library that are used to preprocessing and cleaning the data

# Read the csv file using pandas 

career_data = pd.read_csv("career_guidance_dataset_500_rows.csv" )

df= career_data

# head() Method print first five row of the data 

# print(career_data.head())

# Check data missing inside the dataset or not 

# print(career_data.isnull().sum())

# for train the model the data is in text. we have to convert into numbers 

# for converting dataset text to number , i am going to use ml algorithm that is labelEncoder

# importing labelEncoder from preprocessing of sklearn

from sklearn.preprocessing  import LabelEncoder

le_skill = LabelEncoder()
le_interest = LabelEncoder()
le_career = LabelEncoder()

df["skills"] = le_skill.fit_transform(df["skills"])
df["interest"] = le_interest.fit_transform(df["interest"])
df["career"] = le_career.fit_transform(df["career"])

# for converting text to number , i used fit_transform. fit it learns all unique values and transform it helps to convert text to number 

# now , i am going to split the data into two part train and test

# for splitting the data , in am going to one of algorithm of ml 

# before it , i have to break the data into target and features 


# iloc means integer location based indexing

X = df.iloc[ : , : -1]  # select all row and select all columns except last so that X = all input features (independent variables)
y = df.iloc[: ,  -1] # all rows and only last column only so become y = target/output (dependent variable)

# importing train_test_split for slipt the data into two part 

# i will use 80% data for training the model and 20% will be use for for testing 

from sklearn.model_selection import train_test_split

x_train , x_test , y_train , y_test = train_test_split( X , y , test_size=0.2 , random_state=42)

# i am going to train the model using one of algorithm of sklearn that is RandomForest 

# importing through ensemble 
from sklearn.ensemble import RandomForestClassifier 

#RandomForestClassifier is a machine learning algorithm used for classification tasks in short many decision trees working together

model = RandomForestClassifier()

model.fit(x_train , y_train)

# now i am going to check the accuracy using ml algo 

# Importing accuracy_score
from sklearn.metrics import  accuracy_score

# testing the train model 
y_prediction = model.predict(x_test)

# check accuracy using accuracy_score 

# print("Accuracy :" , accuracy_score(y_test , y_prediction)) 


def predict_career(skill , interest , marks):
    
    skill_encoded= le_skill.transform([skill])[0]
    interest_encoded= le_interest.transform([interest])[0]
    
    input_data = pd.DataFrame({
        "skills" : [skill_encoded],
        "interest" : [interest_encoded],
        "marks" : [marks]
    })
    
    prediction=model.predict(input_data)
    return le_career.inverse_transform(prediction)[0]



# this is basically career recommendation roadmap that decide my system if some ask based on their information. 
career_roadmap = {
    "AI Engineer": [
        "Learn Python (Advanced)",
        "Learn Machine Learning",
        "Learn Deep Learning (TensorFlow/PyTorch)",
        "Build Projects (NLP, Computer Vision)",
        "Learn Data Structures & Algorithms",
        "Apply for internships/jobs"
    ],
    
    "Data Scientist": [
        "Learn Python & Pandas",
        "Learn Statistics & Mathematics",
        "Learn Machine Learning",
        "Data Visualization (Matplotlib, Seaborn)",
        "Work on real datasets",
        "Build portfolio projects"
    ],
    
    "Software Engineer": [
        "Learn Programming (Java/Python/C++)",
        "Learn Data Structures & Algorithms",
        "Practice coding (LeetCode)",
        "Learn Web Development",
        "Build projects",
        "Apply for jobs"
    ],
    
    "Web Developer": [
        "Learn HTML, CSS, JavaScript",
        "Learn Frontend Framework (React)",
        "Learn Backend (Node.js / Django)",
        "Work on full-stack projects",
        "Deploy websites",
        "Build portfolio"
    ],
    
    "Doctor": [
        "Focus on Biology & Chemistry",
        "Prepare for NEET exam",
        "Complete MBBS",
        "Do internship in hospital",
        "Choose specialization"
    ],
    
    "Teacher": [
        "Choose subject specialization",
        "Complete Graduation",
        "Do B.Ed",
        "Gain teaching experience",
        "Apply in schools/colleges"
    ],
    
    "Marketing Manager": [
        "Learn Digital Marketing",
        "Learn SEO & Social Media",
        "Learn Content Marketing",
        "Use tools (Google Analytics)",
        "Work on campaigns",
        "Gain experience/internships"
    ]
}


import streamlit as st


st.title("AI Career Guidance System")

skill = st.text_input("Enter your skills(First letter upper mandatory)")
interest = st.text_input("Enter your interest(First letter upper mandatory)")
marks = st.slider("Enter your marks", 0, 100)

if st.button("Predict Career"):
    career = predict_career(skill, interest, marks)
    st.write("Recommended Career:", career)
    st.write("Required Skills:", career_roadmap.get(career, []))






