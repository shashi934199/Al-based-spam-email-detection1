from pathlib import Path
import pickle

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "spam.csv"
MODEL_PATH = BASE_DIR / "spam_model.pkl"


def build_model() -> Pipeline:
    return Pipeline(
        [
            (
                "vectorizer",
                TfidfVectorizer(
                    lowercase=True,
                    ngram_range=(1, 2),
                    sublinear_tf=True,
                    stop_words="english",
                ),
            ),
            ("classifier", MultinomialNB(alpha=0.5)),
        ]
    )


def train_model() -> float:
    data = pd.read_csv(DATASET_PATH)

    required_columns = {"Category", "Message"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Dataset is missing required columns: {missing}")

    data = data.dropna(subset=["Category", "Message"])
    if data.empty:
        raise ValueError("Dataset contains no usable rows")

    print(f"Training dataset: {len(data)} labeled emails")

    X = data["Message"].astype(str)
    y = data["Category"].astype(str).str.strip().str.lower()

    invalid_labels = sorted(set(y) - {"spam", "ham"})
    if invalid_labels:
        labels = ", ".join(invalid_labels)
        raise ValueError(f"Dataset contains unsupported labels: {labels}")

    if y.nunique() < 2:
        raise ValueError("Dataset must contain both spam and ham examples")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    model = build_model()
    model.fit(X_train, y_train)
    holdout_accuracy = model.score(X_test, y_test)

    folds = min(5, y.value_counts().min())
    if folds < 2:
        raise ValueError("Each category needs at least two examples for cross-validation")

    cross_validation = cross_val_score(
        build_model(),
        X,
        y,
        cv=StratifiedKFold(n_splits=folds, shuffle=True, random_state=42),
        scoring="accuracy",
    )
    average_accuracy = float(cross_validation.mean())

    model = build_model()
    model.fit(X, y)

    with MODEL_PATH.open("wb") as file:
        pickle.dump(model, file)

    print(f"Holdout accuracy: {holdout_accuracy:.2%}")
    print(f"{folds}-fold average accuracy: {average_accuracy:.2%}")
    return average_accuracy


if __name__ == "__main__":
    accuracy = train_model()
    print(f"Cross-validation accuracy: {accuracy:.2%}")
    print(f"Model saved to {MODEL_PATH}")
