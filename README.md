# Semantic Product Search

> Natural-language product search using semantic matching and an LLM-style reasoning layer to understand user intent.

## 🎯 Overview

This project explores how product search can move beyond exact keyword matching. A natural-language query is interpreted for intent such as category, use case, and budget, then relevant products are surfaced with human-readable explanations.

## ✨ Highlights

- Natural-language product queries
- Intent extraction: category, use case, and budget
- Semantic search workflow
- Explainable search results
- Replaceable LLM integration layer

## 🛠️ Tech Stack

- Python
- Natural Language Processing
- Semantic search / embeddings
- LLM-style reasoning layer
- Product review dataset

## 📊 Dataset

The project uses the Datafiniti Consumer Reviews of Amazon Products dataset. The dataset is intentionally not stored in this repository.

Download it from the [Kaggle dataset](https://www.kaggle.com/datasets/datafiniti/consumer-reviews-of-amazon-products) and place the CSV at:

```text
data/products.csv
```

## 🧠 LLM Layer

The reasoning layer is intentionally abstracted so it can be integrated with an LLM provider such as OpenAI, Anthropic, or Gemini in a production implementation.

## 🔄 Search Flow

```text
Natural-language Query
        ↓
Intent Extraction
        ↓
Semantic Product Matching
        ↓
Relevant Results
        ↓
Human-readable Explanation
```

## 📌 Status

Machine-learning / NLP portfolio project.
