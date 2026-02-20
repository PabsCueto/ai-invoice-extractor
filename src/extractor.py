import json
from src.openai_client import get_openai_client

def extract_invoice_data(invoice_text: str):
    client = get_openai_client()

    prompt = f"""
    Extract the following fields from this invoice:
    - Invoice number
    - Date
    - Total amount
    - Vendor name

    Return the response in valid JSON format.

    Invoice:
    {invoice_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert financial data extractor."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=300
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return {"error": "Invalid JSON response", "raw_response": content}
