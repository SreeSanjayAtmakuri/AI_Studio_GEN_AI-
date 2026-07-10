from google import genai
from PIL import Image

from config import *

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def ask_image(
    image_path,
    question
):

    try:

        image = Image.open(
            image_path
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                question,
                image
            ]
        )

        return response.text

    except Exception as e:

        return str(e)