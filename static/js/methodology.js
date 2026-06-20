/**
 * Tab 5: 方法论
 * 四阶段分析流程管道 + 核心数据框架
 * 点击原则标签 → 右侧详情面板展示详细说明与案例
 */
var MethodologyTab = {

  _principles: null,

  render: function() {
    // 原则详情数据（11条：10条原则 + 投资时钟）
    this._principles = [
      {
        id: 'p1', tag: '先分层级，再排公司',
        title: '原则 1: 先分层级，再排公司',
        summary: '产业链层级稀缺性判断在前，个股选择在后。不在辨析清楚产业链层级之前跳到"哪个股票好"。',
        detail: '基于9层产业链图谱（终端场景→整机→具身大脑→执行器→传动→传感器→电机→材料→设备），先识别国产化率最低、供给最紧缺的环节，再在每个环节内筛选标的。',
        cases: [
          '国产化率梯度：力矩传感器<10%（最紧缺）→ 丝杠20% → 高端PEEK 32% → 空心杯电机35% → 编码器40% → 谐波减速器50% → 控制器60% → 电池80% → 结构件90%（最充裕）',
          '同一层级内再排公司：丝杠环节 → 恒立液压（墨西哥工厂已投运/50+款线性驱动器量产） vs 北特科技（昆山工厂主体完工/尚未有丝杠批量收入） vs 五洲新春（反向式丝杠小批量订单+EPS定点）',
          '反例：直接跳到"买什么"而忽略"丝杠连环锁"（设备+模具+材料+PEEK四重约束），可能选出的是产能建设中的标的而非真正卡位的标的'
        ]
      },
      {
        id: 'p2', tag: '连环锁需连环解',
        title: '原则 2: 连环锁需连环解',
        summary: '设备+模具+材料+工艺形成交叉瓶颈，单一环节突破不够，需要四重能力同步突破。',
        detail: '人形机器人的供给侧瓶颈不是孤立的，而是相互锁定的。以丝杠为例：行星滚柱丝杠成品→C5+冷锻滚压机→精密模具设计→PEEK高端料，四个环节分别卡在不同的供应方手中。能同时覆盖多环节的公司具有稀缺性溢价。',
        cases: [
          '丝杠连环锁：锁1:行星滚柱丝杠成品（SKF/Rollvis/Ewellix主导）→ 锁2:C5+冷锻滚压机（宝飞螺/肯尼福进口依赖）→ 锁3:模具设计（国内能力不足）→ 锁4:PEEK高端料（进口占比68%）',
          '灵巧手连环锁：锁1:空心杯电机绕线机（瑞士Meteor/日本田中精机垄断）→ 锁2:微型丝杠/腱绳传动（方案未定型）→ 锁3:触觉传感器集成（未标准化）→ 锁4:力反馈闭环控制（算法未成熟）',
          '新坐标（全产业链：材料+模具+设备+产品）在冷锻领域是"连环解"的典型案例——但A股暂无丝杠环节的"全链通"标的'
        ]
      },
      {
        id: 'p3', tag: '国产化率梯度最快初筛',
        title: '原则 3: 国产化率梯度最快初筛',
        summary: '国产化率越低 → 进口替代弹性越大 → 研究优先级越高。力矩传感器<10%到结构件90%，弹性递减。',
        detail: '按国产化率从低到高排序，快速识别最值得投入研究精力的环节。国产化率<10%的环节（六维力传感器、力矩传感器）是最紧缺的国产替代方向，而国产化率>80%的环节（结构件、电池）研究优先级靠后。',
        cases: [
          '当前梯度：六维力/力矩传感器 <10%（坤维/蓝点>70%市占，均非上市）> 行星滚柱丝杠 ~20% > 高端PEEK树脂 ~32% > 空心杯电机 ~35% > 编码器 ~40% > 伺服电机 ~45% > 谐波减速器 ~50% > 控制器 ~60% > 电池 ~80% > 结构件 ~90%',
          '应用示例：在35只标的中，传感器环节（国产化率<10%）的标的应优先研究，但A股困境是龙头（坤维/蓝点/他山科技）均非上市——安培龙和柯力传感是二级市场可及的替代选项',
          '注意：国产化率低≠立即有投资机会。需交叉验证"是否有A股标的""客户验证等级""技术路线是否收敛"三个维度'
        ]
      },
      {
        id: 'p4', tag: '技术收敛决定真伪',
        title: '原则 4: 技术收敛方向决定真伪',
        summary: '只有"必然赢"的技术路线上供给瓶颈才是真卡点。技术路线未收敛时，押注单一方案的供应商面临被替代风险。',
        detail: '人形机器人产业链最大特色：技术路线尚未收敛。灵巧手传动（丝杠/腱绳/链条3种）、具身大模型（分层VLA/端到端VLA/WAM 3种）、减速器（谐波/行星/RV/摆线4种）均未定型。在路线未收敛的环节中，单一方案供应商的"卡位"可能是伪卡位。',
        cases: [
          '已收敛（低替代风险）：PEEK轻量化（刚需不可替代）、六维力传感器（物理原理唯一）、编码器（任何电机都需要）',
          '未收敛（高替代风险）：灵巧手传动方案（特斯拉Gen3走丝杠，灵巧智能DexHand走腱绳）、电子皮肤方案（6种并行，压阻式产业化最突出但尚未一统）、减速器方案（各家OEM混用谐波+行星）',
          '判断方法：跟踪头部OEM的BOM定型信号——特斯拉Optimus V3的发布将是减速器/丝杠方案收敛的关键验证节点'
        ]
      },
      {
        id: 'p5', tag: '双主线不能混排',
        title: '原则 5: 双主线不能混排',
        summary: '海外T链（订单驱动/供应链渗透逻辑）和国产本体链（份额驱动/产业集中度逻辑）的估值逻辑不同，不能在同一框架下混合排序。',
        detail: 'T链核心逻辑：战略布局×渠道关系×技术协同 → 定点/订单确认 → 量产交付。国产本体链核心逻辑：出货量份额×场景落地×AI大模型能力×IPO进程。两者驱动因素、估值锚点、风险特征完全不同。',
        cases: [
          'T链典型标的：拓普集团（IBS与执行器硬件架构一致/T链Tier0.5供应商/50亿投资30万套产能）→ 估值锚: 特斯拉Optimus量产时间表',
          '国产链典型标的：绿的谐波（50万台产能/42.52万台销量/L1-L2客户验证）→ 估值锚: 国内本体出货量+毛利率趋势',
          '警示：将"特斯拉链供应商"与"国产本体供应商"放在同一可比组内比较PE，等于用不同的估值锚混合定价——这在方法论上是错误的'
        ]
      },
      {
        id: 'p6', tag: '证据必须分级',
        title: '原则 6: 证据必须分级（L1-L9标尺）',
        summary: 'L1-L9统一客户验证标尺，L5以下不作为推荐依据。严格的证据等级制度是区分"实质标的"与"概念标的"的核心工具。',
        detail: 'L1:批量订单合同(有金额) → L2:批量供货+指名客户 → L3:定点通知书(有SOP) → L4:监管级认证(III类医疗器械证等) → L5:联合发布产品/合资公司 → L6:产线投产+产能规划明确 → L7:小批量供货(无名无量) → L8:送样测试/达成合作意向 → L9:积极布局/正在拓展',
        cases: [
          'L1级案例：福莱新材→灵心巧手10万套触觉传感器（有金额/有客户名/有交付数据）',
          'L2级案例：绿的谐波→国际头部机器人客户批量交付；拓普集团→执行器已开始批量供货',
          'L9级案例（不构成推荐依据）：仅公告"积极布局机器人赛道""设立机器人子公司"而无任何客户/产能/订单数据',
          '铁律：L5（联合发布产品/合资公司）以下不构成推荐依据；L7（小批量供货/无名无量）以下标记为"概念阶段"'
        ]
      },
      {
        id: 'p7', tag: '主动降级热门方向',
        title: '原则 7: 主动降级热门方向',
        summary: '当一个方向被市场充分定价但供给端无真实稀缺性时，主动降级并说明原因。避免在拥挤的赛道上支付情绪溢价。',
        detail: '市场热度和产业稀缺性往往不匹配。被充分讨论的方向（如谐波减速器/纯本体整机）估值溢价已经较高，而真正卡脖子的环节（如冷锻滚压机/高端PEEK树脂）可能尚未被充分认知。',
        cases: [
          '降级案例1：纯本体整机概念——头部集中（宇树+智元占67.7%），大量二三线本体厂商缺乏差异化，且宇树/智元/乐聚即将上市可直接投IPO',
          '降级案例2："大脑"概念——龙头（银河通用225亿/千寻200亿）均在一级市场，A股"具身大脑"标的多为间接参与者',
          '降级案例3：仅"布局/储备"但无客户验证的标的——L7-L9级，应明确标记为概念阶段而非纳入推荐名单',
          '升级案例：冷锻滚压机（思进智能）和冷锻模具（恒锋工具）——市场关注度低，但C5+精度设备严重依赖进口，国产替代空间大'
        ]
      },
      {
        id: 'p8', tag: '技术替代是反方理由',
        title: '原则 8: 技术替代是最重要的反方理由',
        summary: '人形机器人最大特色风险：你的"卡点"明天可能被新技术方案绕过。每个研究结论必须包含技术替代风险分析。',
        detail: '9个环节中5个技术路线未收敛。对于高替代风险环节中的公司，排序时降一档。当前状态：灵巧手传动(高)/具身大模型(高)/减速器(高)/丝杠类型(高)/电子皮肤(中)/丝杠加工(中)/电机(低)/PEEK(极低)/六维力(极低)。',
        cases: [
          '高替代风险：谐波减速器供应商——如果准直驱方案（高转矩密度电机+低减速比行星齿轮）加速渗透，谐波减速器的需求量可能低于预期',
          '低替代风险：PEEK材料供应商——无论何种机器人构型都需要结构轻量化，PEEK是PAEK家族中综合性能最优的选择',
          '应用规则：对高替代风险环节中的公司，排序时降一档；风险分析必须包含"什么技术变化会导致该公司的卡位被绕过"'
        ]
      },
      {
        id: 'p9', tag: '三个不等于铁律',
        title: '原则 9: 产能≠收入，送样≠定点，定点≠批量',
        summary: '三个"不等于"是区分"概念标的"与"实质标的"的核心判断标准。产能建设进度不能等同于收入确认进度。',
        detail: '产能建设（capex）是供给端的动作，收入取决于需求端的兑现（OEM量产节奏和采购决策）。送样是技术验证的开始，距离定点通知书（SOP时间线确认）还有18-24个月。定点也不能直接等同于批量交付——OEM可能在量产前调整供应商或技术方案。',
        cases: [
          '北特科技案例（产能≠收入）：昆山工厂主体已施工完毕、泰国项目有序施工中，但报告明确写"下游客户产品方案、量产时间、规模、价格均存在不确定性"。丝杠实际收入为零。',
          '安培龙案例（送样≠定点）：力传感器产品已完成开发，合作天机智能/埃斯顿，但公司自述"力传感器在人形机器人实现批量化应用仍需较长时间"。力传感器收入仅0.20亿（总营收11.83亿的1.7%）。',
          '判断标准：产能建设完成+获得定点通知书+有明确SOP时间线，三个条件同时满足才能推算出收入时间表'
        ]
      },
      {
        id: 'p10', tag: '转型标的必须分段估值',
        title: '原则 10: 转型标的必须分段估值',
        summary: '主业PE + 转型期权价值，不能混同估值或线性外推机器人业务贡献。多数A股"机器人概念股"的机器人收入占比<5%。',
        detail: '公司总价值 = 第一曲线(主业) × 成熟PE + 第二曲线(转型) × 成长PE × 成功率折现 + 第三曲线(孵化) × 期权价值。对于机器人收入占比<5%的标的，强行用PE法为"看不见的远期收入"定价本质上是为期权买单。',
        cases: [
          '拓普集团：电驱系统2024年收入仅0.13亿（总营收266亿的0.05%），PE~40x中隐含的机器人期权远大于实际收入贡献。正确估值：汽车主业25-30x PE + 机器人执行器远期市场空间折现',
          '宁波华翔：机器人收入0.25亿（0.10%），毛利率仅11.63%，PE~16x低于可比公司~33.5x。但这不一定意味"估值洼地"——代工模式毛利率低是结构性特征，不是暂时性导入期现象',
          '崧盛股份案例（多曲线叠加）：LED驱动(15x PE) + 储能逆变器(25x PE × 0.6成功率) + 航天减速器(纯期权)。三条曲线不能混同估值'
        ]
      },
      {
        id: 'p11', tag: '投资时钟四阶段节奏',
        title: '投资时钟: 四阶段节奏',
        summary: '人形机器人产业链投资节奏分为四个阶段，每个阶段的核心主题和重点配置方向不同。当前(2026H2)处于第一阶段中后期。',
        detail: '第一阶段(2026H2-2027)：0→1，核心零部件国产替代+汽车制造场景验证。第二阶段(2027-2028)：1→10，成本曲线拐点+3C精密装配+医疗护理。第三阶段(2028-2030)：10→100，家庭试点+固态电池突破+跨体态迁移。第四阶段(2030+)：100→N，ToC放量+泛化能力成熟。',
        cases: [
          '第一阶段重点方向：丝杠/减速器/六维力传感器/编码器——供给约束最紧、国产化率最低的环节',
          '第二阶段重点方向：规模化降本受益的零部件+灵巧手——成本拐点出现后，量价齐升的弹性最大',
          '第三阶段重点方向：传感器（价值量提升）+ PEEK/材料（用量提升）——单台用量随智能化程度提高而增加',
          '当前阶段信号：特斯拉Optimus V3发布(即将)→汽车百台级部署(待确认)→六维力国产验证(进行中)→整机成本<15万(待达成)',
          '缩圈信号（招商证券2026核心主题）：当OEM开始从200-300家供应商缩圈到30-50家时，被选中的供应商将享受"赢家通吃"溢价——当前仍处扩圈阶段，缩圈尚未发生'
        ]
      }
    ];

    // === 核心逻辑链 ===
    var topHTML = '' +
      '<div class="card" style="border-left:3px solid #d4a843">' +
        '<h3>核心逻辑链</h3>' +
        '<div style="display:flex;align-items:center;gap:10px;margin-top:12px;flex-wrap:wrap;font-size:12px;color:#bdc3c7">' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">物理AI系统变革</span>' +
          '<span style="color:#7f8c8d">→</span>' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">供给端多层连环约束</span>' +
          '<span style="color:#7f8c8d">→</span>' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">技术路线未收敛</span>' +
          '<span style="color:#7f8c8d">→</span>' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">找到必然赢路线上的瓶颈</span>' +
          '<span style="color:#7f8c8d">→</span>' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">交叉验证证据</span>' +
          '<span style="color:#7f8c8d">→</span>' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">排出优先级</span>' +
          '<span style="color:#7f8c8d">→</span>' +
          '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px">动态跟踪技术收敛信号</span>' +
        '</div>' +
      '</div>';

    // === 四阶段管道 ===
    var self = this;
    var stages = [
      {
        num: 1, color: '#d4a843', title: '扫描定位', en: 'Scan & Locate',
        desc: '绘制9层产业链图谱，按国产化率梯度排序，识别连环锁瓶颈',
        tagIds: ['p1','p3','p2']
      },
      {
        num: 2, color: '#f39c12', title: '深度分析', en: 'Deep Analysis',
        desc: '判断技术路线收敛方向，双主线并行评估，五维评分+L1-L9标尺验证',
        tagIds: ['p4','p5','p6']
      },
      {
        num: 3, color: '#e74c3c', title: '反向验证', en: 'Adversarial Check',
        desc: '红灯词汇筛查，技术替代风险评估，主动降级被充分定价但无稀缺性的方向',
        tagIds: ['p7','p8','p9']
      },
      {
        num: 4, color: '#2ecc71', title: '决策输出', en: 'Decision & Output',
        desc: '分段估值，四阶段投资时钟定位，输出优先研究名单',
        tagIds: ['p10','p11']
      }
    ];

    var pipelineHTML = '<div class="method-pipeline">';
    stages.forEach(function(s, i) {
      var isLast = i === stages.length - 1;
      // 获取该阶段的标签
      var tagsHTML = '';
      s.tagIds.forEach(function(tid) {
        var p = self._principles.find(function(x) { return x.id === tid; });
        if (p) {
          tagsHTML += '<span class="method-tag-clickable" onclick="MethodologyTab._openPrinciple(\'' + tid + '\')">' + p.tag + '</span>';
        }
      });

      pipelineHTML += '' +
        '<div class="method-stage">' +
          '<div class="method-stage-node">' +
            '<div class="method-stage-circle" style="background:' + s.color + '">' + s.num + '</div>' +
            (isLast ? '' : '<div class="method-stage-line"></div>') +
          '</div>' +
          '<div class="method-stage-body">' +
            '<div class="method-stage-header">' +
              '<h3>' + s.title + ' <span>' + s.en + '</span></h3>' +
            '</div>' +
            '<p>' + s.desc + '</p>' +
            '<div class="method-stage-tags">' + tagsHTML + '</div>' +
          '</div>' +
        '</div>';
    });
    pipelineHTML += '</div>';

    // === 核心数据框架 ===
    var dataHTML = '' +
      '<div class="card" style="margin-top:20px"><h3>核心数据框架</h3>' +
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:12px">' +
          '<div style="background:#1a1a2e;border-radius:6px;padding:14px">' +
            '<h4 style="font-size:12px;color:#7f8c8d;margin-bottom:10px">国产化率梯度</h4>' +
            '<div style="display:flex;align-items:center;height:8px;border-radius:4px;overflow:hidden;background:#2c3e50;margin-bottom:6px">' +
              '<div style="width:9%;height:100%;background:#e74c3c"></div>' +
              '<div style="width:10%;height:100%;background:#e67e22"></div>' +
              '<div style="width:10%;height:100%;background:#f39c12"></div>' +
              '<div style="width:15%;height:100%;background:#f1c40f"></div>' +
              '<div style="width:56%;height:100%;background:#2ecc71"></div>' +
            '</div>' +
            '<div style="font-size:10px;color:#7f8c8d;display:flex;justify-content:space-between">' +
              '<span>力矩 <10%</span><span>丝杠 20%</span><span>电机 35%</span><span>减速器 50%</span><span>结构件 90%</span>' +
            '</div>' +
          '</div>' +
          '<div style="background:#1a1a2e;border-radius:6px;padding:14px">' +
            '<h4 style="font-size:12px;color:#7f8c8d;margin-bottom:10px">L1-L9 客户验证标尺</h4>' +
            '<div style="display:flex;align-items:center;height:8px;border-radius:4px;overflow:hidden;background:#2c3e50;margin-bottom:6px">' +
              '<div style="width:11%;height:100%;background:#2ecc71"></div>' +
              '<div style="width:11%;height:100%;background:#27ae60"></div>' +
              '<div style="width:11%;height:100%;background:#f39c12"></div>' +
              '<div style="width:67%;height:100%;background:#e74c3c"></div>' +
            '</div>' +
            '<div style="font-size:10px;color:#7f8c8d;display:flex;justify-content:space-between">' +
              '<span>L1-L2 批量交付</span><span>L3-L4 定点/认证</span><span>L5-L6 送样/产线</span><span>L7-L9 概念/布局</span>' +
            '</div>' +
          '</div>' +
          '<div style="background:#1a1a2e;border-radius:6px;padding:14px">' +
            '<h4 style="font-size:12px;color:#7f8c8d;margin-bottom:10px">五维评分卡（权重）</h4>' +
            '<div style="font-size:11px;line-height:2.2;color:#bdc3c7">' +
              '<div>卡点紧度 25% &nbsp;|&nbsp; 国产替代弹性 20% &nbsp;|&nbsp; 需求确定性 20%</div>' +
              '<div>企业竞争力 20% &nbsp;|&nbsp; 证据强度 15% &nbsp;|&nbsp; - 技术替代风险调节</div>' +
            '</div>' +
          '</div>' +
          '<div style="background:#1a1a2e;border-radius:6px;padding:14px">' +
            '<h4 style="font-size:12px;color:#7f8c8d;margin-bottom:10px">四阶段投资时钟</h4>' +
            '<div style="font-size:11px;line-height:2;color:#bdc3c7">' +
              '<div><span style="color:#d4a843">1. 0→1</span> (2026H2-2027) 零部件国产替代 + 汽车场景验证</div>' +
              '<div><span style="color:#f39c12">2. 1→10</span> (2027-2028) 成本拐点 + 3C精密装配</div>' +
              '<div><span style="color:#e74c3c">3. 10→100</span> (2028-2030) 家庭试点 + 固态电池</div>' +
              '<div><span style="color:#2ecc71">4. 100→N</span> (2030+) ToC放量 + 泛化成熟</div>' +
            '</div>' +
          '</div>' +
        '</div>' +
      '</div>';

    document.getElementById('content-body').innerHTML = '' +
      topHTML +
      '<div class="card" style="margin-top:16px"><h3>分析流程</h3><p style="font-size:11px;color:#7f8c8d;margin-bottom:12px">点击标签查看详细说明与案例</p>' + pipelineHTML + '</div>' +
      dataHTML +
      '<div class="card" style="text-align:center;color:#7f8c8d;font-size:12px;line-height:2;margin-top:16px">' +
        '数据来源: 293份券商研报 (2025.07-2026.06) | serenity-skill 体系 | 仅供参考</div>' +
      '<div style="height:20px"></div>';
  },

  /** 点击原则标签 → 打开右侧详情面板 */
  _openPrinciple: function(pid) {
    var p = (this._principles || []).find(function(x) { return x.id === pid; });
    if (!p) return;

    var panel = document.getElementById('detail-panel');
    panel.classList.remove('hidden');
    document.getElementById('detail-name').textContent = p.title;

    var casesHTML = '';
    (p.cases || []).forEach(function(c) {
      casesHTML += '<div style="padding:8px 0;border-bottom:1px solid #2c3e50;font-size:12px;line-height:1.7;color:#bdc3c7">' + c + '</div>';
    });

    document.getElementById('detail-body').innerHTML = '' +
      '<div class="card"><h3>概述</h3><p style="font-size:13px;line-height:1.8;color:#bdc3c7">' + p.summary + '</p></div>' +
      '<div class="card"><h3>详细说明</h3><p style="font-size:13px;line-height:1.8;color:#bdc3c7">' + p.detail + '</p></div>' +
      '<div class="card"><h3>案例与数据</h3>' + casesHTML + '</div>';
  },

  highlightLayer: function(layerId) {
    var map = {
      0: [1, 9, 10], 1: [2, 5, 7], 2: [2, 6, 8],
      3: [3, 4, 7], 4: [3, 4, 9], 5: [4, 6, 8],
      6: [3, 4, 5], 7: [3, 9, 10], 8: [3, 4, 10]
    };
    var highlights = map[layerId] || [];
    this.render();
    var self = this;
    setTimeout(function() {
      var tags = document.querySelectorAll('.method-tag-clickable');
      tags.forEach(function(tag) {
        var pid = tag.getAttribute('onclick').match(/'([^']+)'/)[1];
        var p = self._principles.find(function(x) { return x.id === pid; });
        if (!p) return;
        // Check if any matched number corresponds to this principle
        var matched = false;
        if (highlights.indexOf(1)>=0 && pid==='p1') matched=true;
        if (highlights.indexOf(2)>=0 && pid==='p2') matched=true;
        if (highlights.indexOf(3)>=0 && pid==='p3') matched=true;
        if (highlights.indexOf(4)>=0 && pid==='p4') matched=true;
        if (highlights.indexOf(5)>=0 && pid==='p5') matched=true;
        if (highlights.indexOf(6)>=0 && pid==='p6') matched=true;
        if (highlights.indexOf(7)>=0 && pid==='p7') matched=true;
        if (highlights.indexOf(8)>=0 && pid==='p8') matched=true;
        if (highlights.indexOf(9)>=0 && pid==='p9') matched=true;
        if (highlights.indexOf(10)>=0 && pid==='p10') matched=true;
        if (matched) {
          tag.style.background = '#d4a843';
          tag.style.color = '#1a1a2e';
          tag.style.fontWeight = '600';
        }
      });
      var body = document.getElementById('content-body');
      if (body) {
        var layers = App.getData('chain');
        var name = '';
        if (layers) { var l = layers.layers.find(function(x){return x.id===layerId}); if(l) name = l.name; }
        var hint = document.createElement('div');
        hint.innerHTML = '<p style="color:#d4a843;font-size:12px;margin-bottom:8px">当前层级: ' + (name || ('Layer '+layerId)) + ' | 相关原则 ' + highlights.length + ' 条</p>';
        body.insertBefore(hint, body.firstChild);
      }
    }, 100);
  }
};
