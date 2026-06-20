#!/usr/bin/env python3
"""A股实时估值数据: PE/PB/PEG/EV_EBITDA | 腾讯+东方财富 | 30min缓存"""
import json, os, time, urllib.request

CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "live_cache.json")
CACHE_TTL = 1800

STOCKS = {
    "688017":"绿的谐波","601689":"拓普集团","688698":"伟创电气","688716":"中研股份",
    "002048":"宁波华翔","301413":"安培龙","605488":"福莱新材","300124":"汇川技术",
    "603728":"鸣志电器","300503":"昊志机电","603662":"柯力传感","300007":"汉威科技",
    "688400":"凌云光","920491":"奥迪威","300354":"东华测试","002886":"沃特股份",
    "301076":"新瀚新材","002050":"三花智控","002126":"银轮股份","002850":"科达利",
    "603009":"北特科技","603667":"五洲新春","002472":"双环传动","601100":"恒立液压",
    "603809":"豪能股份","002979":"雷赛智能","688160":"步科股份","003025":"思进智能",
    "300809":"华辰装备","003017":"大洋生物","003021":"兆威机电","301550":"斯菱智驱"
}

def _f(v):
    if v is None or v=="" or v=="-" or v=="None": return None
    try: return float(v)
    except: return None

def _tx(code):
    if code.startswith("60") or code.startswith("688"): return "sh"+code
    if code.startswith("92"): return "bj"+code
    return "sz"+code

def _em(code):
    return "1" if (code.startswith("60") or code.startswith("688")) else "0"

def fetch():
    codes = list(STOCKS.keys())

    # 1. Tencent real-time
    tx_url = "http://qt.gtimg.cn/q=" + ",".join(_tx(c) for c in codes)
    tx = {}
    try:
        req = urllib.request.Request(tx_url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            for line in r.read().decode("gbk").strip().split("\n"):
                if '="' not in line: continue
                try:
                    f = line.split('="',1)[1].rstrip('";\n').split("~")
                    if len(f)<50: continue
                    tx[f[2]] = {"price":_f(f[3]),"change":_f(f[32]),"pe":_f(f[39]),
                        "pb":_f(f[46]),"mcap":_f(f[45]),"hi52":_f(f[41]),"lo52":_f(f[42])}
                except: pass
    except Exception as e: print(f"Tencent err: {e}")

    # 2. Eastmoney batch (growth + financials)
    em = {}
    try:
        secids = ",".join(f"{_em(c)}.{c}" for c in codes)
        url = f"http://push2.eastmoney.com/api/qt/ulist.np/get?fltt=2&secids={secids}&fields=f9,f12,f20,f23,f37,f38,f39,f40,f45,f48,f49,f50,f55,f57"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            for row in (json.loads(r.read().decode("utf-8")).get("data") or {}).get("diff") or []:
                c = row.get("f12","")
                em[c] = {
                    "growth":_f(str(row.get("f49",""))),
                    "rev_g":_f(str(row.get("f48",""))),
                    "eps":_f(str(row.get("f38",""))),
                    "roe":_f(str(row.get("f37",""))),
                    "profit":_f(str(row.get("f39",""))),
                    "revenue":_f(str(row.get("f40",""))),
                    "oper":_f(str(row.get("f45",""))),
                    "assets":_f(str(row.get("f50",""))),
                    "liab":_f(str(row.get("f55",""))),
                }
    except Exception as e: print(f"Eastmoney err: {e}")

    # 3. Merge + compute
    results = []
    for code, name in STOCKS.items():
        t = tx.get(code,{})
        e = em.get(code,{})
        pe = t.get("pe")
        pb = t.get("pb")
        mc = t.get("mcap")
        gr = e.get("growth")

        # PEG
        peg = None
        if pe and pe>0 and gr and gr>0: peg = round(pe/gr, 2)

        # EV/EBITDA
        ev_ebitda = None
        op = e.get("oper")
        li = e.get("liab")
        if mc and op and op>0:
            evv = mc*1e8 + (li or 0)
            eb = op
            if evv>0 and eb>0: ev_ebitda = round(evv/eb, 1)

        results.append({
            "code":code,"name":name,"price":t.get("price"),"change_pct":t.get("change"),
            "pe_ttm":pe,"pb":pb,"peg":peg,"ev_ebitda":ev_ebitda,
            "market_cap":mc,"float_cap":mc,
            "high_52w":t.get("hi52"),"low_52w":t.get("lo52"),
            "net_profit_growth":gr,"revenue_growth":e.get("rev_g"),
            "eps":e.get("eps"),"roe":e.get("roe")
        })

    # Cache
    os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
    with open(CACHE_FILE,"w",encoding="utf-8") as f:
        json.dump({"ts":time.time(),"data":results}, f, ensure_ascii=False, indent=2)
    return results

def get_all_stocks(force_refresh=False):
    if not force_refresh and os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE,"r",encoding="utf-8") as f:
                c = json.load(f)
            if time.time()-c.get("ts",0) < CACHE_TTL:
                return c["data"]
        except: pass
    return fetch()

if __name__ == "__main__":
    data = get_all_stocks(force_refresh=True)
    ev=sum(1 for d in data if d.get("ev_ebitda") is not None)
    peg=sum(1 for d in data if d.get("peg") is not None)
    print(f"PEG:{peg}/32 EV/EBITDA:{ev}/32")
    for d in sorted(data,key=lambda x:x.get("pe_ttm")or 999)[:8]:
        print(f"  {d['code']} {d['name']:<6} PE={d['pe_ttm']} PB={d['pb']} PEG={d['peg']} EV_EBITDA={d['ev_ebitda']}")
