"""
HZLabs Showroom — FastAPI Application

Single FastAPI app serving 20+ demo dashboards for client showcase.
All data is generated (Faker) except for a few real-data dashboards.
"""

import os
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from faker import Faker

# ─── App Setup ───
BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title="HZLabs Showroom", version="0.1.0")

# Static files
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

# Templates
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
templates.env.globals["now"] = datetime.now

fake = Faker()

# ─── Demo Registry ───
# Each demo: name, description, path, icon, tech, live (real data), route
DEMOS = [
    {
        "name": "Brand Dashboards",
        "description": "Real-time analytics across 8+ brands — traffic, revenue, content performance, and growth metrics. Live data.",
        "path": "/brands",
        "full_url": "hzlabs.online/brands",
        "icon": "📊",
        "tech": "FastAPI + SQLite",
        "live": True,
        "route": "brands",
    },
    {
        "name": "Polymarket Intelligence",
        "description": "Live prediction market data, trending markets, volume analytics, and position tracking. Real data.",
        "path": "/polymarket",
        "full_url": "hzlabs.online/polymarket",
        "icon": "🎲",
        "tech": "FastAPI + API",
        "live": True,
        "route": "polymarket",
    },
    {
        "name": "Mission Control",
        "description": "Central operations dashboard — task tracking, automation status, team metrics, and system health.",
        "path": "/mission",
        "full_url": "hzlabs.online/mission",
        "icon": "🎯",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "mission",
    },
    {
        "name": "Threads Radar",
        "description": "Social listening radar for Threads — track mentions, trends, competitors, and engagement in real-time.",
        "path": "/radar",
        "full_url": "hzlabs.online/radar",
        "icon": "📡",
        "tech": "Python + CDP",
        "live": False,
        "route": "radar",
    },
    {
        "name": "ORIXEN Hub",
        "description": "Business hub — finances, inventory, team management, and operational dashboards for retail operations.",
        "path": "/orixen",
        "full_url": "hzlabs.online/orixen",
        "icon": "☕",
        "tech": "React + FastAPI",
        "live": False,
        "route": "orixen",
    },
    {
        "name": "Content Command",
        "description": "Content operations center — schedule, publish, track performance across all platforms from one place.",
        "path": "/contentcmd",
        "full_url": "hzlabs.online/contentcmd",
        "icon": "✍️",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "contentcmd",
    },
    {
        "name": "Outreach Platform",
        "description": "Automated outreach engine — email sequences, lead scoring, follow-up automation, and conversion tracking.",
        "path": "/outreach",
        "full_url": "hzlabs.online/outreach",
        "icon": "📨",
        "tech": "FastAPI + SMTP",
        "live": False,
        "route": "outreach",
    },
    {
        "name": "Leads MXL",
        "description": "Local lead generation platform for Mexicali/BC — scrape, qualify, and manage B2B prospects.",
        "path": "/leads",
        "full_url": "hzlabs.online/leads",
        "icon": "🔍",
        "tech": "Python + Scraping",
        "live": False,
        "route": "leads",
    },
    {
        "name": "P2P Platform",
        "description": "Peer-to-peer transaction dashboard — monitor trades, volume, user activity, and market depth.",
        "path": "/p2p",
        "full_url": "hzlabs.online/p2p",
        "icon": "🔄",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "p2p",
    },
    {
        "name": "P2P Multi",
        "description": "Multi-market P2P aggregator — compare rates across platforms, arbitrage detection, and alerts.",
        "path": "/p2p-multi",
        "full_url": "hzlabs.online/p2p-multi",
        "icon": "⚡",
        "tech": "FastAPI + APIs",
        "live": False,
        "route": "p2p_multi",
    },
    {
        "name": "Crypto Brains",
        "description": "Crypto market intelligence — portfolio tracking, market analysis, alerts, and trading signals.",
        "path": "/crypto",
        "full_url": "hzlabs.online/crypto",
        "icon": "₿",
        "tech": "FastAPI + APIs",
        "live": False,
        "route": "crypto",
    },
    {
        "name": "Content Pipeline",
        "description": "End-to-end content pipeline — from ideation to publishing, with version control and approval flows.",
        "path": "/pipeline",
        "full_url": "hzlabs.online/pipeline",
        "icon": "📝",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "pipeline",
    },
    {
        "name": "Expand Grow Sales",
        "description": "Sales command center — pipeline tracking, deal stages, revenue forecasting, and team performance.",
        "path": "/expand",
        "full_url": "hzlabs.online/expand",
        "icon": "📈",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "expand",
    },
    {
        "name": "Swapital",
        "description": "Asset swapping and exchange platform — rate comparison, swap execution, and portfolio rebalancing.",
        "path": "/swapital",
        "full_url": "hzlabs.online/swapital",
        "icon": "💱",
        "tech": "FastAPI + APIs",
        "live": False,
        "route": "swapital",
    },
    {
        "name": "Portfolio Tracker",
        "description": "Multi-asset portfolio tracker — investments, ROI calculations, diversification analysis, and reporting.",
        "path": "/portfolio",
        "full_url": "hzlabs.online/portfolio",
        "icon": "💼",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "portfolio",
    },
    {
        "name": "NoteRandom",
        "description": "Randomized note-taking and ideation tool — capture, shuffle, connect ideas with AI-assisted clustering.",
        "path": "/noterandom",
        "full_url": "hzlabs.online/noterandom",
        "icon": "📓",
        "tech": "FastAPI + SQLite",
        "live": False,
        "route": "noterandom",
    },
    {
        "name": "Vault Editor",
        "description": "Markdown content editor — collaborative editing, version history, and multi-format export. Platform demo.",
        "path": "/vault",
        "full_url": "hzlabs.online/vault",
        "icon": "🔐",
        "tech": "FastAPI + Markdown",
        "live": False,
        "route": "vault",
    },
    {
        "name": "Traffic Dashboard",
        "description": "Web traffic analytics — real-time visitors, page views, source tracking, and conversion funnels.",
        "path": "/traffic",
        "full_url": "hzlabs.online/traffic",
        "icon": "🚦",
        "tech": "FastAPI + Analytics",
        "live": False,
        "route": "traffic",
    },
    {
        "name": "Digital Empire Builder",
        "description": "Strategy game — build and manage your digital business empire. Resource management, team building, market domination.",
        "path": "/empire",
        "full_url": "hzlabs.online/empire",
        "icon": "👑",
        "tech": "HTML + JS",
        "live": False,
        "route": "empire",
    },
]

