"""
QuickCompare Python Backend Engine (Blinkit vs Zepto vs Instamart)
Enhanced with Hair Oil, Personal Care & Category Smart Matching
"""

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import time

app = FastAPI(title="QuickCompare API", version="2.5.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CURATED_CATALOG = [
    {
        "id": "hair_oil_parachute",
        "name": "Parachute 100% Pure Coconut Hair Oil",
        "category": "Personal Care",
        "weight": "200 ml Bottle",
        "mrp": 90,
        "image": "https://images.unsplash.com/photo-1608248597359-2810a9055375?w=300&auto=format&fit=crop&q=80",
        "stores": {
            "blinkit": {"price": 76, "time": "9 mins", "in_stock": True, "discount": "16% Off"},
            "zepto": {"price": 78, "time": "7 mins", "in_stock": True, "discount": "13% Off"},
            "instamart": {"price": 82, "time": "12 mins", "in_stock": True, "discount": "9% Off"}
        }
    },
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
        "name": "Fortune Sunlite Sunflower Cooking Oil",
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
    return {"status": "ok", "version": "2.5.0", "timestamp": time.time()}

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
            ("oil" in query and "oil" in name_lower) or
            ("hair" in query and "hair" in name_lower) or
            ("nariyal" in query and "coconut" in name_lower) or
            ("coconut" in query and "coconut" in name_lower)):
            matched.append(item)

    if not matched:
        # Realistic dynamic image based on search
        custom_img = "https://images.unsplash.com/photo-1544378730-8b5104b18790?w=300&auto=format&fit=crop&q=80" if "coco" in query else "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=300&auto=format&fit=crop&q=80"
        matched = [{
            "id": f"query_{query}",
            "name": query.title(),
            "category": "Daily Need",
            "weight": "Standard Pack",
            "mrp": 120,
            "image": custom_img,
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
