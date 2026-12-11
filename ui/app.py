import streamlit as st
import os
import joblib
import tensorflow as tf
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="CropAdvisor",
    page_icon="🌱",
    layout="wide"
)


@st.cache_resource
def load_assets():
    current_dir = os.path.dirname((os.path.abspath(__file__)))
    model_path = os.path.join(current_dir, '..', 'model', 'model.keras')
    scaler_path = os.path.join(current_dir, '..', 'model', 'scaler.pkl')
    encoder_path = os.path.join(current_dir, '..', 'model', 'encoder.pkl')
    if not os.path.exists(model_path):
        st.error(f"Model file not found at {model_path}")
        st.stop()
    if not os.path.exists(scaler_path):
        st.error(f"Scaler file not found at {scaler_path}")
        st.stop()
    if not os.path.exists(encoder_path):
        st.error(f"Encoder file not found at {encoder_path}")
        st.stop()
    model = tf.keras.models.load_model(model_path)
    scaler = joblib.load(scaler_path)
    encoder = joblib.load(encoder_path)
    return model, scaler, encoder


model, scaler, encoder = load_assets()

st.title(
    "CropAdvisor 🌱",
    text_alignment="center"
)
st.subheader(
    "Machine Learning Web Application for Recommending Suitable Crops Based on Conditions",
    text_alignment="center"
)
left_space, central_container, right_space = st.columns([1, 2, 1])
with central_container:
    with st.container(border=True):
        left_div, space, right_div = st.columns([2, 1, 2])
        with left_div:
            N = st.number_input("Nitrogen(N) ratio", min_value=0, max_value=200, value=90, step=1)
            P = st.number_input("Phosphorus(P) ratio", min_value=0, max_value=200, value=42, step=1)
            K = st.number_input("Potassium(K) ratio", min_value=0, max_value=250, value=43, step=1)
            ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5, step=0.1)
        with right_div:
            temperature = st.number_input("Temperature(C)", min_value=10.0, max_value=60.0, value=21.0, step=0.5)
            humidity = st.number_input("Relative Humidity(%)", min_value=0.0, max_value=100.0, value=82.0, step=0.5)
            rainfall = st.number_input("Rainfall(mm)", min_value=0.0, max_value=500.0, value=202.0, step=1.0)
        button_left, button_container, button_right = st.columns([1, 2, 1])
        with button_container:
            if st.button("Recommend Crop", type="secondary", width="stretch", shortcut="Enter"):
                input_data = pd.DataFrame(
                    {
                        "N": [N],
                        "P": [P],
                        "K": [K],
                        "temperature": [temperature],
                        "humidity": [humidity],
                        "ph": [ph],
                        "rainfall": [rainfall]
                    }
                )
                input_data['P'] = np.log1p(input_data['P'])
                input_data['K'] = np.log1p(input_data['K'])
                input_data['humidity'] = input_data['humidity'] ** 3
                input_data['rainfall'] = np.sqrt(input_data['rainfall'])
                input_scaled = scaler.transform(input_data)
                probs = model.predict(input_scaled)[0]
                top_3_crops = np.argsort(probs)[::-1][0:3]
                top_1 = encoder.inverse_transform([top_3_crops[0]])
                top_2 = encoder.inverse_transform([top_3_crops[1]])
                top_3 = encoder.inverse_transform([top_3_crops[2]])
                st.success(
                    f"Recommended Crop: {str.title(top_1[0])}. Confidence level: {probs[top_3_crops[0]] * 100:.2f}%"
                )
                st.subheader("Top 3 Suitable Crops")
                crops = pd.DataFrame(
                    {
                        "Crop": [top_1[0], top_2[0], top_3[0]],
                        "Confidence": [probs[top_3_crops[0]] * 100, probs[top_3_crops[1]] * 100,
                                       probs[top_3_crops[2]] * 100]
                    }
                )
                crops['Crop']=crops['Crop'].astype(str).str.title()
                st.dataframe(
                    crops,
                    hide_index=True,
                    use_container_width=True
                )
    st.warning(
        "**Disclaimer** CropAdvisor is powered by machine learning and can make mistakes while recommending crops. Please use the results for informational purposes only and consult a local agricultural expert before sowing."
    )
