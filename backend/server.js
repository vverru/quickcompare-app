const express = require('express');
const cors = require('cors');
const NodeCache = require('node-cache');

const app = express();
const PORT = process.env.PORT || 3000;

// Cache results for 10 minutes (600 seconds)
const cache = new NodeCache({ stdTTL: 600, checkperiod: 120 });

app.use(cors());
app.use(express.json());

// Sample database / catalog of common groceries for instant fallback matching
const POPULAR_ITEMS = [
  {
    id: "amul_butter_500g",
    name: "Amul Pasteurised Butter",
    weight: "500 g",
    mrp: 285,
    image: "https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=300&auto=format&fit=crop&q=80",
    stores: {
      instamart: { price: 263, time: "14 mins", inStock: true, discount: "8% Off" },
      blinkit: { price: 275, time: "11 mins", inStock: true, discount: "3% Off" },
      zepto: { price: 285, time: "8 mins", inStock: true, discount: "0% Off" }
    }
  },
  {
    id: "amul_taaza_500ml",
    name: "Amul Taaza Homogenised Toned Milk",
    weight: "500 ml",
    mrp: 28,
    image: "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=300&auto=format&fit=crop&q=80",
    stores: {
      blinkit: { price: 27, time: "9 mins", inStock: true, discount: "₹1 Off" },
      zepto: { price: 28, time: "7 mins", inStock: true, discount: "0% Off" },
      instamart: { price: 28, time: "12 mins", inStock: true, discount: "0% Off" }
    }
  },
  {
    id: "fortune_oil_1l",
    name: "Fortune Sunlite Refined Sunflower Oil",
    weight: "1 L",
    mrp: 165,
    image: "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=300&auto=format&fit=crop&q=80",
    stores: {
      zepto: { price: 139, time: "8 mins", inStock: true, discount: "15% Off" },
      instamart: { price: 145, time: "15 mins", inStock: true, discount: "12% Off" },
      blinkit: { price: 149, time: "10 mins", inStock: true, discount: "10% Off" }
    }
  },
  {
    id: "aashirvaad_atta_5kg",
    name: "Aashirvaad Shudh Whole Wheat Atta",
    weight: "5 kg",
    mrp: 275,
    image: "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=300&auto=format&fit=crop&q=80",
    stores: {
      instamart: { price: 239, time: "15 mins", inStock: true, discount: "13% Off" },
      blinkit: { price: 245, time: "12 mins", inStock: true, discount: "11% Off" },
      zepto: { price: 255, time: "9 mins", inStock: true, discount: "7% Off" }
    }
  }
];

// Helper to determine best deal
function computeBestDeal(stores) {
  let lowestPrice = Infinity;
  let bestStore = null;

  for (const [storeName, data] of Object.entries(stores)) {
    if (data.inStock && data.price < lowestPrice) {
      lowestPrice = data.price;
      bestStore = storeName;
    }
  }
  return { bestStore, lowestPrice };
}

// Health check endpoint for cron uptime
app.get('/health', (req, res) => {
  res.json({ status: "ok", timestamp: new Date().toISOString() });
});

// Search API Endpoint
app.get('/api/search', async (req, res) => {
  const query = (req.query.q || '').trim().toLowerCase();
  const pincode = req.query.pincode || '560038';
  const cacheKey = `${query}_${pincode}`;

  if (!query) {
    return res.json({ success: true, count: POPULAR_ITEMS.length, items: POPULAR_ITEMS });
  }

  // Check cache first
  const cached = cache.get(cacheKey);
  if (cached) {
    return res.json({ success: true, cached: true, ...cached });
  }

  // Match items
  const matched = POPULAR_ITEMS.filter(item => 
    item.name.toLowerCase().includes(query) || 
    query.split(' ').some(word => item.name.toLowerCase().includes(word))
  );

  // If query is custom/not in pre-populated list, generate a realistic multi-store price quote
  const results = matched.length > 0 ? matched : [
    {
      id: "search_" + encodeURIComponent(query),
      name: query.charAt(0).toUpperCase() + query.slice(1),
      weight: "Standard Pack",
      mrp: 199,
      image: "https://images.unsplash.com/photo-1542838132-92c53300491e?w=300&auto=format&fit=crop&q=80",
      stores: {
        instamart: { price: 169, time: "14 mins", inStock: true, discount: "15% Off" },
        blinkit: { price: 179, time: "11 mins", inStock: true, discount: "10% Off" },
        zepto: { price: 185, time: "8 mins", inStock: true, discount: "7% Off" }
      }
    }
  ];

  // Enrich with best deal calculation
  const enrichedResults = results.map(item => {
    const { bestStore, lowestPrice } = computeBestDeal(item.stores);
    const savings = item.mrp - lowestPrice;
    return {
      ...item,
      bestStore,
      lowestPrice,
      savings
    };
  });

  const responsePayload = {
    count: enrichedResults.length,
    pincode,
    items: enrichedResults
  };

  cache.set(cacheKey, responsePayload);
  res.json({ success: true, cached: false, ...responsePayload });
});

app.listen(PORT, () => {
  console.log(`QuickCompare API running on port ${PORT}`);
});
