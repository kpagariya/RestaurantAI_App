from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from prompts import image_prompt
from dotenv import load_dotenv
import requests
import urllib.parse
import os
import re

IMAGE_FOLDER = "images"

os.makedirs(IMAGE_FOLDER, exist_ok=True)
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.4,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

parser = StrOutputParser()

image_prompt_chain = (

    image_prompt

    | llm

    | parser

)

def create_image_prompt(dish_name, description):

    return image_prompt_chain.invoke({

        "dish_name": dish_name,

        "description": description

    })


def generate_image(food_name, image_prompt):
    encoded_prompt = urllib.parse.quote(image_prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
    print(url)
    response = requests.get(url)
    
    if response.status_code != 200:
    	print(f"Failed to generate image for {food_name}")
    	return None

    content_type = response.headers.get("Content-Type", "")

    if not content_type.startswith("image"):
    	print(f"Invalid response for {food_name}")
    	print(response.text[:500])
    	return None
	
    safe_name = re.sub(r'[^A-Za-z0-9_-]', '_', food_name)
    filename = os.path.join(

        IMAGE_FOLDER,
        safe_name.replace(" ", "_") + ".png"

    )
    with open(filename, "wb") as file:
        file.write(response.content)

    return filename