import streamlit as st
import numpy as np
import pickle
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title='Student Marks Predictor',page_icon = "✏️", layout = 'centered')

st.title(" 👩‍💻👨‍💻 Student Marks Predictor")
st.write("Enter the Number of Hours Studient ⌚️(1-10) and **Click Predict** to See the Predicted Marks")

# Load the Model
def load_model(model):                 # model = slr.pkl
    with open(model,"rb") as f:
        slr = pickle.load(f)
    return slr

try:
    model = load_model("slr.pkl")
except Exception as e:
    st.error("Your Pickle is not Found")
    st.exception("Failed to Load Nodel : ",e)
    st.stop()

hours = st.number_input("Hours Studied",
                         min_value=1.0,
                         max_value= 10.0,
                         value = 4.0,
                         step=0.1,
                         format="%.1f"
)

if st.button("Predict"):
    try:
        x = np.array([[hours]])
        predictions = model.predict(x)
        predictions = predictions[0]
        st.success(f"✅Predicted Marks : {predictions:.1f}")
        st.write("⛔️ Note: This is ML Model Prediction. **Result May Vary**")
    except Exception as e:
        st.error(f"Prediction Failed : {e}")