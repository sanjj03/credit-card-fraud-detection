# 💳 Credit Card Fraud Detection System

This is a Machine Learning-based project to detect fraudulent credit card transactions. The model is trained on real anonymized transaction data and deployed using **Streamlit** for a user-friendly web interface.

## Features

- Real-time prediction of fraudulent transactions  
- Interactive Streamlit app for user input  
- Trained using XGBoost with undersampled, balanced data  
- Evaluated using ROC-AUC, F1-Score, and Confusion Matrix

## Project Structure

credit-card-fraud-detection/  
├── models/                  → Trained ML model (.pkl)  
├── notebook/                → Jupyter notebook for model training  
├── app.py                   → Streamlit web app  
├── requirements.txt         → Python dependencies  
├── .gitignore               → Files ignored by Git  
├── README.md                → Project documentation  

## How to Run This Project

1. Clone the repo:  
   `git clone https://github.com/sanjj03/credit-card-fraud-detection.git`  
   `cd credit-card-fraud-detection`  

2. Install dependencies:  
   `pip install -r requirements.txt`  

3. Launch the Streamlit app:  
   `streamlit run app.py`  

## Note

The dataset (`creditcard.csv`) is too large for GitHub and has been excluded from this repo.  
You can manually download it from Kaggle:  
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud  
Then place the file inside a folder named `data/`.

## Future Improvements

- Add explainability using SHAP or LIME  
- Deploy app to Streamlit Cloud or Hugging Face Spaces  
- Add automatic fraud alert system via email


⭐ *If you found this project useful, consider giving it a star!*
