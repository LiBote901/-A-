#!/usr/bin/env python3
"""Batch merge Phase 1-3 enrichment data into all JSON files."""
import json, os

DATA = r"C:\Users\17009\Desktop\test\人形机器人投研看板\data"
JS = r"C:\Users\17009\Desktop\test\人形机器人投研看板\static\js"

def load(name):
    with open(os.path.join(DATA, name), 'r', encoding='utf-8') as f:
        return json.load(f)

def save(name, data):
    with open(os.path.join(DATA, name), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  [OK] {name}")

# ============================================================
# STEP 1: Add Batch 1 companies (10 new)
# ============================================================
batch1 = [
    {
        "id": "sanhua", "name": "三花智控", "code": "002050",
        "layer_ids": [3],
        "layer_role": "机电执行器+域控制器+热管理，38亿机器人基地建设中",
        "scores": {"card_point": 5, "substitution": 4, "demand": 4, "competitiveness": 5, "evidence": 5},
        "score_total": 4.6,
        "customer_level": "L5",
        "customer_note": "配合客户多款关键型号研发试制送样获高度评价；与绿的谐波墨西哥合资开发谐波减速器",
        "facts": [
            {"text": "拟投资不低于38亿元建设机器人机电执行器和域控制器研发生产基地", "source": "国盛证券 20260501"},
            {"text": "与绿的谐波在墨西哥设立合资企业开发谐波减速器", "source": "国盛证券 20260501"},
            {"text": "控股集团与峰岹合作开发空心杯电机产品", "source": "国盛证券 20260501"},
            {"text": "2025年营收310亿，归母净利润40.63亿(+31.1%)，毛利率28.8%", "source": "国金证券 20260501"},
            {"text": "2026Q1营收77.7亿(+1% YoY)，归母净利润9.3亿(+3% YoY)", "source": "国盛证券 20260501"}
        ],
        "risks": ["机电执行器尚处研发试制阶段，贡献收入尚需时日", "38亿投资回报期较长", "竞争对手(拓普/蓝思)同步扩产"],
        "tracking": "机电执行器产线建设进度；墨西哥合资投产时间；客户定点/送样反馈",
        "market_data": {"revenue_2025": "310亿", "profit_2025": "40.63亿", "gross_margin": "28.8%", "pe_2026e": "~37x"}
    },
    {
        "id": "yinlun", "name": "银轮股份", "code": "002126",
        "layer_ids": [3],
        "layer_role": "热管理+具身智能，1+4+N产品体系(旋转关节/执行器/灵巧手)",
        "scores": {"card_point": 4, "substitution": 3, "demand": 4, "competitiveness": 4, "evidence": 4},
        "score_total": 3.8,
        "customer_level": "L6",
        "customer_note": "第一代旋转关节模组/执行器模组已完成开发；与科达利/伟创/开普勒合资依智灵巧(持股20%)",
        "facts": [
            {"text": "建立1+4+N产品体系：1大系统+4大模组(热管理/旋转关节/执行器/灵巧手)+N个零部件", "source": "国投证券 20260528"},
            {"text": "2025年6月合资设立苏州依智灵巧驱动(持股20%)", "source": "国投证券 20260528"},
            {"text": "已设立AI数智产品部，获得多项机器人专利", "source": "国投证券 20260528"},
            {"text": "2025年营收156.78亿(+23.4%)，归母净利润9.57亿(+22.2%)", "source": "国投证券 20260528"},
            {"text": "数字能源(含液冷)2025年收入14.67亿(+42.9%)", "source": "国投证券 20260528"}
        ],
        "risks": ["机器人业务处于研发培育期，收入贡献极低", "热管理与关节模组技术跨度较大", "合资公司股权分散(20%)控制力弱"],
        "tracking": "灵巧手合资公司出货量；关节模组客户导入；液冷+机器人双线协同",
        "market_data": {"revenue_2025": "156.78亿", "profit_2025": "9.57亿", "gross_margin": "19.2%", "pe_2026e": "~32x"}
    },
    {
        "id": "kedali", "name": "科达利", "code": "002850",
        "layer_ids": [3],
        "layer_role": "结构件全球第一→合资布局谐波减速器/关节模组/灵巧手",
        "scores": {"card_point": 5, "substitution": 4, "demand": 4, "competitiveness": 5, "evidence": 5},
        "score_total": 4.6,
        "customer_level": "L5",
        "customer_note": "科盟创新已发谐波减速器(27项专利)；伟达立发布四大关节模组；依智灵巧发布6自由度腱绳灵巧手",
        "facts": [
            {"text": "合资科盟创新(持股40%)：已积累27项专利，发布轻量化谐波减速器", "source": "浙商证券 20260605"},
            {"text": "合资伟达立(持股28.5%)：发布超短谐波/行星/摆线/轴向磁通四大关节模组", "source": "浙商证券 20260605"},
            {"text": "合资依智灵巧(持股30%)：发布6自由度腱绳仿生驱动灵巧手", "source": "浙商证券 20260605"},
            {"text": "2025年锂电池结构件全球市占率32.26%，全球第一", "source": "浙商证券 20260605"},
            {"text": "2025年营收152.13亿(+26.5%)，归母净利润17.64亿(+19.9%)", "source": "浙商证券 20260605"}
        ],
        "risks": ["机器人业务通过合资布局，控制力分散", "结构件主业受锂电池周期影响", "谐波减速器竞争激烈"],
        "tracking": "科盟谐波减速器客户验证；伟达立关节模组订单；灵巧手送样进展",
        "market_data": {"revenue_2025": "152.13亿", "profit_2025": "17.64亿", "gross_margin": "23.7%", "pe_2026e": "~20x"}
    },
    {
        "id": "beite", "name": "北特科技", "code": "603009",
        "layer_ids": [4],
        "layer_role": "丝杠全品类(行星滚柱/滚珠/梯形)+精密金属加工二十年底蕴",
        "scores": {"card_point": 4, "substitution": 4, "demand": 4, "competitiveness": 4, "evidence": 4},
        "score_total": 4.0,
        "customer_level": "L6",
        "customer_note": "持续配合客户开发多种丝杠(含微型)，已具备规模化量产基本条件；昆山工厂主体完工",
        "facts": [
            {"text": "开发行星滚柱丝杠、滚珠丝杠、梯形丝杠，应用于机器人肢体关节及灵巧手", "source": "兴业证券 20260529"},
            {"text": "昆山丝杠基地工厂主体工程已施工完毕，泰国项目有序施工中", "source": "兴业证券 20260529"},
            {"text": "已具备规模化量产基本条件(原文表述)", "source": "兴业证券 20260529"},
            {"text": "2025年营收23.23亿(+14.8%)，归母净利润1.20亿(+67.4%)", "source": "兴业证券 20260529"},
            {"text": "报告同时提示：下游客户产品方案、量产时间、规模、价格均存在不确定性", "source": "兴业证券 20260529"}
        ],
        "risks": ["量产时间/规模/价格均不确定(公司自述)", "产能建设≠收入确认", "海外经营风险(泰国)"],
        "tracking": "昆山基地投产时间；微型丝杠送样验证；首个机器人客户定点",
        "market_data": {"revenue_2025": "23.23亿", "profit_2025": "1.20亿", "gross_margin": "20.1%", "pe_2026e": "~106x"}
    },
    {
        "id": "wuzhou_xinchun", "name": "五洲新春", "code": "603667",
        "layer_ids": [4],
        "layer_role": "反向式行星滚柱丝杠+轴承，小批量订单+EPS定点",
        "scores": {"card_point": 4, "substitution": 3, "demand": 4, "competitiveness": 3, "evidence": 4},
        "score_total": 3.6,
        "customer_level": "L5",
        "customer_note": "反向式行星滚柱丝杠获多家客户小批量订单；EPS/EHB/EMB丝杠获客户定点；对接字节/新剑传动",
        "facts": [
            {"text": "反向式行星滚柱丝杠已获多家客户小批量订单", "source": "国泰海通 20260226"},
            {"text": "汽车EPS及EHB/EMB丝杠已获客户定点", "source": "国泰海通 20260226"},
            {"text": "定增募资投向高端丝杠及轴承项目，对接字节跳动、新剑传动等", "source": "国泰海通 20260226"},
            {"text": "2025年营收33.43亿(+2.4%)，归母净利润0.91亿(+0.02%)", "source": "国金证券 20260501"},
            {"text": "航空航天、燃气轮机领域小批量轴承订单突破", "source": "国泰海通 20260226"}
        ],
        "risks": ["净利润极薄(0.91亿)，估值极高(PE~161x)", "丝杠量产进度不确定", "竞争格局恶化"],
        "tracking": "定增募投项目进展；丝杠订单放量节奏；T链切入验证",
        "market_data": {"revenue_2025": "33.43亿", "profit_2025": "0.91亿", "gross_margin": "18.1%", "pe_2026e": "~161x"}
    },
    {
        "id": "shuanghuan", "name": "双环传动", "code": "002472",
        "layer_ids": [4],
        "layer_role": "齿轮龙头→机器人精密减速器，汽车传动技术延伸",
        "scores": {"card_point": 4, "substitution": 3, "demand": 3, "competitiveness": 4, "evidence": 3},
        "score_total": 3.4,
        "customer_level": "L6",
        "customer_note": "国内齿轮龙头，减速器有深厚积累；报告中机器人具体客户验证信息较少",
        "facts": [
            {"text": "2025年营收91.12亿(+3.8%)，归母净利润12.62亿(+23.2%)", "source": "国金证券 20260501"},
            {"text": "毛利率27.34%，净利率14.54%", "source": "国金证券 20260501"},
            {"text": "减速器板块被国金证券列入核心零部件统计口径", "source": "国金证券 20260501"},
            {"text": "汽车传动齿轮国内龙头地位稳固", "source": "国金证券 20260501"}
        ],
        "risks": ["机器人减速器客户信息不透明", "汽车行业周期波动", "减速器竞争格局待观察"],
        "tracking": "机器人精密减速器产品开发进展；客户验证情况",
        "market_data": {"revenue_2025": "91.12亿", "profit_2025": "12.62亿", "gross_margin": "27.3%"}
    },
    {
        "id": "hengli", "name": "恒立液压", "code": "601100",
        "layer_ids": [4],
        "layer_role": "丝杠/线性驱动器，液压龙头→电传动丝杠，墨西哥工厂已投运",
        "scores": {"card_point": 5, "substitution": 4, "demand": 4, "competitiveness": 5, "evidence": 4},
        "score_total": 4.4,
        "customer_level": "L6",
        "customer_note": "H1累计开发超50款线性驱动器新品均量产投放；新增建档客户近300家",
        "facts": [
            {"text": "2025H1累计开发超50款线性驱动器新品，均已顺利量产投放市场", "source": "浙商证券 20251012"},
            {"text": "新增建档客户近300家；墨西哥工厂正式投运", "source": "浙商证券 20251012"},
            {"text": "2025年营收109.41亿(+16.5%)，归母净利润27.34亿(+9.0%)，毛利率41.58%", "source": "国金证券 20260501"},
            {"text": "行星滚柱丝杠在机器人总价值量中占比近20%", "source": "浙商证券 20251012"},
            {"text": "未来推动精密丝杠、直线导轨、电动缸在多场景落地", "source": "浙商证券 20251012"}
        ],
        "risks": ["基建/地产投资不及预期(液压主业)", "人形机器人产业化进度不及预期", "海外出口增速不及预期"],
        "tracking": "线性驱动器客户测试反馈；丝杠产能建设；T链切入",
        "market_data": {"revenue_2025": "109.41亿", "profit_2025": "27.34亿", "gross_margin": "41.6%", "pe_2026e": "~42x"}
    },
    {
        "id": "haoneng", "name": "豪能股份", "code": "603809",
        "layer_ids": [4],
        "layer_role": "行星+摆线减速器+关节模组，重庆10亿智能制造项目",
        "scores": {"card_point": 4, "substitution": 3, "demand": 4, "competitiveness": 4, "evidence": 4},
        "score_total": 3.8,
        "customer_level": "L6",
        "customer_note": "已与多个客户技术交流及项目合作，部分产品已在智能机器人领域应用",
        "facts": [
            {"text": "开发高精密新型摆线减速机、高精密行星减速机等系列化产品", "source": "中泰证券 20250720"},
            {"text": "同轴行星减速器2025年量产落地", "source": "中泰证券 20250720"},
            {"text": "重庆豪能'智能制造核心零部件项目'一期投资10亿元", "source": "中泰证券 20250720"},
            {"text": "2025年营收26.89亿(+14.0%)，归母净利润2.77亿，毛利率30.53%", "source": "国金证券 20260501"},
            {"text": "差速器规划2025年500万套→2030年1000万套", "source": "中泰证券 20250720"}
        ],
        "risks": ["差速器新业务盈利不及预期", "机器人减速器存在多个技术路线竞争(谐波vs行星vs摆线)"],
        "tracking": "机器人减速器客户导入；重庆项目产线建设；关节模组送样验证",
        "market_data": {"revenue_2025": "26.89亿", "profit_2025": "2.77亿", "gross_margin": "30.5%", "pe_2026e": "~26x"}
    },
    {
        "id": "leisai", "name": "雷赛智能", "code": "002979",
        "layer_ids": [3, 6],
        "layer_role": "无框电机(30万产能)+空心杯(12万)+灵巧手(DH116/DH2025)，产业化最快",
        "scores": {"card_point": 5, "substitution": 5, "demand": 5, "competitiveness": 5, "evidence": 5},
        "score_total": 5.0,
        "customer_level": "L3",
        "customer_note": "近百家机器人公司测试试用关节模组；无框电机累计出货超4万台；灵巧手发布两代",
        "facts": [
            {"text": "无框力矩电机年产能30万台，截至2025年7月累计出货超4万台", "source": "华泰证券 202508"},
            {"text": "空心杯电机年产能12万台，马鞍型全自动绕线(对标Maxon)", "source": "华泰证券 202508"},
            {"text": "DH系列灵巧手：116普及型(11DOF)+2025高端型(20DOF)", "source": "华泰证券 202508"},
            {"text": "近百家机器人公司测试试用关节模组", "source": "华泰证券 202508"},
            {"text": "2025年营收18.74亿(+18.3%)，归母净利润2.25亿，毛利率39.0%", "source": "国金证券 20260501"}
        ],
        "risks": ["灵巧手方案未收敛(腱绳vs丝杠vs链条)", "行业竞争加剧", "毛利率下行压力"],
        "tracking": "灵巧手第三代(通用型/旗舰型)发布；无框电机季度出货增速",
        "market_data": {"revenue_2025": "18.74亿", "profit_2025": "2.25亿", "gross_margin": "39.0%", "pe_2026e": "~44x", "robot_rev_share": "~5-10%"}
    },
    {
        "id": "buke", "name": "步科股份", "code": "688160",
        "layer_ids": [6],
        "layer_role": "无框力矩电机国产先驱(45%市占率)，2016年布局最早",
        "scores": {"card_point": 5, "substitution": 5, "demand": 5, "competitiveness": 5, "evidence": 4},
        "score_total": 4.8,
        "customer_level": "L3",
        "customer_note": "无框电机国产市占率第一(~45%，2022年销售额口径)；产品迭代至第四代",
        "facts": [
            {"text": "2016年推出第一代无框电机，布局最早", "source": "华泰证券 20260316"},
            {"text": "无框力矩电机国产市占率约45%(2022年销售额口径)", "source": "华泰证券 20260316"},
            {"text": "同步研发配套中空驱动器与中空编码器一体化方案", "source": "华泰证券 20260316"},
            {"text": "2025年营收7.24亿(+32.2%)，归母净利润0.72亿(+48.3%)，毛利率36.24%", "source": "国金证券 20260501"}
        ],
        "risks": ["无框电机竞争加剧(雷赛/伟创/汇川均在扩产)", "品类单一(仅无框力矩)", "空心杯布局晚"],
        "tracking": "无框电机季度出货；空心杯电机产品发布；大客户导入",
        "market_data": {"revenue_2025": "7.24亿", "profit_2025": "0.72亿", "gross_margin": "36.2%", "robot_rev_share": "~15-25%"}
    }
]

# ============================================================
# STEP 2: Add Batch 3 companies (本体+设备+材料)
# ============================================================
batch3 = [
    {
        "id": "yushu", "name": "宇树科技", "code": "IPO中(科创板)",
        "layer_ids": [1],
        "layer_role": "全球人形机器人出货量第一(5,500+台/32.4%)，唯一盈利本体企业",
        "scores": {"card_point": 5, "substitution": 4, "demand": 5, "competitiveness": 5, "evidence": 5},
        "score_total": 4.8,
        "customer_level": "L1",
        "customer_note": "2025年出货5,500+台(全球第一)；2025扣非净利润5.9亿(唯一盈利本体)；科创板6月1日已上会",
        "facts": [
            {"text": "2025年出货超5,500台，全球份额32.4%", "source": "机器人大讲堂 20260521"},
            {"text": "2025年营收~17亿，扣非净利润~5.9亿，毛利率从44%→60%", "source": "万联证券 20260601"},
            {"text": "科创板IPO已于6月1日上会，拟募资42.02亿元", "source": "万联证券 20260601"},
            {"text": "G1零售价9.9万元起；UniStore应用商店2026年5月全面开放", "source": "浙商证券 20260328"},
            {"text": "UnifoLM-WMA开源世界模型", "source": "浙商证券 20260328"}
        ],
        "risks": ["IPO定价过高风险", "竞争加剧(智元追赶/特斯拉量产)", "当前出货78%为商演/教育/数采(非工业)"],
        "tracking": "IPO发行价及首日表现；季度出货结构(工业占比)；UniStore开发者生态",
        "market_data": {"revenue_2025": "~17亿", "profit_2025": "5.9亿(扣非)", "gross_margin": "60%"}
    },
    {
        "id": "zhiyuan", "name": "智元机器人", "code": "借壳上纬新材(688585)",
        "layer_ids": [1, 2],
        "layer_role": "具身智能全栈龙头(GO-1大模型+AgiBot World数据集)，出货全球第二",
        "scores": {"card_point": 5, "substitution": 5, "demand": 5, "competitiveness": 5, "evidence": 4},
        "score_total": 4.8,
        "customer_level": "L1",
        "customer_note": "2025年出货5,168台(全球第二/35.2%)；与9家企业建立合资公司(JV)；供应链映射最完整",
        "facts": [
            {"text": "2025年出货5,168台，全球份额35.2%", "source": "浙商证券 20260328"},
            {"text": "GO-1大模型(ViLLA架构)，AgiBot World全球首个百万真机数据集已开源", "source": "浙商证券 20260328"},
            {"text": "数采工厂超100台机器人，日产3-5万条数据，月累超百万条", "source": "浙商证券 20260328"},
            {"text": "9家合资公司(JV)+10+战略合作伙伴+10+定点供应商", "source": "浙商证券 20260328"},
            {"text": "控股上纬新材63.6%完成A股借壳", "source": "浙商证券 20260328"}
        ],
        "risks": ["财务数据未公开(估值180亿待验证)", "借壳上市整合风险", "全栈自研vs生态分工路线之争"],
        "tracking": "借壳后首份财报；季度出货量；GO-1模型迭代(参数/成功率)",
        "market_data": {"valuation": "180亿(一级)", "shipments_2025": "5168台"}
    },
    {
        "id": "youbixuan", "name": "优必选", "code": "09880.HK(港股)",
        "layer_ids": [1],
        "layer_role": "港股上市本体企业，2025年营收19.81亿(数采订单为主)",
        "scores": {"card_point": 3, "substitution": 3, "demand": 3, "competitiveness": 3, "evidence": 5},
        "score_total": 3.3,
        "customer_level": "L1",
        "customer_note": "2025年累计中标~13亿元，其中数采中心6.92亿(53%)，商业订单47%",
        "facts": [
            {"text": "2025年营收19.81亿(+53%)，归母净利润-7.03亿(持续亏损)", "source": "国金证券 20260501"},
            {"text": "累计中标~13亿元，数采中心占6.92亿(53%)，商业订单47%", "source": "招商证券 20251223"},
            {"text": "单笔最大订单：广西防城港2.64亿+广西数采中心1.26亿+四川自贡1.59亿+江西九江1.43亿", "source": "招商证券 20251223"},
            {"text": "港股上市，流动性较好", "source": "招商证券 20251223"}
        ],
        "risks": ["持续亏损(-7亿)，盈利拐点不明", "数采订单依赖地方财政(可持续性存疑)", "港股流动性折价"],
        "tracking": "季度亏损收窄趋势；商业订单占比提升(目标>70%)；RaaS模式单位经济模型",
        "market_data": {"revenue_2025": "19.81亿", "profit_2025": "-7.03亿"}
    },
    {
        "id": "sijin", "name": "思进智能", "code": "003025",
        "layer_ids": [8],
        "layer_role": "A股首家冷成形装备上市公司，推进高端滚压机国产替代",
        "scores": {"card_point": 5, "substitution": 5, "demand": 4, "competitiveness": 4, "evidence": 3},
        "score_total": 4.2,
        "customer_level": "L7",
        "customer_note": "冷锻滚压机是丝杠加工核心设备，C5+精度仍依赖进口(宝飞螺/肯尼福)",
        "facts": [
            {"text": "A股首家冷成形装备上市公司", "source": "国金证券 20260505"},
            {"text": "冷锻滚压精度可达C3级，效率较车削提高近10倍，成本降30-50%", "source": "国金证券 20260505"},
            {"text": "C5+精度冷锻滚压机主要依赖德国宝飞螺、美国肯尼福进口", "source": "国金证券 20260505"},
            {"text": "冷锻全球市场2024年342亿美元→2032年584亿美元(CAGR 6.7%)", "source": "国金证券 20260505"}
        ],
        "risks": ["高端滚压机国产替代进度不确定", "下游丝杠加工需求尚未放量", "技术验证周期长"],
        "tracking": "高端滚压机产品突破；丝杠加工客户导入；进口替代订单",
        "market_data": {}
    },
    {
        "id": "huachen", "name": "华辰装备", "code": "300809",
        "layer_ids": [8],
        "layer_role": "轧辊磨床龙头→布局人形机器人丝杠磨床，打开蓝海市场",
        "scores": {"card_point": 4, "substitution": 4, "demand": 3, "competitiveness": 4, "evidence": 3},
        "score_total": 3.6,
        "customer_level": "L7",
        "customer_note": "国内轧辊磨床龙头，布局人形机器人磨床；处于产品研发阶段",
        "facts": [
            {"text": "国内轧辊磨床龙头，布局人形机器人丝杠专用磨床", "source": "浙商证券 20250713"},
            {"text": "磨床是丝杠精加工核心设备(冷锻后需磨削精加工)", "source": "浙商证券 20250713"},
            {"text": "处于产品研发阶段，尚未有机器人磨床批量订单", "source": "浙商证券 20250713"}
        ],
        "risks": ["机器人磨床研发进度不确定", "来自海外高端磨床竞争", "磨床≠冷锻滚压机(不同工艺环节)"],
        "tracking": "机器人丝杠磨床研发进展；首台套交付；客户试用反馈",
        "market_data": {}
    },
    {
        "id": "dayang", "name": "大洋生物", "code": "003017",
        "layer_ids": [7],
        "layer_role": "氟酮→PEEK全产业链切入，投建2000吨/年产能",
        "scores": {"card_point": 3, "substitution": 3, "demand": 3, "competitiveness": 3, "evidence": 3},
        "score_total": 3.0,
        "customer_level": "L7",
        "customer_note": "投资1.93亿建设PEEK及关键中间体氟酮项目(2000吨/年)；依托大连理工技术",
        "facts": [
            {"text": "投资1.93亿元建设PEEK及关键中间体氟酮项目，2000吨/年产能", "source": "开源证券 20251213"},
            {"text": "从氟苯(现有650吨/年)→氟酮(中试技术)→PEEK(依托大连理工)全产业链切入", "source": "开源证券 20251213"},
            {"text": "处于项目建设期，尚未贡献PEEK收入", "source": "开源证券 20251213"}
        ],
        "risks": ["PEEK产能爬坡周期~7年(中试→满产)", "中研股份/沃特股份先发优势明显", "技术来源为高校合作(产业化风险)"],
        "tracking": "PEEK项目建设进度；氟酮中试→量产突破；客户导入",
        "market_data": {}
    },
    {
        "id": "zhaowei", "name": "兆威机电", "code": "003021",
        "layer_ids": [3],
        "layer_role": "灵巧手全球首创指关节内置全驱方案(ZWHAND)",
        "scores": {"card_point": 5, "substitution": 4, "demand": 4, "competitiveness": 4, "evidence": 4},
        "score_total": 4.2,
        "customer_level": "L5",
        "customer_note": "ZWHAND全球首创指关节内置全驱动力单元；2025年7月推新一代覆盖电子皮肤",
        "facts": [
            {"text": "2024年11月发布全球首创指关节内置全驱动力单元灵巧手", "source": "财通证券 20251018"},
            {"text": "2025年7月推新一代ZWHAND，表面覆盖电子皮肤", "source": "财通证券 20251018"},
            {"text": "全站式路线：空心杯电机+微型减速器+控制板+算法全自研", "source": "财通证券 20251018"},
            {"text": "市盈率区间65-100x(市场给予灵巧手稀缺性溢价)", "source": "财通证券 20251018"}
        ],
        "risks": ["灵巧手方案未收敛(腱绳vs丝杠vs链条)", "竞争加剧(雷赛/灵心巧手)", "估值较高(65-100x)"],
        "tracking": "ZWHAND第三代发布；客户定点/批量订单；电子皮肤集成度提升",
        "market_data": {"pe_2026e": "~65-100x"}
    },
    {
        "id": "siling", "name": "斯菱智驱", "code": "301550",
        "layer_ids": [4],
        "layer_role": "谐波减速器+执行器模组，海外产能优势(泰国+美国)",
        "scores": {"card_point": 3, "substitution": 3, "demand": 3, "competitiveness": 4, "evidence": 4},
        "score_total": 3.4,
        "customer_level": "L7",
        "customer_note": "执行器模组已完成研发储备；谐波减速器处于研发阶段；海外产能获IATF16949认证",
        "facts": [
            {"text": "泰国工厂已获IATF16949+ISO14001+ISO45001认证；美国底特律工厂完成基础建设", "source": "兴业证券 20260610"},
            {"text": "年产629万套高端汽车轴承智能化建设项目在建", "source": "兴业证券 20260610"},
            {"text": "海外毛利率33.71%显著高于国内30.18%", "source": "兴业证券 20260610"},
            {"text": "执行器模组已完成研发储备(尚无批量订单)", "source": "兴业证券 20260610"}
        ],
        "risks": ["机器人业务处于研发储备阶段(无收入)", "海外产能建设周期长", "谐波减速器竞争激烈"],
        "tracking": "谐波减速器产品发布；执行器模组客户送样；海外产能投产",
        "market_data": {}
    }
]

# ============================================================
# STEP 3: MERGE (deduplicate by id)
# ============================================================
companies = load("companies.json")
existing_ids = {c["id"] for c in companies}
print(f"Before merge: {len(companies)} companies")

for entry in batch1 + batch3:
    if entry["id"] not in existing_ids:
        companies.append(entry)
        existing_ids.add(entry["id"])
    else:
        print(f"  SKIP duplicate: {entry['id']} ({entry['name']})")

print(f"After merge: {len(companies)} companies")
save("companies.json", companies)

# ============================================================
# STEP 4: Fix market_data gaps for existing companies
# ============================================================
# Add pe_2026e and robot_rev_share where missing
patches = {
    "lvde_xiebo": {"pe_2026e": "~可推算", "robot_rev_share": "~100%(减速器主业含机器人)"},
    "weichuang": {"revenue_2025": "未单独披露", "profit_2025": "未单独披露", "gross_margin": "未单独披露"},
    "zhongyan": {"pe_2026e": "~极高(利润极薄)", "robot_rev_share": "~30-50%(PEEK下游含机器人)"},
    "anpeilong": {"pe_2026e": "~可推算"},
    "fulei": {"revenue_2025": "未单独披露", "profit_2025": "未单独披露", "gross_margin": "未单独披露", "pe_2026e": "~可推算", "robot_rev_share": "~5-15%(电子皮肤刚量产)"}
}

for c in companies:
    if c["id"] in patches:
        for k, v in patches[c["id"]].items():
            if k not in c.get("market_data", {}) or not c["market_data"].get(k):
                c.setdefault("market_data", {})[k] = v

save("companies.json", companies)

# ============================================================
# STEP 5: Update chain_layers.json (fill nulls)
# ============================================================
chain = load("chain_layers.json")
for l in chain["layers"]:
    if l["id"] == 0:
        l["companies"] = ["比亚迪(工厂场景)", "富士康(3C产线)", "京东物流(仓储)", "美团(配送)", "国家电网(电力巡检)", "奇瑞汽车(产线)", "蔚来/小鹏(产线)", "宝马/亚马逊(Figure合作)"]
        l["bottleneck_locks"] = ["工业场景仅占出货9.2%", "工厂ROI验证不足", "安全标准未建立"]
    if l["id"] == 1:
        l["value_share"] = 100
    if l["id"] == 2:
        l["domestic_rate"] = 20
        l["value_share"] = 10
    if l["id"] == 6:
        l["value_share"] = 12
    if l["id"] == 8:
        l["domestic_rate"] = 15

save("chain_layers.json", chain)

# ============================================================
# STEP 6: Update milestones (trigger + expand)
# ============================================================
ms = load("milestones.json")
for m in ms:
    if m["id"] == "yushu_ipo":
        m["status"] = "triggered"
        m["history"].append({"date": "2026-06-01", "event": "科创板IPO正式上会并通过，拟募资42.02亿元", "source": "万联证券 20260601"})
        m["history"].append({"date": "2026-06-20", "event": "等待发行定价及挂牌交易", "source": "公开信息"})
    if m["id"] == "optimus_v3":
        m["status"] = "triggered"
        m["history"].append({"date": "2026-05", "event": "弗里蒙特工厂改造已启动，AI5推理芯片完成tape out", "source": "国信证券 20260506"})
    if m["id"] == "supplier_shrink":
        m["history"].append({"date": "2026-06", "event": "当前供应商数量仍处200-300家扩圈阶段，缩圈信号尚未出现", "source": "招商证券 20251223"})

# Add 3 new milestones
ms.append({
    "id": "grid_68b", "name": "国家电网68亿具身智能采购落地",
    "status": "approaching",
    "description": "国家电网2026年规划68亿元具身智能设备采购(8,500台)，涵盖巡检/操作/运维等电力场景——电力有望成为机器人从验证到批量应用的重要场景",
    "history": [
        {"date": "2026-04", "event": "国家电网拟规划具身智能采购68亿元，8,500台设备", "source": "交银国际 20260424"},
        {"date": "2026-04", "event": "设备类型含人形机器人、四足机器狗、无人机等，采购清单和单价已初步明确", "source": "国泰海通 20260425"}
    ]
})
ms.append({
    "id": "standard_system", "name": "人形机器人国家标准体系发布",
    "status": "triggered",
    "description": "工信部2026年2月发布首个国家级人形机器人标准体系(2026版)，120+机构参与，涵盖6大板块300+项标准",
    "history": [
        {"date": "2026-02-28", "event": "首个国家级人形机器人与具身智能标准体系(2026版)正式发布", "source": "汽车行业研究周报 20260305"},
        {"date": "2026-03", "event": "6大板块：基础共性、类脑与智算、肢体与部组件、整机与系统、应用、安全伦理，120+机构参与", "source": "开源证券 20260329"}
    ]
})
ms.append({
    "id": "sandept_policy", "name": "三部门智能体创新发展政策",
    "status": "triggered",
    "description": "网信办+发改委+工信部联合发布《智能体规范应用与创新发展实施意见》，明确具身智能发展方向",
    "history": [
        {"date": "2026-05", "event": "网信办/发改委/工信部联合发布智能体规范应用与创新发展实施意见", "source": "天风证券 20260514"},
        {"date": "2026-05", "event": "Optimus 3预计Q3投产（同报告中提及）", "source": "天风证券 20260514"}
    ]
})
print(f"Milestones: {len(ms)} total")
save("milestones.json", ms)

# ============================================================
# STEP 7: Expand risks.json (9→15)
# ============================================================
risks = load("risks.json")
extra_risks = [
    {"segment": "稀土永磁供应", "routes": "钕铁硼/钐钴", "convergence": "已收敛", "risk_level": "中", "rationale": "中国主导全球稀土供应链(60%+)，但地缘政治可能影响出口管制；钕铁硼是电机核心材料"},
    {"segment": "电池/能源系统", "routes": "锂电池/固态电池", "convergence": "未收敛", "risk_level": "中", "rationale": "当前锂电池续航无法满足全天候工业运行，固态电池突破是机器人实用化的关键(机器人大讲堂将其列为'最易被忽视的瓶颈')"},
    {"segment": "监管与安全标准", "routes": "各国独立立法", "convergence": "未收敛", "risk_level": "中", "rationale": "人形机器人安全标准(电气/机械/AI伦理)尚未建立国际统一框架；中国标准体系(2026版)是全球首批"},
    {"segment": "关税与地缘政治", "routes": "中美/中欧贸易摩擦", "convergence": "不适用", "risk_level": "高", "rationale": "美国对华技术出口管制(芯片/设备)可能延伸至机器人核心零部件；特斯拉要求供应商具备海外产能"},
    {"segment": "市场采纳速度", "routes": "工厂ROI验证", "convergence": "不适用", "risk_level": "中", "rationale": "当前工业场景仅占出货9.2%，单台ROI周期超5年——如果首批工厂部署无法验证ROI<3年，全行业需求预期需大幅下调"},
    {"segment": "融资环境变化", "routes": "一级/二级市场", "convergence": "不适用", "risk_level": "中", "rationale": "2025Q1-2026Q1融资370亿(+221%)节奏如不可持续，大量尚未盈利的机器人企业面临现金流压力"}
]
risks["matrix"].extend(extra_risks)
print(f"Risks: {len(risks['matrix'])} total")
save("risks.json", risks)

# ============================================================
# STEP 8: Expand sources.json (20→40)
# ============================================================
sources = load("sources.json")
extra_sources = [
    {"name": "国盛证券 20260501", "topic": "三花智控：38亿机器人基地+绿的谐波墨西哥合资"},
    {"name": "国投证券 20260528", "topic": "银轮股份：1+4+N产品体系+依智灵巧合资"},
    {"name": "兴业证券 20260529", "topic": "北特科技：昆山/泰国丝杠基地建设进度"},
    {"name": "国泰海通 20260226", "topic": "五洲新春：反向式丝杠小批量订单+EPS定点"},
    {"name": "浙商证券 20251012", "topic": "恒立液压：50+款线性驱动器量产+墨西哥工厂投运"},
    {"name": "中泰证券 20250720", "topic": "豪能股份：差速器500万→1000万套+行星减速器"},
    {"name": "华泰证券 202508", "topic": "雷赛智能：30万无框+12万空心杯+灵巧手两代"},
    {"name": "财通证券 20251018", "topic": "兆威机电：ZWHAND全球首创指关节内置全驱灵巧手"},
    {"name": "交银国际 20260424", "topic": "国家电网68亿具身智能采购计划(8,500台)"},
    {"name": "汽车行业研究周报 20260305", "topic": "首个国家级人形机器人标准体系(2026版)发布"},
    {"name": "天风证券 20260514", "topic": "三部门智能体创新发展意见+Optimus Q3投产"},
    {"name": "国联民生 20260126", "topic": "伯特利：线控底盘延伸至丝杠+电机+产业基金"},
    {"name": "东北证券 20260510", "topic": "领益智造：5000台整机组装+液冷UQD批量交付"},
    {"name": "华创证券 20260120", "topic": "浙江荣泰：收购狄兹精密51%(丝杠1万套/月产能)"},
    {"name": "国信证券 20260506", "topic": "特斯拉Optimus V3年中+弗里蒙特100万台产线"},
    {"name": "国泰海通 20260425", "topic": "国家电网68亿采购+Optimus Gen3年中亮相"},
    {"name": "开源证券 20260510", "topic": "北交所具身智能22家产业链图谱全梳理"},
    {"name": "中国人工智能学会 20260429", "topic": "具身智能白皮书(2026版)—CAAI学术白皮书"},
    {"name": "亿欧智库 20260509", "topic": "2026中国具身智能商业化前沿洞察"},
    {"name": "36氪研究院 20260204", "topic": "2026年具身智能产业发展研究报告"}
]
sources["key_sources"].extend(extra_sources)
print(f"Sources: {len(sources['key_sources'])} total")
save("sources.json", sources)

print("\n===== ALL DONE =====")
print(f"Companies: {len(companies)}")
print(f"Chain layers: {len(chain['layers'])}")
print(f"Milestones: {len(ms)}")
print(f"Risks: {len(risks['matrix'])}")
print(f"Sources: {len(sources['key_sources'])}")
