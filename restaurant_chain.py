import os
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from pdf_generator import generate_pdf

from prompts import restaurant_prompt, menu_prompt
from image_chain import create_image_prompt,generate_image


# Load environment variables
load_dotenv()

parser = JsonOutputParser()


# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.8,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Output Parser
#parser = StrOutputParser()

# -----------------------------
# Chain 1 - Generate Restaurant Name
# -----------------------------
restaurant_chain = (
    restaurant_prompt
    | llm
    | parser
)

# -----------------------------
# Chain 2 - Generate Menu
# -----------------------------
menu_chain = (
    menu_prompt
    | llm
    | parser
)


def generate_restaurant(cuisine, country, state, city):
    """
    Generates a restaurant name first,
    then uses that name to generate the menu.
    """

    # Step 1: Generate Restaurant Name
    restaurant= restaurant_chain.invoke(
        {
            "cuisine": cuisine,
            "country": country,
            "state": state,
            "city": city,
        }
    )

    #restaurant_name = restaurant_name.strip()

    restaurant_name = restaurant["restaurant_name"]

    # Step 2: Generate Menu
    menu = menu_chain.invoke(
        {
            "name": restaurant_name,
            "cuisine": cuisine,
            "country": country,
            "state": state,
            "city": city,
        }
    )
    print(menu)

    for category in menu["categories"]:
        for item in category["items"]:
            prompt = create_image_prompt(
                item["name"],
                item["description"]
            )

            image_path = generate_image(
                item["name"],
                prompt
            )

            item["image"] = image_path

    pdf_file = generate_pdf(menu)
    return restaurant_name, menu
