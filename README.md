## LLM Usage
The system uses an LLM-style reasoning layer to:
- Understand natural language queries
- Extract intent (category, use-case, budget)
- Generate human-readable explanations for results

The LLM layer is abstracted and can be replaced with
OpenAI, Anthropic, or Gemini APIs in production.

## Dataset
Due to GitHub size limits, the dataset is not included in the repository.

Download the dataset from:
https://www.kaggle.com/datasets/datafiniti/consumer-reviews-of-amazon-products

Place the file here:
data/products.csv
