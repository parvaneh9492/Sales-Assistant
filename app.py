from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load product database
try:
    with open("products.json", "r", encoding="utf-8") as f:
        PRODUCTS = json.load(f)
except:
    PRODUCTS = []


def get_products_by_category(category):
    """
    Returns all items whose 'category' field matches.
    """
    results = [p for p in PRODUCTS if p["category"].lower() == category.lower()]

    if not results:
        return f"❌ <b>{category}</b> is Not Available."

    response = f"📦 {category} is Available\n\n<br>"

    for p in results:
        response += (
    f'🔹<a href="{p["link"]}" target="_blank"><b>{p["model"]} {p["storage"]}</b></a><br>'
    f"💰 Price: {p['price']}<br><br>"
)

    return response

# -------------------------------
# ✅ FAQ Auto-responder dictionary
# -------------------------------
FAQ_ANSWERS = {
    "delivery": """
🚚 <b>Delivery Time</b><br>
Delivery inside UAE usually takes <b>2 working days.<br>
""",

    "warranty": """
🛡️ <b>Warranty Information</b><br>
All devices come with <b>1-year official Apple warranty</b> (The warranty version depends on your phone region).<br>
""",

    "return": """
🔄 <b>Return Policy</b><br>
You can return unused, sealed items within <b>7 days</b> of purchase.<br>
Opened or activated iPhones are not eligible for return.
""",

    "payment": """
💳 <b>Payment Methods</b><br>
You an pay using:<br>
• Cash<br>
• PayPal<br>
""",

    "cod": """
💵 <b>Cash on Delivery (COD)</b><br>
Yes! Cash on Delivery is available <b>inside UAE</b>.<br>
You pay only when the item arrives.
""",

    "contact": """
📞 <b>Contact us</b><br>
You can contact us via contact form and WhatsApp! we will assist you <b>shortly after your message.<br>
"""
}


@app.post("/api/faq")
async def faq(request: Request):
    data = await request.json()
    topic = data.get("topic", "").lower()

    for key in FAQ_ANSWERS:
        if key in topic:
            return {"reply": FAQ_ANSWERS[key]}

    return {"reply": "❓ Sorry, I don't recognize this FAQ topic."}

@app.post("/api/category")
async def category(request: Request):
    data = await request.json()
    category = data.get("category", "")

    if not category:
        return {"reply": "Please select a category."}

    reply = get_products_by_category(category)
    return {"reply": reply}


@app.get("/health")
def health():
    return "ok"
