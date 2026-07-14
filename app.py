import streamlit as st
from restaurant_chain import generate_restaurant
from langchain_core.output_parsers import JsonOutputParser
from styles import css


# ---------------- Page Config ---------------- #
st.set_page_config(
    page_title="🍽 Restaurant AI",
    page_icon="🍽",
    layout="wide"
)

# ---------------- CSS ---------------- #
st.markdown(css, unsafe_allow_html=True)

# ---------------- Header ---------------- #
st.markdown(
    """
    <h1 style='text-align:center;color:#B22222;'>
        🍽 Restaurant Name & Menu Generator
    </h1>
    <p style='text-align:center;font-size:18px;color:gray;'>
        Powered by <b>LangChain</b> + <b>Google Gemini</b>
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------------- Layout ---------------- #
col1, col2 = st.columns([1, 1.2])

# ---------- Left Panel ----------
with col1:

    st.subheader("📋 Restaurant Details")

    cuisine = st.selectbox(
        "🍜 Select Cuisine",
        [
            "Indian",
            "Chinese",
            "Italian",
            "Mexican",
            "Thai",
            "Japanese",
            "American",
            "Mediterranean",
            "French",
            "Arabic"
        ]
    )

    country = st.text_input("🌍 Country", "India")

    state = st.text_input("🏙 State", "Maharashtra")

    city = st.text_input("📍 City", "Pune")

    st.write("")

    generate = st.button(
        "🚀 Generate Restaurant",
        use_container_width=True
    )

# ---------- Right Panel ----------
with col2:

    st.image(
        "assets/restaurant.jpg",
        use_container_width=True
    )

# ---------------- Generate ---------------- #

if generate:

    with st.spinner("✨ Creating your restaurant..."):

        restaurant_name, menu = generate_restaurant(
            cuisine,
            country,
            state,
            city
        )

    st.divider()

    st.success("Restaurant Generated Successfully!")

    st.markdown(
        f"""
        <div class="result">
            <h2 style="color:#C0392B;">
                🏆 {restaurant_name}
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("📜 Suggested Menu")

    st.markdown(menu)

st.divider()

st.markdown(
    """
    <center>
        ❤️ Built using Streamlit | LangChain | Gemini
    </center>
    """,
    unsafe_allow_html=True
)