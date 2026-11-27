# House-Price-Prediction-ML
# 🏠 House Price Prediction Using Machine Learning

## 📌 Project Overview
This project focuses on predicting house prices using Machine Learning. It analyzes different house features such as area, number of bedrooms, bathrooms, age of the house, location, and parking availability to estimate the house price.

A **Random Forest Regression** algorithm is used to train the model, and Streamlit is used to build an interactive web application for house price prediction.

## 🎯 Project Objectives
- Analyze house price data using Exploratory Data Analysis (EDA).
- Understand relationships between house features and prices.
- Perform data preprocessing and categorical encoding.
- Train a Machine Learning regression model.
- Evaluate model performance.
- Build an interactive house price prediction application.

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pickle

## 📂 Project Structure

```text
House-Price-Prediction-ML/
│
├── house_price - house_price.csv
├── eda.py
├── train_model.py
├── app.py
├── house_price_model.pkl
└── README.md
```

## 📊 Dataset Information

The dataset contains 180 records and 7 columns.

| Column | Description |
|---|---|
| area_sqft | House area in square feet |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| age_years | Age of the house |
| location | House location |
| parking | Parking availability |
| price_lakhs | House price in lakhs |

## ⚙️ Machine Learning Algorithm

**Random Forest Regressor**

Random Forest Regression is used to predict house prices based on multiple input features.

### Model Workflow
1. Load the dataset.
2. Perform Exploratory Data Analysis.
3. Separate independent and dependent variables.
4. Encode categorical variables using One-Hot Encoding.
5. Split the dataset into training and testing sets.
6. Train the Random Forest Regression model.
7. Evaluate model performance using MAE and R² Score.
8. Save the trained model using Pickle.

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/House-Price-Prediction-ML.git
```

### Step 2: Open Project Folder

```bash
cd House-Price-Prediction-ML
```

### Step 3: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit
```

### Step 4: Perform EDA

```bash
python eda.py
```

### Step 5: Train the Model

```bash
python train_model.py
```

### Step 6: Run Streamlit Application

```bash
streamlit run app.py
```

## 🏡 Application Features

- User-friendly Streamlit interface.
- Enter house area in square feet.
- Select number of bedrooms and bathrooms.
- Enter house age.
- Select house location.
- Choose parking availability.
- Get estimated house prices in lakhs.

## 📈 Model Evaluation

The model is evaluated using:

- Mean Absolute Error (MAE)
- R² Score

Actual evaluation scores are displayed when `train_model.py` runs.

## 💡 Learning Outcomes

- Practical experience with Python and Machine Learning.
- Understanding regression algorithms.
- Data cleaning and exploratory data analysis.
- Feature encoding and model evaluation.
- Building an interactive application using Streamlit.

## 👨‍💻 Author

**Aditya Naik**

GitHub: [My GitHub Profile](https://github.com/adityanaik7388-alt)

---

⭐ If you find this project useful, feel free to star the repository!
