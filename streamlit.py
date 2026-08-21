import streamlit as st
import pandas as pd
import numpy as nd
import matplotlib.pyplot as plt
import plotly.express as px
import requests
st.title("Hello,Streamlit")
st.write("this is my 1st streamlit:streamlit:")
st.text("lets get started")

name = st.text_input("Enter your Name:")

if st.button("Greets!"):
    st.success(f"Hello {name} ")

df = pd.DataFrame(nd.random.randn(10,2), columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

st.video("https://youtu.be/8kDdprqNYGU?si=qYVwuog2D3IIcqZ0")
st.image(r"c:\Users\janvi\Downloads\2097542.jpg")

upload_file = st.file_uploader("upload a csv." ,type = "csv")
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

st.sidebar.title("Navigator")
st.sidebar.subheader("about")

st.number_input("Enter your marks",min_value=0,max_value=100)
st.slider("choose your rating",0,10)
st.text_area("Enter 300s word essay:")
st.markdown("I am **Bold**,i am *italic*,i am 'coder', [YCCE](https://ycce.edu/)")

st.code("for i in range(5): print(i)",language="python")

st.selectbox("select your Grade",["A","B","C"])
st.multiselect("select your food",["Chocolate","Sweet","Juice","shake"])

st.checkbox("Agree to T&C")

option = st.radio("select your choice",["Aa","Bb","Cc"],index=0)

if option == "Aa":
    st.write("1 day holiday alloted")
if option == "Bb":
    st.write("2 day holiday alloted")
if option == "Cc":
    st.write("fail no holiday alloted")

with st.form("login form"):
    username = st.text_input("Enter your username here")
    password = st.text_input("Enter your password here")
    submitted = st.form_submit_button("Log in")
if submitted:
    st.success(f"welcome{username}!")

import matplotlib.pyplot as plt
fig,ax = plt.subplots()
ax.plot([1,2,3],[1,4,9])
st.pyplot(fig)

df = px.data.iris()
fig = px.scatter(df,x="sepal_width",y="sepal_length",color="species")
st.plotly_chart(fig)