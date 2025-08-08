import streamlit as st
import requests
st.title("Heart disease prediction")
disease=st.selectbox("Select Disease"
                     ,["Heart","diabetes"])
if disease=="Heart":
    age=st.slider("Age",20,80)
    sex=st.selectbox("sex",[0,1])
    cp=st.selectbox("Chest pain type",[0,1,2,3])
    trestbps=st.slider("Resting BP",90,200)
    chol=st.slider("Cholesterol",100,400)
    fbs=st.selectbox("Fasting Blood sugar>120",[0,1])
    restecg=st.selectbox("Rest Ecg",[0,1,2])
    thalach=st.slider("Max heart Rate",70,200)
    exang=st.selectbox("Exercise Induced Angina",[0,1])
    oldpeak=st.slider("oldpeak",0.6,6.0)
    slope=st.selectbox("slope",[0,1,2])
    ca=st.selectbox("CA",[0,1,2,3,4])
    thal=st.selectbox("Thal",[0,1,2])
    features=[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang
              ,oldpeak,slope,ca,thal]
    endpoint="https://disease-pred-backend-1-iieu.onrender.com/heart_pred"

    


if st.button("predict"):
    response=requests.post(endpoint,json=features)
    if response.status_code==200:
        risk=response.json()['risk_score']
        st.success(f"Risk score:{risk:.2f}")
    else:
        st.error(f"Error:{response.text}")