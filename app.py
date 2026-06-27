import streamlit as st
import joblib

model = joblib.load('Linear_Regression_model.pkl')

st.title('Student Marks Prediction')
st.write('predict marks based on study hours')

study_hours = st.number_input('Enter study hours:', min_value=0.0, max_value=5.0, value=1.0, step=0.1)

if st.button("Predict"):
    predicted = model.predict([[study_hours]])
    st.success(f'Predicted Marks: {predicted[0][0]:.2f}')