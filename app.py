import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Network Intrusion Detection System",
    page_icon="🛡️",
    layout="wide"
)

@st.cache_resource
def load_model():
    return joblib.load("network_ids_model.pkl")

try:
    model = load_model()
except Exception as error:
    st.error(f"Unable to load the trained model: {error}")
    st.stop()

st.title("🛡️ Network Intrusion Detection System")

st.write(
    "Upload network traffic data to identify potential "
    "intrusions using the trained machine learning model."
)

uploaded_file = st.file_uploader(
    "Upload network traffic CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        input_data = pd.read_csv(uploaded_file)

        if input_data.empty:
            st.warning("The uploaded file contains no records.")
            st.stop()

        st.subheader("Uploaded Data")
        st.dataframe(input_data.head())

        expected_columns = list(model.feature_names_in_)

        missing_columns = [
            col for col in expected_columns
            if col not in input_data.columns
        ]

        if missing_columns:
            st.error(f"Missing required columns: {missing_columns}")
            st.stop()

        input_data = input_data[expected_columns]

        predictions = model.predict(input_data)

        results = input_data.copy()
        results["Predicted Attack Category"] = predictions

        st.subheader("Prediction Results")
        st.dataframe(results)

        prediction_counts = pd.Series(predictions).value_counts()

        total_traffic = len(predictions)
        normal_traffic = prediction_counts.get("Normal", 0)
        attack_traffic = total_traffic - normal_traffic

        attack_percentage = (
            attack_traffic / total_traffic
        ) * 100

        st.subheader("Traffic Analysis Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Traffic", total_traffic)
        col2.metric("Normal Traffic", normal_traffic)
        col3.metric("Detected Attacks", attack_traffic)

        st.metric(
            "Attack Percentage",
            f"{attack_percentage:.2f}%"
        )

        st.subheader("Attack Categories Distribution")
        st.bar_chart(prediction_counts)

        csv = results.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Prediction Results",
            data=csv,
            file_name="network_ids_predictions.csv",
            mime="text/csv"
        )

        st.subheader("Network Security Status")

        if attack_traffic > 0:
            st.warning(
                f"{attack_traffic} records were classified "
                "as potential attacks."
            )
        else:
            st.success("No potential attacks detected.")

        st.caption(
            "Predictions are model outputs and should not be "
            "treated as confirmation of an actual security incident."
        )

    except Exception as error:
        st.error(f"An error occurred while processing the file: {error}")