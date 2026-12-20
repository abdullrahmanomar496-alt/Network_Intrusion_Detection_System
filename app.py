import streamlit as st
import pandas as pd
import joblib 
model = joblib.load("network_ids_model.pkl")
st.title("Network Instraction Detection System")
st.write("Upolad network traffic data to detect potential attacks")
uploaded_file = st.file_uploader("Upolad network traffic data", type=["csv"])
if uploaded_file is not None:
    input_data = pd.read_csv(uploaded_file)
    st.subheader("Uploaded Data")
    st.dataframe(input_data.head())
    expacted_columns = model.feature_names_in_
    missing_columns = [col for col in expacted_columns if col not in input_data.columns]
    if missing_columns:
        st.error(f"Missing columns: {missing_columns}")
    else:
        input_data = input_data[expacted_columns]
        predictions = model.predict(input_data)
        st.header("Predictions results")
        results = input_data.copy()
        results["Prediction Attack Catagory"] = predictions
        st.dataframe(results)
        st.subheader("Traffic Analysis Dashboard")
        prediction_counts = pd.Series(predictions).value_counts()
        total_traffic = len(predictions)
        normal_traffic = prediction_counts.get("Normal", 0)
        attack_traffic = total_traffic - normal_traffic
        attack_percentage = (attack_traffic / total_traffic) * 100
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Traffic", total_traffic)
        col2.metric("Normal Traffic", normal_traffic)
        col3.metric("Detected Attacks", attack_traffic)
        st.metric("Attack Percentage", f"{attack_percentage:.2f}%")
        st.subheader("Attack Categories Distribution")
        st.bar_chart(prediction_counts)
        csv = results.to_csv(index=False).encode('utf-8')
        st.download_button(
        label="Download Prediction Results",
        data=csv,
        file_name="network_ids_predictions.csv",
        mime="text/csv"
    )
        st.subheader("Network Security Status")

    if attack_traffic > 0:
        st.warning(
            f"Warning! {attack_traffic} network records "
            "were classified as potential attacks."
        )
    else:
        st.success("No potential attacks detected.")