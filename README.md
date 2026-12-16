# 🌱 Smart Farmer AI – Machine Learning Based Agriculture Recommendation System

## 📌 Project Overview

Smart Farmer AI is a machine learning-based agriculture support system designed to help farmers make better farming decisions using data.

The application provides four major features:
1. **Crop Recommendation:** Recommends suitable crops based on soil nutrients and environmental conditions.
2. **Crop Yield Prediction:** Predicts expected crop yield using agricultural data.
3. **Crop Price Prediction:** Estimates crop market prices using historical market information.
4. **Fertilizer Recommendation:** Suggests suitable fertilizers based on soil and crop conditions.

The project uses machine learning models integrated into an interactive Streamlit web application.

## 🎯 Project Objective

To apply machine learning techniques to agricultural data and build a simple decision-support application for farmers.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Joblib
- Jupyter Notebook



## 🤖 Machine Learning Modules

### 1. Crop Recommendation
- **Algorithm:** Random Forest Classifier
- **Input Features:** Nitrogen (N), Phosphorus (P), Potassium (K), Temperature, Humidity, pH, Rainfall
- **Target:** Crop
- **Purpose:** Recommends a suitable crop based on soil and weather conditions.

### 2. Crop Yield Prediction
- **Algorithm:** Random Forest Regressor
- **Input Features:** State, District, Crop, Season, Year, Area, Rainfall, Fertilizer, Pesticide
- **Target:** Yield
- **Performance:**
  - MAE: 0.68
  - MSE: 3.61
  - R² Score: 98.51%

### 3. Crop Price Prediction
- **Algorithm:** Random Forest Regressor
- **Input Features:** State, District, Market, Commodity, Variety, Arrival Date, Season, Total Quantity
- **Target:** Market Price
- **Performance:**
  - MAE: 395.86
  - MSE: 670446.91
  - R² Score: 97.67%

### 4. Fertilizer Recommendation
- **Algorithm:** Random Forest Classifier
- **Input Features:** Temperature, Humidity, Moisture, Soil Type, Crop Type, Nitrogen, Phosphorus, Potassium
- **Target:** Fertilizer Name
- **Performance:**
  - Accuracy: 80.35%

## 📊 Model Evaluation Summary

| Module | Algorithm | Evaluation |
|---|---|---|
| Crop Recommendation | Random Forest Classifier | Not recorded |
| Crop Yield Prediction | Random Forest Regressor | R²: 98.51% |
| Crop Price Prediction | Random Forest Regressor | R²: 97.67% |
| Fertilizer Recommendation | Random Forest Classifier | Accuracy: 80.35% |

*Note: Evaluation results are based on the test datasets. Crop recommendation performance has not yet been recorded.*




## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Uday7036/Smart-Farmer-AI.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Farmer-AI
```

### 3. Install Required Libraries

```bash
pip install pandas numpy scikit-learn streamlit joblib scipy matplotlib
```

### 4. Run the Streamlit Application

```bash
cd streamlit_app
streamlit run app.py
```

The application will open in your web browser.

## 📁 Project Structure

```text
Smart-Farmer-AI/
│
├── dataset/
│   ├── crop_price.csv
│   ├── crop_recommendation.csv
│   ├── crop_yield.csv
│   └── fertilizer_recommendation.csv
│
├── models/
│   ├── crop_price_model.pkl
│   ├── crop_price_encoder.pkl
│   ├── crop_recommendation_model.pkl
│   ├── crop_yield_model.pkl
│   ├── crop_yield_encoder.pkl
│   ├── fertilizer_model.pkl
│   └── fertilizer_encoder.pkl
│
├── streamlit_app/
│   └── app.py
│
├── .gitattributes
├── .gitignore
└── README.md
```


## 🚀 Future Improvements

- Improve model accuracy using additional agricultural datasets.
- Add real-time weather information.
- Provide multilingual support for farmers.
- Deploy the application online for easier access.
- Add more crops and regional agricultural recommendations.

## 📝 Conclusion

Smart Farmer AI demonstrates how machine learning can be applied to agriculture. It combines crop recommendation, crop yield prediction, crop price prediction, and fertilizer recommendation in one interactive Streamlit application.

This project helped me gain practical experience in data preprocessing, exploratory data analysis, machine learning model development, model evaluation, and application integration.

## 👨‍💻 Developer

**Uday Kiran**

Aspiring Data Scientist | MCA Graduate

📍 Bengaluru, Karnataka, India

## 🔗 Project Repository

GitHub: https://github.com/Uday7036/Smart-Farmer-AI

---

⭐ If you find this project useful, consider giving the repository a star!