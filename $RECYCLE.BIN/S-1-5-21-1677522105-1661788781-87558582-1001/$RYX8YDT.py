import streamlit as st
import pandas as pd
import time
tabl=pd.DataFrame({"Column 1": [1,2,3,4,5,6,7],"Column 2":[11,12,13,14,15,16,17]})

st.set_page_config(page_title="My Webpage" , page_icon=":tada",layout="wide")
st.subheader("Hi,I am Ritika:wave:")
st.title("A girl from air")
st.metric(label="wind speed",value="120ms⁻¹",delta="1.4ms⁻¹")
st.table(tabl)
st.dataframe(tabl)
state=st.checkbox("checkbox",value=True)
if state:
    st.write("hi")
else:
    pass
image=st.file_uploader("please upload an image",type=["png","jpg"],accept_multiple_files=True)
if image is not None:
   # st.image(image)
    #val=st.slider("this is a slider",min_value=50,max_value=150,value=70)
    val=st.text_input("enter your course title",max_chars=60)
    print(val)
    qr=st.date_input("enter your registration date")
    print(qr)
    jr=st.time_input("set timer")
    print(jr)
    bar=st.progress(0)
    for i in range(10):
        bar.progress((i+1)*10)
        time.sleep(1)