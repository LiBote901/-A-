#!/usr/bin/env python3
"""
大A人形机器人投研看板 — FastAPI 后端服务
启动: python app.py  →  http://localhost:8080
"""
import json
import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "data")

def load_json(name):
    with open(os.path.join(DATA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)

# 启动时加载全部数据至内存
print("Loading data...")
chain_data = load_json("chain_layers.json")
companies_data = load_json("companies.json")
milestones_data = load_json("milestones.json")
valuation_data = load_json("oem_shipments.json")
risks_data = load_json("risks.json")
sources_data = load_json("sources.json")
print(f"  chain: {len(chain_data['layers'])} layers")
print(f"  companies: {len(companies_data)} companies")
print(f"  milestones: {len(milestones_data)} milestones")
print(f"  oems: {len(valuation_data['oems'])} oems")
print(f"  risks: {len(risks_data['matrix'])} risk items")
print("Data loaded.\n")

app = FastAPI(title="A-Share Humanoid Robot Dashboard", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/api/chain")
def get_chain():
    return chain_data

@app.get("/api/companies")
def get_companies():
    return companies_data

@app.get("/api/companies/{company_id}")
def get_company(company_id: str):
    for c in companies_data:
        if c["id"] == company_id:
            return c
    return {"error": "not found"}

@app.get("/api/milestones")
def get_milestones():
    return milestones_data

@app.get("/api/valuation")
def get_valuation():
    return valuation_data

@app.get("/api/risks")
def get_risks():
    return risks_data

@app.get("/api/sources")
def get_sources():
    return sources_data

@app.get("/api/live-stocks")
def get_live_stocks():
    """获取31只A股标的实时估值数据(缓存30分钟)"""
    try:
        from live_data import get_all_stocks
        data = get_all_stocks()
        return data
    except Exception as e:
        return {"error": str(e)}

# Static files (must be last)
app.mount("/", StaticFiles(directory=os.path.join(BASE, "static"), html=True), name="static")

if __name__ == "__main__":
    import uvicorn, sys, os
    port = int(os.environ.get("PORT", 8080))  # Railway/Render 通过 PORT 环境变量指定
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        port = int(sys.argv[1])
    host = "0.0.0.0"
    print(f"Starting server at http://{host}:{port}")
    uvicorn.run(app, host=host, port=port)
