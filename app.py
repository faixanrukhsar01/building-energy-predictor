
import streamlit as st
import joblib
import numpy as np

model = joblib.load("building_energy_predictor.pkl")

st.title("🏢 Building Energy Consumption Predictor")

st.write("Enter Building Parameters")

relative_compactness = st.number_input(
    "Relative Compactness",
    value=0.85
)

surface_area = st.number_input(
    "Surface Area",
    value=600.0
)

wall_area = st.number_input(
    "Wall Area",
    value=320.0
)

roof_area = st.number_input(
    "Roof Area",
    value=120.0
)

overall_height = st.number_input(
    "Overall Height",
    value=7.0
)

orientation = st.selectbox(
    "Orientation",
    [2, 3, 4, 5]
)

glazing_area = st.number_input(
    "Glazing Area",
    value=0.25
)

glazing_distribution = st.selectbox(
    "Glazing Area Distribution",
    [0, 1, 2, 3, 4, 5]
)

if st.button("Predict"):

    data = np.array([[
        relative_compactness,
        surface_area,
        wall_area,
        roof_area,
        overall_height,
        orientation,
        glazing_area,
        glazing_distribution
    ]])

    prediction = model.predict(data)

    heating_load = prediction[0][0]
    cooling_load = prediction[0][1]

    st.success(
        f"Heating Load: {heating_load:.2f}"
    )

    st.success(
        f"Cooling Load: {cooling_load:.2f}"
    )
