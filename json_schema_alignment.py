import os
import json
from dotenv import load_dotenv
from openrouter import OpenRouter

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY is missing from .env file")

candidate_information = "Name = Srikanth   Manga, email =   srikanth@gmail.com, experience = GenAI Engineer   Intern at Craftechco (2026)"

json_instruction = """
you are a enterprise data extraction engine.
Extract only the following fields from the candidate information and return the output strictly in JSON format:
convert the extracted fields into a JSON structure with the following keys:

{{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Extract Name Here",
  "email": "Extract Email Here",
  "jobRole": "Extract Core Capability Here"
}}

CRITICAL RULES:
1. Respond with a valid, clean, single-line minified JSON string block ONLY.
2. Do NOT wrap the JSON inside markdown code blocks (such as ```json ).
3. No comments, whitespace formatting, or conversational notes are allowed.

"""

def json_structure(context):
    try:
        with OpenRouter(api_key=API_KEY) as open_router:
            res = open_router.chat.send(
                model='openrouter/free',
                max_tokens=500,
                temperature=0.0,
                messages=[
                    {
                        "role": "system",
                        "content": json_instruction
                    },
                    {
                        "role": "user",
                        "content": f"Extract information from this candidate information:\n{candidate_information}"
                    }
                ]
            )     

            content = res.choices[0].message.content.strip()
            text = json.loads(content)

            return text

    except Exception as e:
        print("Error occurred while extracting JSON structure:", e)

if __name__ == "__main__":
    json_schema = json_structure(candidate_information)
    print("----------Extracted JSON Schema----------")
    print(json_schema)
    