# ─── Routes ───

@app.get("/", response_class=HTMLResponse)
async def landing(request: Request):
    return templates.TemplateResponse(
        "index.html", {"request": request, "demos": DEMOS}
    )

@app.get("/brands", response_class=HTMLResponse)
async def brands_dashboard(request: Request):
    data = generate_brands_data()
    return templates.TemplateResponse(
        "dashboards/brands.html", {"request": request, "data": data, "demos": DEMOS}
    )

@app.get("/polymarket", response_class=HTMLResponse)
async def polymarket_dashboard(request: Request):
    data = generate_polymarket_data()
    return templates.TemplateResponse(
        "dashboards/polymarket.html", {"request": request, "data": data, "demos": DEMOS}
    )


# ─── Generic Dashboard Generator ───
# All other dashboards use the same generic template with seed data.

async def generic_dashboard(request: Request, demo_key: str, template: str = "dashboards/generic.html"):
    demo = next((d for d in DEMOS if d["route"] == demo_key), None)
    if not demo:
        return HTMLResponse("Not found", status_code=404)
    data = generate_generic_data(demo["name"])
    return templates.TemplateResponse(
        template, {"request": request, "demo": demo, "data": data, "demos": DEMOS}
    )


# Register generic routes dynamically
GENERIC_DASHBOARDS = [
    "mission", "radar", "orixen", "contentcmd", "outreach",
    "leads", "p2p", "p2p_multi", "crypto", "pipeline",
    "expand", "swapital", "portfolio", "noterandom", "vault",
    "traffic", "empire",
]

for route_name in GENERIC_DASHBOARDS:
    # Create a closure to capture route_name
    async def _handler(request: Request, _rn=route_name):
        return await generic_dashboard(request, _rn)

    app.get(f"/{route_name.replace('_', '-')}", response_class=HTMLResponse)(_handler)
    # Also add without hyphens for _ routes
    if "_" in route_name:
        app.get(f"/{route_name}", response_class=HTMLResponse)(_handler)


