import os
from openai import OpenAI

def get_client():
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return None
    return OpenAI(api_key=key)

def explain_match(query, product):
    client = get_client()

    if client is None:
        return (
            f"This product is relevant because it semantically matches the query "
            f"'{query}' based on product name, brand, and category."
        )

    prompt = f"""
    User Query: {query}
    Product Name: {product['name']}
    Brand: {product['brand']}

    Explain clearly in 1–2 sentences why this product matches the query.
    """

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()
