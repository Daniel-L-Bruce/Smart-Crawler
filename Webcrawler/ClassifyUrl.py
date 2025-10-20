import torch
import torch.nn as nn
import joblib
import numpy as np

# Normalize URL to ensure proper interaction with the model
def normalize(url):
    if not url.startswith("http"):
        return "https://www." + url.lstrip("/")
    return url

# Load the vectorizer TF-IDF model
vectorizer = joblib.load("tfidf_vectorizer.pkl")
svd = joblib.load("svd_512.pkl")   # the SVD you saved after training

# Define the same URLClassifier model as in UrlClassifierModelTrainer.py
class URLClassifier(nn.Module):
    def __init__(self, input_size):
        super(URLClassifier, self).__init__()
        self.model = nn.Sequential(
            # A series of linear layers with ReLU activations in between
            nn.Linear(input_size, 128),
            # Call relu activation function to introduce non-linearity
            nn.ReLU(),
            nn.Dropout(0.3),
            # Reduce to 64 neurons
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Dropout(0.3),
            # Final output layer with 2 neurons for binary classification
            nn.Linear(64, 2)
        )

    def forward(self, x):
        return self.model(x)
    

# Load in the url classifier model and its weights
input_size = getattr(svd, "n_components", 512)
model = URLClassifier(input_size)
model.load_state_dict(torch.load("url_classifier_model.pth"))
model.eval()

# Define the classification function
def classify_url(url: str) -> float:
    # Normalize the URL
    url = normalize(url)
    # Vectorize the URL from a matrix to a sparse array then to a tensor
    vector = vectorizer.transform([url]).toarray()
    svd_vec = svd.transform(vector) 


    tensor_input = torch.FloatTensor(svd_vec)

    # Run inference without tracking gradients
    with torch.no_grad():
        outputs = model(tensor_input)
        probs = torch.softmax(outputs, dim=1)
        malicious_score = probs[0][1].item()  # Confidence for class 1 (malicious)

    return malicious_score
