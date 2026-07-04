#Project 2: Training the model and
#predicting the output.


# Import the breast cancer dataset from scikit-learn.

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


# Load the breast cancer dataset
cancer_data = load_breast_cancer()


# Store the input features
features = cancer_data.data

# Store the target labels
labels = cancer_data.target


# Divide the dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    features,
    labels,
    test_size=0.2,
    random_state=42
)


# Create the Decision Tree model
classifier = DecisionTreeClassifier(random_state=42)


# Train the model using training data
classifier.fit(X_train, y_train)


# Predict the labels of the testing data
predicted_labels = classifier.predict(X_test)


# Calculate the model accuracy
accuracy = accuracy_score(y_test, predicted_labels)


# Display the results
print("Breast Cancer Classification")

print("\nPredicted Labels:")
print(predicted_labels)

print("\nActual Labels:")
print(y_test)

print("\nModel Accuracy:")
print(round(accuracy * 100, 2), "%")


# Display what each label means
print("\nLabel Meaning:")
print("0 = Malignant (Cancerous)")
print("1 = Benign (Non-Cancerous)")