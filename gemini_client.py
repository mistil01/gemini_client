from google import genai

from config import confi_obj

client = genai.Client(api_key=confi_obj.gemini_api_key)


def get_answer_from_api(promt: str):
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=promt
    )
    return response.text







