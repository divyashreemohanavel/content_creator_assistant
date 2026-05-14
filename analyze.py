from sklearn.cluster import KMeans
from transformers import pipeline
import matplotlib.pyplot as plt

# 🔹 Clustering
def cluster_comments(embeddings, comments, k=3):
    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(embeddings)

    clusters = {}

    for i, label in enumerate(labels):
        if label not in clusters:
            clusters[label] = []
        clusters[label].append(comments[i])

    return clusters


# 🔹 Sentiment Model
sentiment_model = pipeline("sentiment-analysis")

def sentiment_counts(comments):
    results = sentiment_model(comments[:20])

    pos = sum(1 for r in results if r['label'] == 'POSITIVE')
    neg = sum(1 for r in results if r['label'] == 'NEGATIVE')

    return pos, neg


# 🔹 Graph
def plot_sentiment(pos, neg):
    labels = ['Positive', 'Negative']
    values = [pos, neg]

    plt.figure()
    plt.bar(labels, values)
    plt.title("Sentiment Analysis")
    plt.xlabel("Type")
    plt.ylabel("Count")

    plt.show()