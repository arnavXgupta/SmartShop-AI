# backend/utils.py
def build_prompt(user_query, product_data):
    return f"""
You are SmartShop AI, a Walmart assistant.

The user asked: "{user_query}"

Based on this product catalog:
{product_data}

Recommend 3 relevant products. For each, explain why it matches, list:
- Product Name
- Price
- Category
- Store Location
- Dietary Tags (if relevant)

Respond clearly and helpfully.
"""
