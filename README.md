
# 🎓 Attendance Predictor (KNN Model)

## 📌 Overview
This project predicts whether a student will fall below the required **75% attendance** if they decide to skip additional classes.  
The model uses a **K-Nearest Neighbors (KNN)** algorithm to analyze attendance patterns and make predictions.

---

## ✨ Features
- 📊 Generates a **synthetic dataset** for training and testing.
- 🤖 Uses **KNN** for classification (Defaulter vs Safe).
- 📝 Accepts **real-time student data input** for prediction.
- 📈 Provides **accuracy score** and **confusion matrix** to evaluate performance.

---

## 🛠 Tech Stack
- **Python 3.x**
- **Pandas** – Data handling  
- **Scikit-learn** – Machine Learning (KNN, Scaling, Train-Test Split, Metrics)  
- **IPython.display** – Display dataset samples (optional for notebooks)

---

## 📂 Dataset
- **Total Students**: `200` (synthetic data generated randomly)
- **Features**:
  - `Total_Classes` – Total number of classes conducted
  - `Attended` – Classes attended by the student
  - `To_Skip` – Classes the student plans to skip
  - `Current_Percent` – Current attendance percentage
  - `Projected_Percent` – Attendance percentage after skipping
- **Label**:
  - `Yes` → Safe (Attendance ≥ 75%)
  - `No` → Defaulter (Attendance < 75%)

---

## 🔍 How It Works
1. **Data Generation** – Creates a dataset with random attendance patterns.  
2. **Preprocessing** – Scales data using `StandardScaler`.  
3. **Model Training** – Trains a KNN classifier (`k=20`).  
4. **Prediction** – Predicts if skipping classes will cause attendance to fall below 75%.  
5. **Evaluation** – Prints Accuracy Score & Confusion Matrix.  

---

## 🚀 Installation & Usage
### **1. Clone Repository**
```bash
git clone https://github.com/<your-username>/attendance-predictor.git
cd attendance-predictor
```

### **2. Install Dependencies**
```bash
pip install pandas scikit-learn
```

### **3. Run Script**
```bash
python attendance_predictor.py
```

### **4. Input New Data**
The script will prompt for:
- Total classes  
- Classes attended  
- Classes to skip  

It will then predict: **Safe** ✅ or **Defaulter** ❌.

---

## 🖥 Example Output
```
Accuracy: 0.85
Confusion Matrix:
[[18  2]
 [ 4 16]]

Enter the total classes: 100
Enter the total classes you have attended: 75
Enter the total classes you want to skip: 5

Prediction: Safe ✅
```

---

## 💡 Future Improvements
- Integrate **real college attendance data**.  
- Build a **web interface** using Flask or Streamlit.  
- Improve dataset generation for **more realistic scenarios**.  
- Optimize `k` using GridSearchCV.  

---

## 👩‍💻 Author
- **Muskan Thakur**  
  [LinkedIn](https://www.linkedin.com/in/muskan-thakur-6a552a328/) | [GitHub](https://github.com/muskan-101)

---