# ─── Seed Data Generators ───

def generate_brands_data():
    """Generate brand analytics data (simulating real brand data)."""
    brands_names = [
        "Henry Zarak", "HzK Pro", "TCG Cards", "ORIXEN Coffee",
        "Expand Grow", "Swapital", "Crypto Brains", "Moon Vibes",
        "BNKR", "Phoenix Squad"
    ]
    brands = []
    total_revenue = 0
    total_views = 0
    total_leads = 0
    for name in brands_names:
        revenue = round(random.uniform(500, 25000), 2)
        views = random.randint(1000, 50000)
        leads = random.randint(10, 500)
        growth = round(random.uniform(-5, 35), 1)
        brands.append({
            "name": name,
            "revenue": revenue,
            "views": views,
            "leads": leads,
            "growth": growth,
            "status": random.choice(["growing", "stable", "scaling"]),
        })
        total_revenue += revenue
        total_views += views
        total_leads += leads

    recent = []
    for i in range(10):
        recent.append({
            "date": (datetime.now() - timedelta(days=i)).strftime("%b %d"),
            "brand": random.choice(brands_names),
            "event": random.choice([
                "New content published", "Campaign launched",
                "Revenue milestone", "Lead spike detected",
                "New integration deployed", "Traffic peak",
            ]),
            "impact": random.choice(["high", "medium", "low"]),
        })

    return {
        "brands": brands,
        "total_brands": len(brands),
        "total_revenue": round(total_revenue, 2),
        "total_views": total_views,
        "total_leads": total_leads,
        "avg_growth": round(sum(b["growth"] for b in brands) / len(brands), 1),
        "recent_activity": recent,
    }


def generate_polymarket_data():
    """Generate Polymarket-like prediction market data."""
    markets = []
    categories = ["Crypto", "Politics", "Sports", "Economics", "Tech", "Science"]
    for _ in range(12):
        markets.append({
            "title": fake.sentence(nb_words=6).rstrip("."),
            "category": random.choice(categories),
            "volume": round(random.uniform(10000, 5000000), 2),
            "price": round(random.uniform(0.01, 0.99), 2),
            "change_24h": round(random.uniform(-15, 15), 2),
            "liquidity": round(random.uniform(50000, 2000000), 2),
            "traders": random.randint(50, 5000),
        })

    return {
        "markets": markets,
        "total_volume": round(sum(m["volume"] for m in markets), 2),
        "active_markets": len(markets),
        "total_traders": sum(m["traders"] for m in markets),
        "top_category": max(set(categories), key=categories.count),
        "categories": categories,
    }


def generate_generic_data(demo_name: str):
    """Generate generic seed data for any dashboard."""
    kpis = [
        {"label": "Total Users", "value": fake.random_int(500, 50000), "change": f"+{random.randint(2, 25)}%"},
        {"label": "Active Today", "value": fake.random_int(50, 5000), "change": f"+{random.randint(1, 15)}%"},
        {"label": "Revenue (MTD)", "value": f"${fake.random_int(5000, 150000):,}", "change": f"+{random.randint(3, 30)}%"},
        {"label": "Growth Rate", "value": f"{random.uniform(1, 35):.1f}%", "change": f"+{random.randint(1, 10)}%"},
    ]

    items = []
    for _ in range(15):
        items.append({
            "name": fake.company() if random.random() > 0.5 else fake.catch_phrase(),
            "status": random.choice(["active", "pending", "completed", "paused"]),
            "value": round(random.uniform(100, 50000), 2),
            "date": fake.date_between(start_date="-30d", end_date="today").strftime("%b %d, %Y"),
            "owner": fake.name(),
            "priority": random.choice(["high", "medium", "low"]),
        })

    return {
        "kpis": kpis,
        "items": items,
        "total_items": len(items),
        "demo_name": demo_name,
    }


# ─── Health ───
@app.get("/api/health")
async def health():
    return {"status": "ok", "demos": len(DEMOS)}


# ─── Main (for local dev) ───
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.index:app", host="0.0.0.0", port=8120, reload=True)
