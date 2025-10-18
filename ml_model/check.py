import joblib

# Load model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# List of URLs to test
test_urls = [ 
    "https://www.google.com",
    "https://www.flipkart.com",
    "http://nishitha.org",
    "http://free-vbucks-roblox-fake.ru",  # fake/malicious
    "http://paypal-login-warning.info",  # fake/malicious
]

for url in test_urls:
    features = vectorizer.transform([url])
    prediction = model.predict(features)[0]
    print(f"{url} => {'Malicious' if prediction == 1 else 'Safe'}")
