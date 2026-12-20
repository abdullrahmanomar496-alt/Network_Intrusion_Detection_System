# Network Intrusion Detection System (UNSW-NB15)

A supervised machine learning project that detects network intrusions using the UNSW-NB15 dataset. The project covers both **binary classification** (Normal vs. Attack) and **multi-class classification** (identifying the attack category), then provides a Streamlit interface for testing the trained model on uploaded network-traffic CSV files.

## Project Overview

The project follows an end-to-end machine learning workflow:

1. Data loading and understanding
2. Exploratory Data Analysis (EDA)
3. Data preprocessing
4. Binary classification
5. Multi-class classification
6. Model comparison and evaluation
7. Random Forest hyperparameter tuning
8. Permutation feature importance
9. Model serialization
10. Streamlit application

## Dataset

This project uses the **UNSW-NB15** network intrusion detection dataset.

The notebook uses the official training and testing files:
- `UNSW_NB15_training-set.csv`
- `UNSW_NB15_testing-set.csv`

The CSV files are not included in this repository. Download the dataset separately and place the files in the project directory, or update the file paths in the notebook to match your local dataset location.

The target columns used in the notebook are:
- `label`: binary target (Normal / Attack)
- `attack_cat`: multi-class target (attack category)

The `id`, `label`, and `attack_cat` columns are excluded from the input features when training the multi-class model.

## Machine Learning Models

The notebook explores and evaluates the following models:

### Binary Classification
- Logistic Regression
- Decision Tree Classifier

### Multi-class Classification
- Random Forest Classifier
- Decision Tree Classifier
- Logistic Regression

The multi-class Random Forest is implemented as a Scikit-learn `Pipeline` containing:
- A `ColumnTransformer`
- `OneHotEncoder(handle_unknown="ignore")` for categorical features
- A Random Forest classifier

This keeps preprocessing and prediction together in one saved pipeline and allows the application to process raw feature columns.

## Evaluation

The notebook evaluates models using:
- Accuracy
- Macro F1-score
- Weighted F1-score
- Classification reports
- Confusion matrices

### Recorded comparison highlights

The previously reviewed model comparison showed the following rounded results:

| Model | Accuracy | Additional result |
|---|---:|---|
| Original Random Forest | ~92% | Stronger overall accuracy and weighted F1; selected for deployment |
| Decision Tree | ~89% | Macro F1 around 88% |
| Tuned Random Forest | — | Macro F1 around 72%, lower than the original Random Forest |

The notebook contains the full model-comparison workflow and metric calculations. These figures are rounded highlights, not a replacement for the detailed classification reports and confusion matrices.

The original Random Forest is retained as the final application model because the recorded model comparison showed that hyperparameter tuning did not improve its Macro F1-score. The Grid Search explores 72 parameter combinations using 3-fold cross-validation and Macro F1 as its scoring metric.

Permutation importance is calculated for the Random Forest using a 5,000-row sample from the test features, with Macro F1 as the scoring metric.

> Note: The traffic totals and attack percentages shown in the Streamlit dashboard describe predictions for the uploaded file. They are not model accuracy or ground-truth evaluation metrics.
## Application Screenshots

### 1. Main Interface
The application provides a simple interface for uploading network traffic CSV files.

![Main Interface](screenshots/home.png)

### 2. Uploaded Network Traffic
Users can preview the uploaded network traffic data before reviewing the prediction results.

![Uploaded Data](screenshots/uploaded_data.png)

### 3. Traffic Analysis Dashboard
The dashboard displays total traffic, normal traffic, detected attacks, attack percentage, and the distribution of predicted traffic categories.

![Traffic Analysis Dashboard](screenshots/dashboard.png)

### 4. Prediction Results
Users can review the prediction results, download them as a CSV file, and view the network security status.

![Prediction Results](screenshots/prediction_results.png) 

## Streamlit Application

The application provides:
- CSV file upload
- Input data preview
- Required-feature validation
- Attack-category predictions
- Prediction results table
- Traffic summary metrics
- Attack-category chart
- Downloadable CSV containing predictions

The app loads the saved Random Forest pipeline from `network_ids_model.pkl`.

## Repository Structure

```text
Network_Intrusion_Detection_System/
│
├── app.py
├── Network IDS Project.ipynb
├── network_ids_model.pkl
├── feature_importance.png
├── requirements.txt
├── README.md
├── .gitattributes
└── .gitignore
```

The original dataset CSV files are excluded from Git.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/abdullrahmanomar496-alt/Network_Intrusion_Detection_System.git
cd Network_Intrusion_Detection_System
```

### 2. Download Git LFS files

The trained model is stored using Git Large File Storage (Git LFS).

Install Git LFS if it is not already installed, then run:

```bash
git lfs install
git lfs pull
```

### 3. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
```

On Windows:

```bash
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run app.py
```

Streamlit will provide a local URL to open the application in your browser.

## Requirements

The project dependencies are listed in `requirements.txt`, including:
- Python data processing: pandas, NumPy
- Machine learning: scikit-learn, SciPy, joblib
- Visualization: Matplotlib
- Application: Streamlit

## Important Notes

- The notebook contains the complete model-development workflow.
- The saved `.pkl` file contains the preprocessing and classification pipeline, not only the classifier.
- Uploaded CSV files must contain the feature columns expected by the trained pipeline.
- Dataset files are not stored in this repository.
- The dashboard's prediction distribution should not be interpreted as a substitute for evaluation on labeled test data.

## Author

**Abdullrahman Omar**

GitHub: [abdullrahmanomar496-alt](https://github.com/abdullrahmanomar496-alt)
