
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate

# -----------------------------
# Prompt 1 - Restaurant Name
# -----------------------------
restaurant_prompt = ChatPromptTemplate.from_template(
"""
You are an expert restaurant branding consultant.

Generate ONE unique and creative restaurant name.

Cuisine:
{cuisine}

Location:
Country: {country}
State: {state}
City: {city}

Rules:
- The name should be unique.
- Easy to pronounce.
- Suitable for the given cuisine.
- Modern and brandable.
- Do NOT use generic names like "Indian Restaurant".
- Return ONLY the restaurant name.


Return ONLY valid JSON in this format:

{{
  "restaurant_name": "",
  "tagline": "",
  "theme": ""
}}
"""
)


# -----------------------------
# Prompt 2 - Menu Generation
# -----------------------------
menu_prompt = ChatPromptTemplate.from_template(
"""
You are a professional restaurant chef and menu designer.

Restaurant Name:
{name}

Cuisine:
{cuisine}

Restaurant Location:
Country: {country}
State: {state}
City: {city}

Create a complete restaurant menu.

Instructions:

Generate menu under the following categories:

🍽 Starters

🥘 Main Course

🍚 Rice & Noodles

For each category:
- Suggest 2 menu items per category.
- Mention an average selling price according to the local city/country.
- Keep menu innovative and appealing.

Return the output in Markdown format exactly like this:

# 🍽 Starters
- Item Name — ₹250
- Item Name — ₹300

# 🥘 Main Course
- Item Name — ₹450
- Item Name — ₹520

# 🍚 Rice & Noodles
...

Do not include any explanation.
Only generate the menu.
Return ONLY valid JSON in the following format.

{{
    "restaurant_name": "",
    "currency": "",
    "categories": [
        {{
            "category": "",
            "items": [
                {{
                    "name": "",
                    "description": "",
                    "average_cost": 0
                }}
            ]
        }}
    ]
}}
"""
)


image_prompt = ChatPromptTemplate.from_template("""
You are a professional food photographer.

Generate an image generation prompt for the following dish.

Dish Name:
{dish_name}

Description:
{description}

Rules:

- Professional food photography
- Premium restaurant presentation
- White ceramic plate
- Soft natural lighting
- Top view
- Ultra realistic
- Highly detailed
- 4K
- No people
- No text
- No watermark
- Appetizing appearance
	
Return only the image prompt.
""")