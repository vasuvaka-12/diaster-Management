import csv
import pickle
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

def clean_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def train():
    csv_path = os.path.join(os.path.dirname(__file__), 'disaster_messages.csv')
    
    messages = []
    priorities = []
    types = []
    responses = {} # mapping from (type, priority) to suggested_response
    
    print(f"Loading dataset from: {csv_path}")
    with open(csv_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            clean_msg = clean_text(row['message'])
            messages.append(clean_msg)
            priorities.append(row['priority'])
            types.append(row['disaster_type'])
            # Save mapping for response lookups
            responses[(row['disaster_type'], row['priority'])] = row['suggested_response']
            
    print(f"Loaded {len(messages)} samples.")
    
    # Text Vectorization
    vectorizer = TfidfVectorizer(max_features=1000, ngram_range=(1, 2))
    X = vectorizer.fit_transform(messages)
    
    # 1. Train Priority Model
    X_train_p, X_test_p, y_train_p, y_test_p = train_test_split(
        X, priorities, test_size=0.2, random_state=42
    )
    
    model_priority = LogisticRegression(class_weight='balanced', C=1.0)
    model_priority.fit(X_train_p, y_train_p)
    
    y_pred_p = model_priority.predict(X_test_p)
    print("\n=== Priority Classification Report ===")
    print(f"Accuracy: {accuracy_score(y_test_p, y_pred_p):.4f}")
    print(classification_report(y_test_p, y_pred_p))
    
    # 2. Train Disaster Type Model
    X_train_t, X_test_t, y_train_t, y_test_t = train_test_split(
        X, types, test_size=0.2, random_state=42
    )
    
    model_type = LogisticRegression(class_weight='balanced', C=1.0)
    model_type.fit(X_train_t, y_train_t)
    
    y_pred_t = model_type.predict(X_test_t)
    print("\n=== Disaster Type Classification Report ===")
    print(f"Accuracy: {accuracy_score(y_test_t, y_pred_t):.4f}")
    print(classification_report(y_test_t, y_pred_t))
    
    # Save the trained models and vectorizer
    model_priority_path = os.path.join(os.path.dirname(__file__), 'model_priority.pkl')
    model_type_path = os.path.join(os.path.dirname(__file__), 'model_type.pkl')
    vectorizer_path = os.path.join(os.path.dirname(__file__), 'vectorizer.pkl')
    responses_path = os.path.join(os.path.dirname(__file__), 'responses_map.pkl')
    
    with open(model_priority_path, 'wb') as f:
        pickle.dump(model_priority, f)
    with open(model_type_path, 'wb') as f:
        pickle.dump(model_type, f)
    with open(vectorizer_path, 'wb') as f:
        pickle.dump(vectorizer, f)
    with open(responses_path, 'wb') as f:
        pickle.dump(responses, f)
        
    print(f"\nSaved models and vectorizer successfully:")
    print(f"- {model_priority_path}")
    print(f"- {model_type_path}")
    print(f"- {vectorizer_path}")
    print(f"- {responses_path}")

if __name__ == '__main__':
    train()
