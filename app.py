import streamlit as st
from chef_agent import generate_recipe

st.set_page_config(
    page_title="AI Chef Assistant",
    page_icon="🍳",
    layout="wide"
)

st.title("🍳 AI Chef Assistant")

st.write(
    "Enter the ingredients you have and I'll create the best recipe for you!"
)

ingredients = st.text_area(
    "Enter your ingredients",
    placeholder="""
2 eggs,
1 onion,
2 slices bread,
1 tbsp butter
"""
)

if st.button("Generate Recipe 🍽️"):

    if ingredients.strip() == "":
        st.warning("Please enter some ingredients.")
    else:
        with st.spinner("👨‍🍳 Cooking something delicious..."):
            recipe = generate_recipe(ingredients)

        st.success("Recipe Generated!")

        st.markdown("---")
        st.markdown(recipe)