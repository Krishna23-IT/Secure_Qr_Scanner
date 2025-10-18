import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Load cleaned and updated data
df = pd.read_csv("data.csv")

# Split into features and target
X = df['url']
y = df['label']

# Vectorize URLs using TF-IDF
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train Logistic Regression Model
model = LogisticRegression()
model.fit(X_vectorized, y)

# Save the trained model and vectorizer
joblib.dump(model, 'model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')

# Test a URL
test_url = ["https://www.amazon.in"]
test_vect = vectorizer.transform(test_url)
pred = model.predict(test_vect)
print(f"Tested on {test_url[0]} -> {'Malicious' if pred[0]==1 else 'Safe'}")
