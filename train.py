# Language detection model training
import joblib
from datasets import load_dataset
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report

data = load_dataset("papluca/language-identification")
train, test = data["train"], data["test"]

model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(1, 3), max_features=100000),
    MultinomialNB(alpha=0.1))
model.fit(list(train["text"]), list(train["labels"]))

pred = model.predict(list(test["text"]))
print(f"Accuracy: {accuracy_score(list(test['labels']), pred):.2%}")
print(classification_report(list(test["labels"]), pred))

joblib.dump(model, "language.joblib")
#Game question from test data that model has not seen yet
quiz = test.to_pandas()
quiz = quiz[quiz["text"].str.len().between(20, 150)]
quiz[["text", "labels"]].to_csv("quiz.csv", index=False)
print("Model aur quiz save ho gaye.")

import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

fig, ax = plt.subplots(figsize=(11, 10))
ConfusionMatrixDisplay.from_predictions(list(test["labels"]), pred, ax=ax, cmap="Blues")
plt.title("Confusion Matrix")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=150)
plt.show()

import matplotlib.pyplot as plt
from sklearn.base import clone

valid = data["validation"]
mixed = train.shuffle(seed=42)
sizes = [2000, 5000, 10000, 20000, 40000, len(mixed)]
train_acc, valid_acc = [], []

for n in sizes:
    part = mixed.select(range(n))
    m = clone(model).fit(list(part["text"]), list(part["labels"]))
    train_acc.append(m.score(list(part["text"]), list(part["labels"])))
    valid_acc.append(m.score(list(valid["text"]), list(valid["labels"])))

print(f"Validation accuracy: {valid_acc[-1]:.2%}")

plt.figure(figsize=(8, 5))
plt.plot(sizes, train_acc, marker="o", label="Training")
plt.plot(sizes, valid_acc, marker="o", label="Validation")
plt.xlabel("Training sentences")
plt.ylabel("Accuracy")
plt.title("Learning Curve")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("accuracy_graph.png", dpi=150)
plt.show()