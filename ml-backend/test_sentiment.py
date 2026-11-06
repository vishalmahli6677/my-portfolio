
import joblib
from sentence_transformers import SentenceTransformer

# Load the best trained classifier
print("Loading SVM model...")

svm_model = joblib.load(
    "saved_models/svm.joblib"
)

# Load the same embedding model used during training
print("Loading Sentence Transformer...")

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("\nSentiment Analysis System Ready!")
print("Enter 'exit' to stop.\n")


while True:

    review = input("Enter a movie review: ")

    if review.lower().strip() == "exit":
        print("Exiting sentiment analysis...")
        break

    if not review.strip():
        print("Please enter a valid review.\n")
        continue

    # Convert review into BERT embedding
    embedding = embedding_model.encode(
        [review],
        convert_to_numpy=True
    )

    # Predict sentiment
    prediction = svm_model.predict(embedding)[0]

    if prediction == 1:
        sentiment = "Positive"
    else:
        sentiment = "Negative"

    print("\nPredicted Sentiment:", sentiment)
    print("-" * 40)
