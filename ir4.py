import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# Load the dataset
url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
messages = pd.read_csv(url, sep='\t', header=None, names=['label', 'message'])

# Display the first few records
print(messages.head())

# Check the distribution of the classes
print(messages['label'].value_counts())
# Convert labels to binary values
messages['label'] = messages['label'].map({'ham': 0, 'spam': 1})

# Split the data into features and labels
X = messages['message']
y = messages['label']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Vectorize the text data using CountVectorizer
vectorizer = CountVectorizer()
X_train_counts = vectorizer.fit_transform(X_train)
X_test_counts = vectorizer.transform(X_test)
# Initialize the KNN classifier
knn = KNeighborsClassifier(n_neighbors=5)

# Train the classifier
knn.fit(X_train_counts, y_train)

# Predict on the test data
y_pred = knn.predict(X_test_counts)
# Calculate the accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f'Accuracy: {accuracy:.4f}')

# Generate the classification report
print('\nClassification Report:')
print(classification_report(y_test, y_pred))

# Generate the confusion matrix
print('\nConfusion Matrix:')
print(confusion_matrix(y_test, y_pred))