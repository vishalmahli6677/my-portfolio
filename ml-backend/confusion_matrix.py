
import numpy as np
import joblib
import matplotlib.pyplot as plt

from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.metrics import confusion_matrix

# Load test data
X_test = np.load("embeddings/X_test.npy")
y_test = np.load("embeddings/y_test.npy")

# Models to evaluate
models = {
    "Logistic Regression": "saved_models/logistic_regression.joblib",
    "SVM": "saved_models/svm.joblib",
    "Decision Tree": "saved_models/decision_tree.joblib",
    "Random Forest": "saved_models/random_forest.joblib"
}

# Create a 2x2 visualization
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

for (name, path), ax in zip(models.items(), axes.flatten()):

    model = joblib.load(path)

    predictions = model.predict(X_test)

    cm = confusion_matrix(y_test, predictions)

    display = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["Negative", "Positive"]
    )

    display.plot(
        ax=ax,
        cmap="Blues",
        colorbar=False
    )

    ax.set_title(name)

plt.tight_layout()

# Save visualization
plt.savefig("confusion_matrices.png", dpi=300)

plt.show()

print("Confusion matrices saved successfully!")
