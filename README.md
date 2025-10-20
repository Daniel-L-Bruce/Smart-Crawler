# Malicious URL Classifier

This project builds a machine learning model to detect malicious URLs using TF-IDF vectorization and a PyTorch-based neural network. It helps identify phishing, defacement, and malware links with high confidence and scores them on a malicious score. This could be useful for security, browser extensions, or automated crawlers. Please see other files for more specific implementation details.
Thank you for visiting my project!!

---

## Features

- Binary classification: Distinguishes between benign and malicious URLs
- TF-IDF vectorization: Converts URLs into meaningful token-weighted features
- Feedforward neural network: Trained using PyTorch with dropout and weight decay for regularization
- Softmax scoring: Outputs a confidence score for maliciousness
- Modular design: Easily extendable for multi-class classification or integration into larger systems

---

## Dataset Information

This project uses the Malicious URLs Dataset by Himadri07 on Kaggle.

The model is trained on a labeled dataset of ~24,500 URLs, each tagged as:
- `benign`
- `phishing`
- `defacement`
- `malware`

For binary classification, all non-benign types are grouped as `malicious`.

**Labeling logic**:
```python
dataFrame["label"] = dataFrame["type"].apply(lambda x: 0 if x == "benign" else 1)
