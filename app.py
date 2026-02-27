import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load data
df = pd.read_csv('Dataset .csv')

# 2. Preprocessing
df['Cuisines'] = df['Cuisines'].fillna('Other')

# We'll predict the 'Primary Cuisine' (the first one listed)
df['Primary_Cuisine'] = df['Cuisines'].apply(lambda x: x.split(',')[0])

# Encode the target labels (Cuisines) into numbers
le = LabelEncoder()
df['Cuisine_Label'] = le.fit_transform(df['Primary_Cuisine'])

# Encode binary features (Yes/No to 1/0)
df['Has Table booking'] = df['Has Table booking'].map({'Yes': 1, 'No': 0})
df['Has Online delivery'] = df['Has Online delivery'].map({'Yes': 1, 'No': 0})

# 3. Define Features (X) and Target (y)
# We use numeric features to predict the cuisine type
features = ['Average Cost for two', 'Price range', 'Aggregate rating', 'Votes', 'Has Table booking', 'Has Online delivery']
X = df[features]
y = df['Cuisine_Label']

# 4. Split data (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Select & Train a Classification Model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# 6. Evaluate the Model
y_pred = clf.predict(X_test)

print("--- Task 3: Cuisine Classification Results ---")
print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
print("\nClassification Report (Sample):")
# We only show the first few classes in the report because there are many cuisines
print(classification_report(y_test, y_pred, target_names=le.classes_[:10], labels=range(10)))