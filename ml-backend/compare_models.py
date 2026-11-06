
import os
import time
import joblib
import numpy as np
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# ==========================================
# 1. LOAD SAVED EMBEDDINGS
# ==========================================

print("\nLoading BERT embeddings...")

X_train = np.load("embeddings/X_train.npy")
X_test = np.load("embeddings/X_test.npy")

y_train = np.load("embeddings/y_train.npy")
y_test = np.load("embeddings/y_test.npy")

print("Embeddings loaded successfully!")
print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)


# ==========================================
# 2. DEFINE CLASSIFIERS
# ==========================================

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        random_state=42
    ),

    "SVM": LinearSVC(
        random_state=42,
        max_iter=5000
    ),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=30,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=150,
        max_depth=30,
        n_jobs=-1,
        random_state=42
    )
}


# ==========================================
# 3. TRAIN AND EVALUATE MODELS
# ==========================================

results = []
trained_models = {}

os.makedirs("saved_models", exist_ok=True)

for name, model in models.items():

    print("\n" + "=" * 50)
    print("Training:", name)
    print("=" * 50)

    start_time = time.time()

    model.fit(X_train, y_train)

    training_time = time.time() - start_time

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions, zero_division=0
    )

    recall = recall_score(
        y_test, predictions, zero_division=0
    )

    f1 = f1_score(
        y_test, predictions, zero_division=0
    )

    print("\nAccuracy:", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1-score:", round(f1, 4))
    print("Training time:", round(training_time, 2), "seconds")

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            target_names=["Negative", "Positive"],
            zero_division=0
        )
    )

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1,
        "Training Time (seconds)": training_time
    })

    trained_models[name] = model

    # Save each trained classifier
    filename = name.lower().replace(" ", "_") + ".joblib"

    joblib.dump(
        model,
        os.path.join("saved_models", filename)
    )


# ==========================================
# 4. COMPARE ALL MODELS
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="F1-score",
    ascending=False
)

print("\n" + "=" * 65)
print("FINAL MODEL COMPARISON")
print("=" * 65)

print(results_df.to_string(index=False))


# ==========================================
# 5. SELECT BEST MODEL
# ==========================================

best_model_name = results_df.iloc[0]["Model"]

best_model = trained_models[best_model_name]

joblib.dump(
    best_model,
    "saved_models/best_sentiment_model.joblib"
)

results_df.to_csv(
    "model_comparison_results.csv",
    index=False
)

print("\nBest Model:", best_model_name)
print("Best F1-score:", round(results_df.iloc[0]["F1-score"], 4))

print("\nAll models saved successfully!")
