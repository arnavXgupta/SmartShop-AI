# backend/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
import openai

from products_loader import load_products
from utils import build_prompt

# Load env vars and set API key
load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load product data
products = load_products()

# Define input model
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return {"message": "SmartShop AI is running 🚀"}

@app.post("/chat")
async def chat(request: ChatRequest):
    user_input = request.message
    prompt = build_prompt(user_input, products)

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": (
                "You are a helpful Walmart shopping assistant. "
                "Respond to the user's request by returning a list of 3-5 products in this JSON format:\n\n"
                "[\n"
                "  {\n"
                "    \"name\": \"Product Name\",\n"
                "    \"price\": \"$0.00\",\n"
                "    \"description\": \"Short product description.\"\n"
                "  },\n"
                "  ...\n"
                "]\n"
                "Only respond with the JSON. Do not include any extra commentary."
            )},
            {"role": "user", "content": prompt}
        ],
        max_tokens=400,
        temperature=0.7,
    )

    reply = response.choices[0].message.content
    return {"reply": reply}
