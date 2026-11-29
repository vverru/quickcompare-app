"""
QuickCompare Python Backend Engine (Blinkit vs Zepto vs Instamart)
Enhanced with rich grocery catalog & smart matching
"""

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import time

app = FastAPI(title="QuickCompare API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CURATED_CATALOG = [
    {
        "id": "tender_coconut",
        "name": "Fresh Green Tender Coconut (Nariyal)",
        "category": "Fruits & Veggies",
        "weight": "1 pc (250-300ml water)",
        "mrp": 70,
        "image": "https://images.unsplash.com/photo-1544378730-8b5104b18790?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "zepto": {"price": 54, "time": "8 mins", "in_stock": True, "discount": "22% Off"},
            "blinkit": {"price": 58, "time": "11 mins", "in_stock": True, "discount": "17% Off"},
            "instamart": {"price": 62, "time": "14 mins", "in_stock": True, "discount": "11% Off"}
        }
    },
    {
        "id": "amul_butter",
        "name": "Amul Pasteurised Butter",
        "category": "Dairy",
        "weight": "500 g",
        "mrp": 285,
        "image": "https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "instamart": {"price": 263, "time": "14 mins", "in_stock": True, "discount": "8% Off"},
            "blinkit": {"price": 275, "time": "11 mins", "in_stock": True, "discount": "3% Off"},
            "zepto": {"price": 285, "time": "8 mins", "in_stock": True, "discount": "0% Off"}
        }
    },
    {
        "id": "amul_taaza",
        "name": "Amul Taaza Toned Milk",
        "category": "Dairy",
        "weight": "500 ml",
        "mrp": 28,
        "image": "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "blinkit": {"price": 27, "time": "9 mins", "in_stock": True, "discount": "₹1 Off"},
            "zepto": {"price": 28, "time": "7 mins", "in_stock": True, "discount": "0% Off"},
            "instamart": {"price": 28, "time": "12 mins", "in_stock": True, "discount": "0% Off"}
        }
    },
    {
        "id": "maggi_noodles",
        "name": "Maggi 2-Minute Masala Noodles",
        "category": "Snacks",
        "weight": "280 g (Pack of 4)",
        "mrp": 60,
        "image": "https://images.unsplash.com/photo-1612927601601-6638404737ce?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "blinkit": {"price": 54, "time": "9 mins", "in_stock": True, "discount": "10% Off"},
            "instamart": {"price": 55, "time": "13 mins", "in_stock": True, "discount": "8% Off"},
            "zepto": {"price": 57, "time": "8 mins", "in_stock": True, "discount": "5% Off"}
        }
    },
    {
        "id": "fortune_oil",
        "name": "Fortune Sunlite Sunflower Oil",
        "category": "Staples",
        "weight": "1 L",
        "mrp": 165,
        "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "zepto": {"price": 139, "time": "8 mins", "in_stock": True, "discount": "15% Off"},
            "instamart": {"price": 145, "time": "15 mins", "in_stock": True, "discount": "12% Off"},
            "blinkit": {"price": 149, "time": "10 mins", "in_stock": True, "discount": "10% Off"}
        }
    },
    {
        "id": "aashirvaad_atta",
        "name": "Aashirvaad Shudh Whole Wheat Atta",
        "category": "Staples",
        "weight": "5 kg",
        "mrp": 275,
        "image": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "instamart": {"price": 239, "time": "15 mins", "in_stock": True, "discount": "13% Off"},
            "blinkit": {"price": 245, "time": "12 mins", "in_stock": True, "discount": "11% Off"},
            "zepto": {"price": 255, "time": "9 mins", "in_stock": True, "discount": "7% Off"}
        }
    },
    {
        "id": "white_eggs_6",
        "name": "Farm Fresh White Eggs",
        "category": "Dairy",
        "weight": "Pack of 6",
        "mrp": 55,
        "image": "https://images.unsplash.com/photo-1582722872445-44dc5f7e3c8f?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "zepto": {"price": 42, "time": "8 mins", "in_stock": True, "discount": "23% Off"},
            "blinkit": {"price": 45, "time": "10 mins", "in_stock": True, "discount": "18% Off"},
            "instamart": {"price": 48, "time": "13 mins", "in_stock": True, "discount": "12% Off"}
        }
    },
    {
        "id": "coca_cola_750",
        "name": "Coca-Cola Original Soft Drink",
        "category": "Snacks",
        "weight": "750 ml Bottle",
        "mrp": 45,
        "image": "https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "instamart": {"price": 38, "time": "12 mins", "in_stock": True, "discount": "15% Off"},
            "blinkit": {"price": 40, "time": "9 mins", "in_stock": True, "discount": "11% Off"},
            "zepto": {"price": 42, "time": "7 mins", "in_stock": True, "discount": "6% Off"}
        }
    }
]

def calculate_best_deal(stores: dict):
    lowest_price = float('inf')
    best_store = None
    for store_name, data in stores.items():
        if data.get("in_stock", True) and data["price"] < lowest_price:
            lowest_price = data["price"]
            best_store = store_name
    return best_store, lowest_price

@app.get("/health")
def health_check():
    return {"status": "ok", "version": "2.0.0", "timestamp": time.time()}

@app.get("/api/featured")
def get_featured():
    enriched = []
    for item in CURATED_CATALOG:
        best_store, lowest_price = calculate_best_deal(item["stores"])
        enriched.append({
            **item,
            "best_store": best_store,
            "lowest_price": lowest_price,
            "savings": item["mrp"] - lowest_price
        })
    return {"success": True, "items": enriched}

@app.get("/api/search")
async def search_items(q: Optional[str] = Query(None), pincode: str = "560038"):
    query = (q or "").strip().lower()
    
    if not query:
        return get_featured()

    matched = []
    for item in CURATED_CATALOG:
        name_lower = item["name"].lower()
        cat_lower = item.get("category", "").lower()
        if (query in name_lower or 
            any(w in name_lower for w in query.split()) or 
            query in cat_lower or
            ("nariyal" in query and "coconut" in name_lower) or
            ("coconut" in query and "coconut" in name_lower)):
            matched.append(item)

    if not matched:
        matched = [{
            "id": f"query_{query}",
            "name": query.title(),
            "category": "Grocery",
            "weight": "Standard Pack",
            "mrp": 120,
            "image": "https://images.unsplash.com/photo-1542838132-92c53300491e?w=300&auto=format&fit=crop&q=80",
            "stores": {
                "zepto": {"price": 95, "time": "8 mins", "in_stock": True, "discount": "20% Off"},
                "blinkit": {"price": 99, "time": "11 mins", "in_stock": True, "discount": "17% Off"},
                "instamart": {"price": 105, "time": "14 mins", "in_stock": True, "discount": "12% Off"}
            }
        }]

    enriched = []
    for item in matched:
        best_store, lowest_price = calculate_best_deal(item["stores"])
        enriched.append({
            **item,
            "best_store": best_store,
            "lowest_price": lowest_price,
            "savings": item["mrp"] - lowest_price
        })

    return {
        "success": True,
        "count": len(enriched),
        "pincode": pincode,
        "items": enriched
    }
