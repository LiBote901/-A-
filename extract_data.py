#!/usr/bin/env python3
"""从已有MD成果提取结构化JSON数据，供投研看板使用。"""
import json
import os

BASE = r"C:\Users\17009\Desktop\test"
OUT_DIR = os.path.join(BASE, "人形机器人投研看板", "data")
os.makedirs(OUT_DIR, exist_ok=True)

def save(name, data):
    path = os.path.join(OUT_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    if isinstance(data, list):
        print(f"  [OK] {name} ({len(data)} items)")
    else:
        print(f"  [OK] {name}")

# ============================================================
# 1. chain_layers.json — 产业链9层
# ============================================================
def build_chain_layers():
    return {
        "layers": [
            {
                "id": 0, "name": "终端场景", "short_name": "应用层",
                "domestic_rate": None, "value_share": None,
                "description": "近期(2026-27)：汽车制造/3C电子/仓储物流 | 中期(2027-28)：精密装配/商业服务/医疗护理 | 远期(2028+)：家庭服务/ToC",
                "bottleneck_locks": [],
                "companies": []
            },
            {
                "id": 1, "name": "整机/OEM", "short_name": "本体",
                "domestic_rate": 74, "value_share": None,
                "description": "2025年全球出货~1.5万台（中国占74%）。宇树(5,500+台/32.4%)、智元(5,168台/35.2%)双寡头，合计67.7%。优必选(港股,19.8亿营收/-7亿净利)、乐聚(IPO中)、特斯拉(<1000台试产)、Figure(150台)。一级融资370亿+（同比+221%），30+家启动IPO",
                "bottleneck_locks": ["AI能力决定OEM天花板", "盈利普遍未验证（宇树除外）", "当前出货78%为商演/教育/数采，工业仅9%"],
                "companies": ["宇树科技(IPO中,扣非净利5.9亿)", "智元机器人(借壳上纬新材63.6%)", "优必选(港股)", "乐聚(IPO中)", "银河通用(估值225亿)", "星动纪元", "千寻智能", "特斯拉", "Figure AI"]
            },
            {
                "id": 2, "name": "具身大脑", "short_name": "AI/软件",
                "domestic_rate": None, "value_share": None,
                "description": "VLA大模型（分层式 vs 端到端）| 世界模型(WAM) | 数据采集与训练基础设施 | 开发者生态。当前主流商用~4B参数，Scaling Law临界门槛约7B。智元AgiBot World首个百万真机数据集已开源",
                "bottleneck_locks": ["7B参数Scaling Law待验证", "真机数据采集成本高($100-300/条)", "Sim-to-Real鸿沟", "具身大脑龙头均非上市(银河通用225亿/千寻200亿)"],
                "companies": ["银河通用(225亿估值,GraspVLA)", "千寻智能(200亿,Spirit v1)", "智元(GO-1/ViLLA架构)", "宇树(UnifoLM-WMA开源)", "星动纪元(ERA-42端到端)"]
            },
            {
                "id": 3, "name": "执行器/关节", "short_name": "执行器",
                "domestic_rate": 45, "value_share": 49,
                "description": "占整机成本49%。旋转执行器(无框力矩电机+减速器+编码器+力传感器) | 线性执行器(行星滚柱丝杠+无框力矩电机) | 灵巧手(空心杯电机+微型丝杠/腱绳+触觉传感器+控制算法)",
                "bottleneck_locks": ["灵巧手传动方案未收敛(丝杠/腱绳/链条3种并行)", "空心杯绕线机进口依赖(瑞士Meteor/日本田中精机)", "执行器Tier1竞争格局初现(拓普/三花/蓝思)"],
                "companies": ["拓普集团(50亿投资/30万套产能/已批量供货)", "三花智控(38亿机器人基地)", "伟创电气(合资矩阵:伟达立+依智灵巧+泰国)", "雷赛智能(无框30万台+空心杯12万台产能)", "兆威机电(灵巧手ZWHAND全球首创指关节内置)"]
            },
            {
                "id": 4, "name": "精密传动部件", "short_name": "传动",
                "domestic_rate": 20, "value_share": 24,
                "description": "行星滚柱丝杠(单机~14根) — 国产化率~20%，最卡脖子 | 谐波/行星/RV/摆线针轮减速器 | 轴承/陶瓷球(5.5% BOM) | 齿轮/MIM粉末冶金件",
                "bottleneck_locks": ["丝杠连环锁: 成品+冷锻滚压机(宝飞螺/肯尼福进口)+模具设计+PEEK高端料四重约束"],
                "companies": ["绿的谐波(50万台产能,42.52万台销量,L1-L2客户验证)", "北特科技(昆山+泰国工厂建设中)", "五洲新春(反向式丝杠小批量订单+EPS定点)", "豪能股份(差速器500万套→1000万套规划)", "恒立液压(T链丝杠预期)", "双环传动(T链齿轮)", "斯菱智驱(海外产能布局)"]
            },
            {
                "id": 5, "name": "传感器", "short_name": "传感器",
                "domestic_rate": 10, "value_share": 15,
                "description": "视觉(31%传感器BOM/7200元) | 六维力/力矩(26%/6000元,国产化率<10%) | 触觉/电子皮肤(13%/3000元,6种方案未收敛) | 编码器/IMU(40%国产化率)",
                "bottleneck_locks": ["六维力龙头非上市(坤维/蓝点>70%市占率)", "电子皮肤6种方案未收敛", "高端MEMS传感器芯片进口依赖"],
                "companies": ["安培龙(力传感器0.2亿/定增50万产能)", "福莱新材(L1级:10万套→灵心巧手)", "汉威科技(电子皮肤小批量供货)", "凌云光(元客视界Fzmotion动捕)", "柯力传感(参股他山科技+猿声科技)", "奥迪威(机器人传感器1.1亿+收入)", "坤维科技(非上市,人形+协作>70%市占)", "蓝点触控(非上市,人形72.6%市占)", "他山科技(非上市,全球触觉>80%市占)"]
            },
            {
                "id": 6, "name": "电机与驱动", "short_name": "电机",
                "domestic_rate": 35, "value_share": None,
                "description": "无框力矩电机(关节主流,步科45%市占) | 空心杯电机(灵巧手,Maxon45%+Faulhaber22%主导全球) | 轴向磁通(大关节远期,5大量产难题) | 伺服驱动/PLC(汇川27%市占)",
                "bottleneck_locks": ["空心杯绕线工艺设备(瑞士Meteor/日本田中精机垄断)", "轴向磁通5大量产难题(电磁计算/工艺精度/散热/自动化/材料)"],
                "companies": ["步科股份(无框力矩45%市占,第四代)", "雷赛智能(空心杯12万台/无框30万台产能)", "伟创电气(唯一四类电机全覆盖)", "汇川技术(伺服27%市占,后发平台型)", "德昌股份(扭矩密度15Nm/kg)", "昊志机电(ABB谐波供应商+六维力突破)", "鸣志电器(空心杯电机)"]
            },
            {
                "id": 7, "name": "材料与耗材", "short_name": "材料",
                "domestic_rate": 32, "value_share": 5,
                "description": "PEEK(单机4-5kg→100万台=1万吨需求) | UHMWPE(腱绳用超高分子量聚乙烯纤维) | 碳纤维/CF-PEEK | 金属粉末(MIM用钛合金/钨基合金) | TPU弹性体(仿真皮肤) | 稀土永磁(钕铁硼)",
                "bottleneck_locks": ["PEEK高端料(医疗/航空级)进口依存度75%", "PEEK产能爬坡~7年(中试→满产)", "产能利用率仅~55%: 能做≠能卖"],
                "companies": ["中研股份(5000L反应釜全球第2家,1000吨/89种牌号,III类医疗器械证)", "沃特股份(改性塑料平台+PAEK布局)", "新瀚新材(DFBP氟酮龙头2500+1500吨)", "兴福新材(PEEK中间体4900吨/全球45%)", "凯盛新材(PEKK竞品材料)", "大洋生物(氟酮→PEEK全产业链切入)"]
            },
            {
                "id": 8, "name": "制造工艺与设备", "short_name": "设备",
                "domestic_rate": None, "value_share": None,
                "description": "冷锻/螺纹滚压(C3精度,效率提高近10倍,成本降30-50%) | 精密磨削(减速器/丝杠精加工) | MIM/金属粉末注射成型 | 丝网印刷(电子皮肤制造) | 3D打印 | 检测量测",
                "bottleneck_locks": ["C5+精度冷锻滚压机严重依赖进口(宝飞螺/肯尼福/伊瓦格)", "精密冷锻模具设计能力不足"],
                "companies": ["思进智能(A股首家冷成形装备上市公司)", "恒锋工具(冷挤压成型刀具市占率第一)", "新坐标(冷锻全产业链:材料+模具+设备+产品)", "精锻科技(乘用车冷锻龙头→切入丝杠样品)", "华辰装备(轧辊磨床龙头→布局人形机器人磨床)"]
            }
        ]
    }

# ============================================================
# 2. companies.json — 核心个股五维评分+客户验证
# ============================================================
def build_companies():
    return [
        {
            "id": "lvde_xiebo", "name": "绿的谐波", "code": "688017",
            "layer_ids": [4],
            "layer_role": "谐波减速器龙头+行星滚柱丝杠突破+微型谐波(灵巧手)",
            "scores": {"card_point": 4, "substitution": 3, "demand": 5, "competitiveness": 5, "evidence": 5},
            "score_total": 4.3,
            "customer_level": "L2",
            "customer_note": "国际头部机器人客户批量交付；多家头部具身智能企业核心供应商",
            "facts": [
                {"text": "2025年谐波减速器销量42.52万台(+72.48%)，营收5.71亿元(+47.31%)", "source": "国信证券 20260526"},
                {"text": "年产50万台精密减速器已达产，新一代项目2025年启动", "source": "国信证券 20260526"},
                {"text": "突破反向行星滚柱丝杠，自研多项关键技术", "source": "国信证券 20260526"},
                {"text": "毛利率：49%(2018)→37%(2025)→34%(2026Q1)，价格压力持续", "source": "国信证券 20260526 + 群益证券 20260423"},
                {"text": "国内唯一同时覆盖谐波+机电一体化+丝杠三条产品线", "source": "国信证券 20260526"}
            ],
            "risks": ["毛利率持续下滑(37%→34%)，竞争加剧", "减速器国产化率~50%，非最紧缺环节", "谐波vs行星vs摆线方案未收敛"],
            "tracking": "季度毛利率拐点；行星滚柱丝杠客户验证进展",
            "market_data": {"revenue_2025": "5.71亿", "profit_2025": "1.24亿", "gross_margin": "34%(2026Q1)"}
        },
        {
            "id": "tuopu", "name": "拓普集团", "code": "601689",
            "layer_ids": [3],
            "layer_role": "T链执行器+灵巧手电机Tier1（IBS与执行器硬件架构一致）",
            "scores": {"card_point": 4, "substitution": 3, "demand": 4, "competitiveness": 5, "evidence": 4},
            "score_total": 4.0,
            "customer_level": "L2",
            "customer_note": "执行器+灵巧手电机已开始批量供货（特斯拉Tier1供应商，2016年起汽车端合作）",
            "facts": [
                {"text": "宁波机器人基地投资50亿元，2条产线已投产，年产能30万套电驱执行器", "source": "开源证券 20260125"},
                {"text": "2024年电驱系统收入仅0.13亿元(占总营收0.05%)，毛利率50.9%", "source": "开源证券 20260125"},
                {"text": "2025H1电驱系统收入0.08亿元，毛利率30.56%", "source": "开源证券 20260125"},
                {"text": "IBS线控制动→机器人执行器：硬件架构一致(电机+减速器+传感器+控制器)", "source": "开源证券 20260125"},
                {"text": "2024年总营收266亿元，归母净利润30.01亿元", "source": "开源证券 20260125"}
            ],
            "risks": ["机器人收入占比<0.1%，PE~40x已含期权溢价", "T链量产进度如延迟则溢价承压", "执行器竞争加剧(三花/蓝思/领益均在扩产)"],
            "tracking": "电驱系统季度收入何时突破1亿元（从样品到规模化的实质转折）",
            "market_data": {"revenue_2024": "266亿", "profit_2024": "30.01亿", "robot_rev_share": "0.05%", "pe_2026e": "~40x"}
        },
        {
            "id": "weichuang", "name": "伟创电气", "code": "688698",
            "layer_ids": [3, 6],
            "layer_role": "电机全品类(无框+轴向+空心杯+微型)+关节模组合资矩阵+灵巧手合资",
            "scores": {"card_point": 3, "substitution": 3, "demand": 3, "competitiveness": 4, "evidence": 2},
            "score_total": 3.0,
            "customer_level": "L6",
            "customer_note": "多家合资公司成立(科达利/盟立/银轮/开普勒/浙江荣泰)但尚未披露批量订单数据",
            "facts": [
                {"text": "唯一覆盖无框力矩+轴向磁通+空心杯+微型无框四类电机的上市企业", "source": "华泰证券 20260316"},
                {"text": "合资矩阵：伟达立(关节模组)+依智灵巧(灵巧手)+泰国合资(机电一体化)", "source": "国金证券 20260119"},
                {"text": "海外营收占比27%，行业领先", "source": "国金证券 20260119"},
                {"text": "与科达利(结构件)、盟立(减速器)、银轮(热管理)、开普勒(本体)、浙江荣泰(绝缘)深度绑定", "source": "国金证券 20260119 + 浙商证券 20260605"}
            ],
            "risks": ["合资≠订单，当前无L1-L4批量交付证据", "电机品类虽全但国产化率尚可(非最紧缺)", "竞争对手汇川/雷赛/步科各有差异化优势"],
            "tracking": "合资公司实际出货量+收入数据（伟达立/依智灵巧/泰国合资）",
            "market_data": {"overseas_rev_share": "27%"}
        },
        {
            "id": "zhongyan", "name": "中研股份", "code": "688716",
            "layer_ids": [7],
            "layer_role": "PEEK树脂龙头（全球第4家千吨级/第2家5000L反应釜）",
            "scores": {"card_point": 4, "substitution": 4, "demand": 4, "competitiveness": 4, "evidence": 4},
            "score_total": 4.0,
            "customer_level": "L4",
            "customer_note": "获III类医疗器械注册证（颅骨修复系统），与大博医疗/广州迈普再生合作",
            "facts": [
                {"text": "5000L反应釜（全球第2家），1000吨产能，89种规格牌号", "source": "华金证券 20250912"},
                {"text": "2025H1营收1.31亿(-2.1%)，归母净利润仅0.07亿(-59.89%)", "source": "华金证券 20250912"},
                {"text": "毛利率趋势：44.4%(2025H1)→目标53.6%(2027E，产品结构升级驱动)", "source": "华金证券 20250912"},
                {"text": "全球PEEK消费~1万吨(2024)，中国3904吨(CAGR 23.5%)，进口依存度75%", "source": "华金证券 PEEK行业报告"},
                {"text": "100万台人形机器人可拉动约1万吨PEEK需求（单机4-5kg）", "source": "华金证券 PEEK行业报告"}
            ],
            "risks": ["当前盈利能力极弱(H1仅0.07亿净利，同比-60%)", "产能利用率低(~55%)，能做≠能卖", "产能爬坡周期~7年（中试→满产），短期供给难以爆发"],
            "tracking": "PEEK高端牌号III类医疗器械认证进度(已有颅骨→拓展更多部位)；季度毛利率趋势",
            "market_data": {"revenue_h1_2025": "1.31亿", "profit_h1_2025": "0.07亿", "gross_margin": "44.4%(2025H1)"}
        },
        {
            "id": "ningbo_huaxiang", "name": "宁波华翔", "code": "002048",
            "layer_ids": [3],
            "layer_role": "智元本体代工+结构件（唯一有机器人实际收入的A股公司）",
            "scores": {"card_point": 2, "substitution": 1, "demand": 4, "competitiveness": 3, "evidence": 5},
            "score_total": 2.85,
            "customer_level": "L2",
            "customer_note": "2025年向智元交付1,198台全尺寸双足机器人，机器人收入0.25亿元（A股唯一可验证）",
            "facts": [
                {"text": "A股唯一披露机器人实际收入(0.25亿)+交付数量(1,198台)的公司", "source": "中泰证券 20260528"},
                {"text": "机器人毛利率仅11.63%（代工模式附加值低）", "source": "中泰证券 20260528"},
                {"text": "上海临港+浙江象山双产线，已建成千台级人形机器人稳定量产代工基地", "source": "中泰证券 20260528"},
                {"text": "与智元签三年期战略合作(六大板块:合资/装配/供应链/场景/基金/海外)", "source": "中泰证券 20260528 + 国金证券 20250626"},
                {"text": "以1欧元剥离欧洲6家子公司，一次性亏损9.42亿元(2025E净利润-52%)", "source": "中泰证券 20260528"}
            ],
            "risks": ["代工毛利率极低(11.63%)，商业模式天花板明显", "欧洲剥离后基数效应(2025利润-52%→2026E+241%)", "智元出货量增长如不及预期直接影响代工订单"],
            "tracking": "机器人季度收入增速+毛利率趋势；2026年万台代工目标兑现度",
            "market_data": {"revenue_2025": "261.86亿", "robot_rev_2025": "0.25亿", "robot_rev_share": "0.10%", "robot_gross_margin": "11.63%", "pe_2026e": "~16x"}
        },
        {
            "id": "anpeilong", "name": "安培龙", "code": "301413",
            "layer_ids": [5],
            "layer_role": "力传感器（一维→六维突破），汽车级批量量产能力已验证",
            "scores": {"card_point": 4, "substitution": 5, "demand": 2, "competitiveness": 3, "evidence": 3},
            "score_total": 3.4,
            "customer_level": "L5",
            "customer_note": "压力传感器已批量供货比亚迪/Stellantis/北美新能源客户；力传感器合作天机智能/埃斯顿",
            "facts": [
                {"text": "2025年压力传感器收入6.74亿元(+44%)，占总营收56.98%", "source": "华源证券 20260428"},
                {"text": "力传感器收入仅0.20亿元(占总营收1.7%)，产品已完成开发但批量应用仍需时间", "source": "华源证券 20260428"},
                {"text": "定增项目新增年产50万个力传感器产能(投资6,250万元)", "source": "华源证券 20260428"},
                {"text": "具备金属应变式+MEMS硅基应变片+玻璃微熔双技术路线（玻璃微熔打破国内产业化瓶颈）", "source": "华源证券 20260428"},
                {"text": "六维力传感器国产化率<10%，全球CR5仅38%（高度分散=国产有机会）", "source": "机器人大讲堂 20260521 + 华源证券 20260428"}
            ],
            "risks": ["六维力传感器仍处送样验证阶段(非批量交付)", "力传感器龙头坤维/蓝点均非上市(竞争格局不透明)", "泰国+美国产能扩张→海外经营风险"],
            "tracking": "六维力传感器送样→定点→批量突破；力传感器季度收入增速",
            "market_data": {"revenue_2025": "11.83亿", "profit_2025": "0.91亿", "gross_margin": "29.06%", "robot_rev_share": "1.7%"}
        },
        {
            "id": "fulei", "name": "福莱新材", "code": "605488",
            "layer_ids": [5],
            "layer_role": "电子皮肤压阻式路线，L1级批量交付验证(10万套)",
            "scores": {"card_point": 3, "substitution": 4, "demand": 3, "competitiveness": 3, "evidence": 4},
            "score_total": 3.3,
            "customer_level": "L1",
            "customer_note": "2026年2月与灵心巧手签署10万套触觉传感器采购协议（人形机器人触觉赛道最大单笔已知订单）",
            "facts": [
                {"text": "2026年2月与灵心巧手签署10万套触觉传感器采购协议", "source": "兴业证券 20260530"},
                {"text": "产品矩阵齐全：手指平面/全曲面/手掌三类电子皮肤", "source": "兴业证券 20260530"},
                {"text": "首条柔性传感器中试产线已建成投产", "source": "兴业证券 20260530"},
                {"text": "电子皮肤方案未收敛(压阻/电容/压电/光学/摩擦电/电磁6种并行)", "source": "兴业证券 20260530"},
                {"text": "海外电子皮肤价格约为国内7倍——高端差距仍大", "source": "兴业证券 20260530"}
            ],
            "risks": ["电子皮肤收入占比未披露", "技术路线未收敛(压阻式可能被替代)", "当前订单集中于灵心巧手单一客户"],
            "tracking": "第二批量产订单(除灵心巧手外的新客户)；电子皮肤季度出货量",
            "market_data": {}
        }
    ]

# ============================================================
# 3. milestones.json — 10个关键拐点信号
# ============================================================
def build_milestones():
    return [
        {
            "id": "optimus_v3",
            "name": "特斯拉Optimus V3发布+性能实测",
            "status": "approaching",
            "description": "对技术路线收敛的关键验证——V3的性能表现将影响全产业链估值锚。执行器数量从Gen2.5的34个激增至100个",
            "history": [
                {"date": "2026-Q1", "event": "V3预计年中发布，弗里蒙特工厂启动产线改造", "source": "招商证券 20251223"},
                {"date": "2026-05", "event": "弗里蒙特工厂改造开始，首批产线目标100万台/年。AI5推理芯片完成tape out", "source": "国信证券 20260506"}
            ]
        },
        {
            "id": "yushu_ipo",
            "name": "宇树科技科创板IPO完成",
            "status": "approaching",
            "description": "人形机器人第一股，2025年扣非净利5.9亿（唯一盈利本体）。上市将为全产业链提供二级市场估值锚",
            "history": [
                {"date": "2026-03-20", "event": "科创板IPO申请获受理，拟募资42.02亿元", "source": "万联证券 20260601"},
                {"date": "2026-06-01", "event": "IPO上会（2025年营收~17亿/扣非净利~5.9亿/毛利率60%）", "source": "万联证券 20260601"}
            ]
        },
        {
            "id": "auto_100_units",
            "name": "汽车制造百台级稳定部署案例",
            "status": "pending",
            "description": "从实验室到产线的临界点——对全行业融资环境有决定性影响。当前工业场景仅占出货9.2%",
            "history": [
                {"date": "2025", "event": "工业制造场景仅占出货量9.2%（vs商演36.8%+科研24.6%+数采17.0%）", "source": "国金证券 20260501"},
                {"date": "2026-Q1", "event": "尚未有公开的百台级汽车产线稳定部署案例", "source": "招商证券 20251223"}
            ]
        },
        {
            "id": "six_axis_validation",
            "name": "六维力传感器国产通过头部OEM验证",
            "status": "approaching",
            "description": "传感器国产替代加速信号。当前国产化率<10%，坤维/蓝点市占率>70%（均非上市）",
            "history": [
                {"date": "2026", "event": "柯力传感六维力传感器送样验证中（智元链）", "source": "浙商证券 20260328"},
                {"date": "2026", "event": "安培龙力传感器合作天机智能、埃斯顿，定增50万产能建设中", "source": "华源证券 20260428"}
            ]
        },
        {
            "id": "eskin_standard",
            "name": "电子皮肤标准化协议出台",
            "status": "pending",
            "description": "触觉传感从百家争鸣到方案收敛。6种方案并行，压阻式产业化优势最突出",
            "history": [
                {"date": "2026-05", "event": "工信部《人形机器人与具身智能标准体系(2026版)》规划300+项标准", "source": "机器人大讲堂 20260521"},
                {"date": "2026-06", "event": "触觉传感标准化协议尚未单独出台", "source": "兴业证券 20260530"}
            ]
        },
        {
            "id": "cost_150k",
            "name": "单台整机成本突破15万元",
            "status": "pending",
            "description": "ROI<3年商业可行门槛。当前全尺寸双足16.8-60万元，灵巧手成本占大头(当前~8万→远期~0.75万)",
            "history": [
                {"date": "2026", "event": "智元远征A2售价16.8万元+，精灵G2售价50-60万元", "source": "浙商证券 20260328"},
                {"date": "2026", "event": "宇树G1售价9.9万元起（非全尺寸）；乐聚目标从70→40→20万/台", "source": "机器人大讲堂 20260521"}
            ]
        },
        {
            "id": "scaling_law_7b",
            "name": "具身大模型Scaling Law跨过7B参数门槛",
            "status": "approaching",
            "description": "具身智能能力涌现临界点。GeneralistAI GEN-0验证~7B为关键门槛，当前主流商用~4B",
            "history": [
                {"date": "2026", "event": "GeneralistAI GEN-0验证Scaling Law临界门槛约7B参数", "source": "机器人大讲堂 20260521"},
                {"date": "2026", "event": "当前主流商用模型约4B参数——距离涌现门槛尚有差距", "source": "机器人大讲堂 20260521"}
            ]
        },
        {
            "id": "supplier_shrink",
            "name": "OEM开始缩圈供应商(200-300家→30-50家)",
            "status": "pending",
            "description": "供应链从百花齐放到赢家通吃——确定核心标的的最重要信号。招商证券将此列为2026年核心主题",
            "history": [
                {"date": "2026", "event": "当前仍处扩圈阶段，头部OEM供应商数量200-300家", "source": "招商证券 20251223"},
                {"date": "2026", "event": "招商证券提出'缩圈与分化'为2026年核心主题，建议成交额占比回落至2%附近时加仓", "source": "招商证券 20251223"}
            ]
        },
        {
            "id": "zhiyuan_listing",
            "name": "智元上市/公开财务数据",
            "status": "approaching",
            "description": "公开财务数据将验证智元180亿一级市场估值的合理性。目前借壳上纬新材(63.6%)",
            "history": [
                {"date": "2025-10", "event": "智元以63.6%股份控股上纬新材（A股借壳）", "source": "浙商证券 20260328"},
                {"date": "2026", "event": "借壳后财务数据尚未公开披露", "source": "浙商证券 20260328"}
            ]
        },
        {
            "id": "peek_medical_cert",
            "name": "PEEK高端医疗/航空认证放量",
            "status": "approaching",
            "description": "PEEK高端化放量信号。中研股份已获III类医疗器械证(颅骨修复)，航空级认证推进中",
            "history": [
                {"date": "2026", "event": "中研ZR7/ZR7G材料获III类医疗器械注册证(颅骨修复系统)", "source": "华金证券 20250912"},
                {"date": "2026", "event": "与东华大学合作CF/PEEK航空航天研究", "source": "华金证券 20250912"}
            ]
        }
    ]

# ============================================================
# 4. oem_shipments.json — 整机出货/融资/估值
# ============================================================
def build_oem_shipments():
    return {
        "global_shipments": {
            "2024": 2300,
            "2025": 15000,
            "2026e": 50000,
            "2030e": 1220000
        },
        "oems": [
            {"name": "宇树科技", "shipments_2025": 5500, "global_share_pct": 32.4, "revenue_2025": "~17亿", "profit_2025": "5.9亿(扣非)", "valuation": "127亿", "ipo_status": "科创板6月1日上会", "ipo_amount": "42.02亿", "note": "唯一盈利本体企业，毛利率从44%→60%"},
            {"name": "智元机器人", "shipments_2025": 5168, "global_share_pct": 35.2, "revenue_2025": "未披露(非上市)", "profit_2025": "未披露", "valuation": "180亿", "ipo_status": "借壳上纬新材(63.6%)", "ipo_amount": "N/A", "note": "具身智能全栈龙头(GO-1大模型+AgiBot World数据集)"},
            {"name": "乐聚机器人", "shipments_2025": 1000, "global_share_pct": 5.9, "revenue_2025": "2.58亿", "profit_2025": "未披露", "valuation": "43-90亿", "ipo_status": "创业板受理(募26亿)", "ipo_amount": "26亿", "note": "全尺寸双足出货量全球第二"},
            {"name": "优必选", "shipments_2025": 600, "global_share_pct": 3.5, "revenue_2025": "19.81亿", "profit_2025": "-7.03亿(归母)", "valuation": "港股上市", "ipo_status": "已上市(港股)", "ipo_amount": "N/A", "note": "数采中心订单占53%(6.92亿)，商业订单47%"},
            {"name": "银河通用", "shipments_2025": 700, "global_share_pct": 4.1, "revenue_2025": "未披露", "profit_2025": "未披露", "valuation": "225亿", "ipo_status": "股改完成", "ipo_amount": "N/A", "note": "估值最高本体(大脑溢价)，GraspVLA全球首个合成数据驱动抓取大模型"},
            {"name": "特斯拉Optimus", "shipments_2025": 800, "global_share_pct": 5.4, "revenue_2025": "未单独披露", "profit_2025": "N/A", "valuation": "已上市(美股)", "ipo_status": "已上市", "ipo_amount": "N/A", "note": "2025试产<1000台; V3预计2026年中; 弗里蒙特产线100万台/年目标"},
            {"name": "Figure AI", "shipments_2025": 150, "global_share_pct": 1.0, "revenue_2025": "未披露", "profit_2025": "N/A", "valuation": "C轮>10亿美元", "ipo_status": "非上市", "ipo_amount": "N/A", "note": "Helix VLA双系统架构(快慢脑); 宝马/亚马逊合作"},
            {"name": "星动纪元", "shipments_2025": 400, "global_share_pct": 2.4, "revenue_2025": "累计订单>5亿", "profit_2025": "未披露", "valuation": "100亿", "ipo_status": "股改完成", "ipo_amount": "N/A", "note": "国内首个端到端原生VLA模型(ERA-42)"}
        ],
        "scenario_breakdown_2025": {
            "文娱商演": 36.8, "科研教育": 24.6, "数据采集": 17.0,
            "导览导购": 10.9, "工业制造": 9.2, "其他": 1.5,
            "note": "商演+科研+数采合计占总需求78.4%(IDC/国金证券)"
        },
        "capital_market": {
            "total_financing": "324起，超390亿元(2025Q1-2026Q1)",
            "humanoid_only": "228起，超370亿元(同比+221%)",
            "global_total": "超578亿元(中国占70%+)",
            "mergers": "40+起(亿元级12起)",
            "institutions": "620+家机构参与",
            "unicorns": "15+家百亿估值独角兽"
        }
    }

# ============================================================
# 5. risks.json — 替代风险矩阵
# ============================================================
def build_risks():
    return {
        "matrix": [
            {"segment": "灵巧手传动方案", "routes": "丝杠 / 腱绳 / 链条", "convergence": "未收敛", "risk_level": "高", "rationale": "三种方案物理特性各有优劣，最终收敛方向取决于应用场景(工业重精度→丝杠概率大；服务重灵活→腱绳概率大)"},
            {"segment": "具身大模型架构", "routes": "分层式VLA / 端到端VLA / WAM", "convergence": "未收敛", "risk_level": "高", "rationale": "分层式当前占优(可分别优化+可解释)，端到端Scaling潜力更大(参考自动驾驶演进)"},
            {"segment": "减速器类型", "routes": "谐波 / 行星 / RV / 摆线针轮", "convergence": "未收敛", "risk_level": "高", "rationale": "各家OEM混用不同方案，无单一方案胜出"},
            {"segment": "丝杠类型", "routes": "行星滚柱 / 滚珠 / 梯形", "convergence": "未收敛", "risk_level": "高", "rationale": "连基础类型选择都在竞争(特斯拉用行星滚柱，部分国产用滚珠降低成本)"},
            {"segment": "丝杠加工工艺", "routes": "冷锻(滚压) / 磨削 / 车削", "convergence": "趋向冷锻", "risk_level": "中", "rationale": "冷锻效率提高近10倍/成本降30-50%/精度达C3，产业共识明确"},
            {"segment": "电子皮肤方案", "routes": "压阻 / 电容 / 压电 / 光学 / 摩擦电 / 电磁", "convergence": "趋向压阻", "risk_level": "中", "rationale": "压阻式产业化优势最突出(耐过载/易量产/性价比高)，多模态叠加是大趋势"},
            {"segment": "电机类型", "routes": "无框力矩(主流) / 轴向磁通(远期大关节)", "convergence": "已收敛", "risk_level": "低", "rationale": "各自定位清晰，无框力矩是关节主流，轴向磁通仅用于大关节爆发力需求(非替代关系)"},
            {"segment": "PEEK材料", "routes": "PEEK不可替代", "convergence": "已收敛", "risk_level": "极低", "rationale": "轻量化刚需，PAEK家族中综合性能最优，无论何种机器人构型都需要结构轻量化"},
            {"segment": "六维力传感器", "routes": "物理原理唯一", "convergence": "已收敛", "risk_level": "极低", "rationale": "物理原理不可替代(任何需要力反馈的关节都需要)，壁垒在制造工艺和标定，不在技术路线"}
        ]
    }

# ============================================================
# 6. sources.json — 研报来源追溯索引
# ============================================================
def build_sources():
    return {
        "reports_total": 293,
        "date_range": "2025-07 ~ 2026-06",
        "markdown_dir": "C:/Users/17009/Desktop/test/研报_Markdown_人形机器人",
        "key_sources": [
            {"name": "万联证券 20260601", "topic": "宇树科技科创板IPO招股书数据——2025营收~17亿/扣非净利~5.9亿/毛利率60%"},
            {"name": "国金证券 20260501", "topic": "IDC出货量数据/融资估值排名/应用场景占比/进厂测试表"},
            {"name": "机器人大讲堂 20260521", "topic": "出货量排名/一级融资统计/市占率(蓝点/坤维/他山/灵心巧手)/政策梳理"},
            {"name": "浙商证券 20260328", "topic": "Omdia八维雷达图/智元供应链完整映射(JV+定点+战略合作)"},
            {"name": "招商证券 20251223", "topic": "优必选13亿订单结构拆解/T链三维聚焦/消费电子订单/缩圈策略"},
            {"name": "长江证券 20260413", "topic": "2025全球出货13,318台(Omdia)/技术路线对比/Gartner曲线定位"},
            {"name": "中信建投 20260508", "topic": "产业链投资地图/价值量BOM拆解(执行器49%等)/AI能力分层/1.0→3.0时间轴"},
            {"name": "兴业证券 20260415", "topic": "具身大模型架构(ViLLA/VLA/WAM)/数据飞轮/数据金字塔/世界模型三阶段"},
            {"name": "兴业证券 20260530", "topic": "电子皮肤六大技术路线/出货量1.7万台(2025)/价格/福莱/晶华/他山/帕西尼"},
            {"name": "华泰证券 20260316", "topic": "电机技术路线(无框/轴向/空心杯/有齿槽)对比表/雷赛产能/步科市占率"},
            {"name": "国信证券 20260526", "topic": "绿的谐波2025年报:谐波减速器销量42.52万台/机电一体化/丝杠突破"},
            {"name": "华金证券 20250912+行业", "topic": "中研股份/PEEK全球~1万吨/中国3904吨/进口依存度75%/DFBP数据"},
            {"name": "华源证券 20260428", "topic": "安培龙2025年报:压力传感器6.74亿/力传感器0.20亿/定增50万产能"},
            {"name": "中泰证券 20260528", "topic": "宁波华翔:机器人收入0.25亿(首次披露)/毛利率11.63%/交付1,198台"},
            {"name": "开源证券 20260125", "topic": "拓普集团:电驱系统0.13亿/机器人基地50亿/30万套产能/IBS技术同源论证"},
            {"name": "国盛证券 20260501", "topic": "三花智控:38亿机器人基地/与绿的谐波墨西哥合资/峰岹空心杯合作"},
            {"name": "国联民生证券 20260126", "topic": "伯特利:线控底盘延伸至丝杠+电机/合资公司+产业基金/设备选型阶段"},
            {"name": "浙商证券 20260605", "topic": "科达利:合资矩阵(科盟/伟达立/依智灵巧)/谐波减速器27项专利"},
            {"name": "东北证券 20260510", "topic": "领益智造:5000台整机组装服务/液冷UQD批量交付/荣耀机器人夺冠"},
            {"name": "华创证券 20260120", "topic": "浙江荣泰:收购狄兹精密51%(丝杠1万套/月)/金力传动15%/泰国合资"}
        ],
        "methodology_files": [
            "C:/Users/17009/Desktop/test/人形机器人投研方法论_最终版_v2.0.md",
            "C:/Users/17009/Desktop/test/人形机器人产业链投资逻辑全景.md"
        ]
    }

# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    print("Extracting data for A-Share Humanoid Robot Dashboard...\n")
    save("chain_layers.json", build_chain_layers())
    save("companies.json", build_companies())
    save("milestones.json", build_milestones())
    save("oem_shipments.json", build_oem_shipments())
    save("risks.json", build_risks())
    save("sources.json", build_sources())
    print("\nDone! 6 JSON files written to data/")
