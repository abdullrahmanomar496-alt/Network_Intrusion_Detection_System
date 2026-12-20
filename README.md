Network Intrusion Detection System (NIDS)

Project Overview

This project is a Machine Learning-based Network Intrusion Detection System (NIDS) designed to classify network traffic and identify potential cyberattacks using the UNSW-NB15 dataset.

The system uses supervised machine learning models to classify network traffic into different attack categories.

Project Objectives

- Detect normal and malicious network traffic.
- Classify different types of network attacks.
- Compare multiple machine learning models.
- Evaluate model performance using classification metrics.
- Build an interactive web application using Streamlit.

Dataset

UNSW-NB15 Dataset

The dataset contains network traffic records with numerical and categorical features.

Machine Learning Models

- Logistic Regression
- Decision Tree
- Random Forest
- Tuned Random Forest

Evaluation Metrics

- Accuracy
- Precision
- Recall
- Macro F1-score
- Weighted F1-score
- Confusion Matrix

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

Deployment

The project includes a Streamlit application that allows users to:

- Upload network traffic CSV files.
- Generate attack category predictions.
- View traffic analysis statistics.
- Visualize predicted attack categories.
- Download prediction results.

Project Structure

Network-Intrusion-Detection/
│
├── app.py
├── network_ids_model.pkl
├── requirements.txt
├── README.md
└── .gitignore

Disclaimer

This project is an educational machine learning project. Predictions should not be treated as confirmation of an actual security incident.