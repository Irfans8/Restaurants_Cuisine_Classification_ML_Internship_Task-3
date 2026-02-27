Cuisine Classification Model
📌 Project Overview
This project is the final component of my Machine Learning Internship at Cognifyz Technologies. The objective of Task 3 is to develop a predictive model that can accurately classify a restaurant's primary cuisine based on various features like cost, ratings, and service availability.

🎯 Objective
To build and evaluate a multi-class classification model that understands the relationship between restaurant attributes (price, location, popularity) and the type of cuisine served.

🛠️ Key Steps & Features
Target Extraction: Since restaurants often list multiple cuisines, the model was trained to identify the Primary Cuisine (the first entry in the list).

Data Preprocessing: * Handled missing values in the dataset.

Applied Label Encoding to transform text-based cuisine names into numerical formats.

Encoded categorical features like "Has Online Delivery" and "Has Table Booking."

Model Selection: Implemented a Random Forest Classifier, an ensemble learning method known for its high accuracy and ability to handle complex datasets.

Evaluation Metrics: Measured performance using Accuracy Score, Precision, Recall, and F1-Score.

💻 Technologies Used
Language: Python

Libraries: * Scikit-learn: For model building, data splitting, and performance evaluation.

Pandas: For data manipulation and feature engineering.

📂 Dataset
The model analyzes several key features from the Dataset .csv:

Average Cost for two

Price range

Aggregate rating

Votes

Has Online delivery / Table booking

🚀 How to Run the Project
Ensure you have the dataset file (Dataset .csv) in your project folder.

Install the necessary dependencies:

Bash
pip install pandas scikit-learn
Run the classification script:

Bash
python task3_cuisine_classification.py
📊 Performance Results
The model achieved a significant Accuracy Score (dependent on the specific run, typically around 70-80% for primary cuisine prediction), demonstrating its ability to find patterns between pricing/rating and the style of food offered.

🤝 Acknowledgements
Special thanks to Cognifyz Technologies for the mentorship and for providing the industry-standard tasks required to complete this internship.

Author: Mohammad Irfan

Role: Machine Learning Intern

Company: Cognifyz Technologies