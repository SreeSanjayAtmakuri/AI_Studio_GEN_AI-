import os

from huggingface_hub import InferenceClient

from config import *

client = InferenceClient(
    api_key=HF_TOKEN
)

os.makedirs(
    "generated_images",
    exist_ok=True
)


def create_image(prompt):

    try:

        image = client.text_to_image(
            prompt=prompt,
            model=HF_IMAGE_MODEL
        )

        filename = "generated.png"

        filepath = os.path.join(
            "generated_images",
            filename
        )

        image.save(filepath)

        return filepath

    except Exception as e:

        print(e)

        return None