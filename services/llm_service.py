import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_product_info(image_url: str, text: str):
    prompt = """
    Extract product details from image + text.

    Return JSON:
    {
      "color": "",
      "size": "",
      "attributes": [],
      "gst": 0,
      "confidence_score": 0,
      "missing_fields": []
    }
    """

    response = client.responses.create(
        model="gpt-4o-mini",
        input=[{
            "role": "user",
            "content": [
                {"type": "input_text", "text": prompt + text},
                {
                    "type": "input_image",
                    "image_url": image_url
                }
            ]
        }]
    )

    return response.output_text