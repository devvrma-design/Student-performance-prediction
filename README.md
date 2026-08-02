# 🎓 Student Performance Prediction System

A Machine Learning-based web application that predicts a student's final academic performance using Linear Regression. The application provides an intuitive interface where users can enter student-related information and instantly receive a predicted final score.

---

## 📖 Overview

Educational institutions often need to analyze student performance to identify students who may require additional support. This project uses a Machine Learning model trained on student performance data to estimate a student's final marks based on selected academic factors.

The project combines Machine Learning with a Flask web application to provide real-time predictions through an easy-to-use interface.

---

## 🚀 Features

- 📊 Predict student final marks
- 🤖 Machine Learning model using Linear Regression
- 🌐 Flask-based web application
- 🎨 Clean and responsive user interface
- ⚡ Instant prediction results
- 📈 Model trained using real student dataset
- 📝 Easy to understand project structure
- 🔧 Simple deployment and execution

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

### Backend
- Flask

### Frontend
- HTML5
- CSS3

### Version Control
- Git
- GitHub

---

## 📂 Project Structure

```
Student-Performance-Prediction
│
├── app.py
├── train_model.py
├── student_data.csv
├── model.pkl
├── requirements.txt
│
├── templates
│   └── index.html
│
├── static
│   └── style.css
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/devvma-design/Student-Performance-Prediction.git
```

### 2. Navigate to Project Folder

```bash
cd Student-Performance-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the Model

```bash
python train_model.py
```

### 5. Run the Flask Application

```bash
python app.py
```

### 6. Open in Browser

```
http://127.0.0.1:5000
```

---

## 📥 Input Parameters

The application accepts the following student details:

| Feature | Description |
|----------|-------------|
| Study Time | Weekly study hours |
| Failures | Number of previous failures |
| Absences | Number of absences |

---

## 📤 Output

The application predicts:

- 🎯 Estimated Final Marks of the Student

Example:

```
Study Time : 5
Failures   : 0
Absences   : 2

Predicted Marks : 11.07
```

---

## 🤖 Machine Learning Workflow

1. Load Dataset
2. Data Preprocessing
3. Feature Selection
4. Train-Test Split
5. Linear Regression Model Training
6. Model Evaluation
7. Save Model using Pickle
8. Deploy using Flask

---

## 📈 Model Performance

- Algorithm Used: **Linear Regression**
- Dataset: Student Performance Dataset
- Accuracy: **3.07%** *(Current implementation)*

> This project is primarily intended to demonstrate the integration of Machine Learning with a Flask web application.

---

## 📸 Application Preview

### Home Page

*(Add a screenshot here)*

```
screenshots/home.png
```

### Prediction Result

*(Add another screenshot here)*

```
screenshots/result.png
```

---

## 🔮 Future Improvements

- Add more prediction features
- Improve model accuracy using advanced algorithms
- Deploy on Render or Railway
- Add user authentication
- Store prediction history
- Improve UI with Bootstrap
- Data visualization dashboard

---

## 📚 Libraries Used

- Flask
- Pandas
- NumPy
- Scikit-learn
- Pickle

---

## 💡 Learning Outcomes

This project helped in understanding:

- Machine Learning workflow
- Data preprocessing
- Linear Regression
- Model serialization using Pickle
- Flask routing
- HTML form handling
- Web deployment basics
- Git and GitHub version control

---

## 👨‍💻 Author

**Devyansh Verma**

B.Tech Computer Science Engineering Student

Python • Machine Learning • Flask • Data Analytics

GitHub:
https://github.com/devvma-design

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

---

## 📄 License

This project is developed for educational and learning purposes.
