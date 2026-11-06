
import os
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sentence_transformers import SentenceTransformer


# ==========================================
# 1. CONFIGURATION
# ==========================================

DATA_PATH = "data/IMDB Dataset.csv"
MODEL_NAME = "all-MiniLM-L6-v2"
BATCH_SIZE = 32
TEST_SIZE = 0.20
RANDOM_STATE = 42


# ==========================================
# 2. LOAD DATASET
# ==========================================

print("\nLoading IMDb dataset...")

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)


# ==========================================
# 3. DATA CLEANING
# ==========================================

print("\nCleaning dataset...")

df = df[["review", "sentiment"]].copy()

df.dropna(inplace=True)
df.drop_duplicates(subset=["review"], inplace=True)

df["review"] = df["review"].astype(str).str.strip()
df["sentiment"] = (
    df["sentiment"].astype(str).str.strip().str.lower()
)

# Keep only positive and negative reviews
df = df[
    df["sentiment"].isin(["positive", "negative"])
].copy()

# Convert labels into numerical values
# Negative = 0
# Positive = 1

df["sentiment"] = df["sentiment"].map({
    "negative": 0,
    "positive": 1
})

df.reset_index(drop=True, inplace=True)

print("Cleaning completed!")
print("Cleaned dataset shape:", df.shape)

print("\nSentiment distribution:")
print(df["sentiment"].value_counts())


# ==========================================
# 4. SEPARATE FEATURES AND LABELS
# ==========================================

X = df["review"]
y = df["sentiment"]


# ==========================================
# 5. TRAIN-TEST SPLIT
# ==========================================

print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y
)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))


# ==========================================
# 6. LOAD SENTENCE TRANSFORMER
# ==========================================

print("\nLoading Sentence Transformer...")

embedding_model = SentenceTransformer(MODEL_NAME)

print("Sentence Transformer loaded successfully!")


# ==========================================
# 7. GENERATE TRAINING EMBEDDINGS
# ==========================================

print("\nGenerating training embeddings...")

X_train_embeddings = embedding_model.encode(
    X_train.tolist(),
    batch_size=BATCH_SIZE,
    show_progress_bar=True,
    convert_to_numpy=True
)

print("Training embeddings generated!")


# ==========================================
# 8. GENERATE TESTING EMBEDDINGS
# ==========================================

print("\nGenerating testing embeddings...")

X_test_embeddings = embedding_model.encode(
    X_test.tolist(),
    batch_size=BATCH_SIZE,
    show_progress_bar=True,
    convert_to_numpy=True
)

print("Testing embeddings generated!")


# ==========================================
# 9. SAVE EMBEDDINGS AND LABELS
# ==========================================

os.makedirs("embeddings", exist_ok=True)

np.save(
    "embeddings/X_train.npy",
    X_train_embeddings
)

np.save(
    "embeddings/X_test.npy",
    X_test_embeddings
)

np.save(
    "embeddings/y_train.npy",
    y_train.to_numpy()
)

np.save(
    "embeddings/y_test.npy",
    y_test.to_numpy()
)


# ==========================================
# 10. FINAL RESULTS
# ==========================================

print("\n" + "=" * 45)
print("BERT EMBEDDING GENERATION COMPLETED!")
print("=" * 45)

print("Training embeddings:", X_train_embeddings.shape)
print("Testing embeddings:", X_test_embeddings.shape)

print("\nAll files saved inside the embeddings folder.")

print("\nReady for ML model training!")

