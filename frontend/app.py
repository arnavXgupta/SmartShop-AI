import streamlit as st
import requests
import json
import base64
from io import BytesIO
from PIL import Image

# ---------- Category to Coordinates Map ----------
aisle_map = {
    "Snacks": (20, 30),
    "Beverages": (50, 30),
    "Frozen Foods": (80, 30),
    "Pantry": (20, 60),
    "Personal Care": (50, 60),
    "Household Essentials": (80, 60),
    "Dairy": (20, 85),
    "Produce": (50, 85),
    "Bakery": (80, 85),
    "Meat & Seafood": (50, 15),
    "Vegan & Plant-Based": (70, 45),
}
# ---------- Streamlit UI Setup ----------
st.set_page_config(page_title="SmartShop AI", page_icon="🛒", layout="centered")
st.title("🛒 SmartShop AI")
st.subheader("Get smart Walmart recommendations!")

# ---------- Category Filter ----------
categories = ["All"] + list(aisle_map.keys())
selected_category = st.selectbox("Choose a product category (optional)", categories)

# ---------- User Query Input ----------
user_query = st.text_input("What do you need help finding?", placeholder="E.g. healthy snacks under $5")

# ---------- Submit Button ----------
if st.button("Get Recommendations"):
    if not user_query:
        st.warning("Please enter a shopping request.")
    else:
        final_query = user_query
        if selected_category != "All":
            final_query += f" (Category: {selected_category})"

        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    "http://localhost:8000/chat",
                    json={"message": final_query}
                )

                if response.status_code == 200:
                    try:
                        products = json.loads(response.json().get("reply"))

                        if not products or not isinstance(products, list):
                            st.error("AI didn't return a valid product list. Try refining your query.")
                        else:
                            # ---------- Display Product Cards ----------
                            st.success("Here are your personalized picks:")
                            for product in products:
                                st.markdown(f"""
                                    <div style="border:1px solid #ccc;padding:15px;border-radius:10px;margin-bottom:15px;background-color: #grey;">
                                        <h4 style="margin-bottom:5px;">🛍️ {product['name']}</h4>
                                        <strong style="color:#008000;">{product['price']}</strong><br>
                                        <p style="margin-top:5px;">{product['description']}</p>
                                    </div>
                                """, unsafe_allow_html=True)

                    except json.JSONDecodeError:
                        st.error("AI response wasn't in the expected format. Try again.")
                else:
                    st.error("Backend error. Please check your server.")
            except Exception as e:
                st.error(f"Error contacting backend: {e}")
