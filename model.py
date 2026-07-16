# Import required libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
from sklearn.metrics import confusion_matrix, classification_report

# Read the dataset
data = pd.read_csv("placement.csv")

# Display first 5 rows
print(data.head())

# Number of rows and columns
print("\nShape of Dataset:")
print(data.shape)

# Information about the dataset
print("\nDataset Information:")
print(data.info())

# Statistical Summary
print("\nStatistical Summary:")
print(data.describe())

# Check for missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Select input features (X)
X = data.drop(columns=["Student_ID", "IQ", "Placement"])

# Select target variable (y)
y = data["Placement"]

print("\nFeatures (First 5 Rows):")
print(X.head())

print("\nTarget (First 5 Rows):")
print(y.head())

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

# Create the Logistic Regression model
model = LogisticRegression(max_iter=1000)

# Train the model
model.fit(X_train, y_train)

print("\nModel trained successfully!")

# Make predictions on the test data
y_pred = model.predict(X_test)

print("\nPredictions:")
print(y_pred[:10])  # Display first 10 predictions

# Calculate model accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save the trained model
joblib.dump(model, "model.pkl")

print("\nModel saved as model.pkl")