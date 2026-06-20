/**
 * Tab 5: 方法论
 * 10条核心原则 + 可勾选自查清单
 */
var MethodologyTab = {

  render: function() {
    var principles = [
      '<strong>先分层级，再排公司</strong> — 产业链层级稀缺性判断在前，个股选择在后',
      '<strong>技术收敛方向决定真伪</strong> — 只有"必然赢"路线上的瓶颈才是真卡点',
      '<strong>连环锁需连环解</strong> — 设备+模具+材料+工艺，需跨环节评估',
      '<strong>国产化率梯度最快初筛</strong> — 力矩传感器&lt;10% → 结构件90%，弹性递减',
      '<strong>双主线不能混排</strong> — T链(订单驱动)和国产链(份额驱动)逻辑不同',
      '<strong>证据必须分级</strong> — L1-L9统一标尺，L5以下不作为推荐依据',
      '<strong>主动降级热门方向</strong> — 被充分定价但无真实稀缺性 → 降级并说明原因',
      '<strong>技术替代是最重要的反方理由</strong> — 人形机器人最大特色风险',
      '<strong>产能≠收入，送样≠定点，定点≠批量</strong> — 三个"不等于"铁律',
      '<strong>转型标的必须分段估值</strong> — 主业PE + 转型期权，不混同不线性外推'
    ];

    var checklist = [
      '产业链层级排完了吗？(在列公司之前)',
      '稀缺层判断有物理/认证/产能依据吗？',
      '每家公司能说清楚它卡住了什么环节吗？',
      '至少有一个强证据(L1-L4)支撑核心判断吗？',
      '客户验证等级标注了吗？(L1-L9)',
      '技术替代风险分析了吗？',
      '是否区分了"产能建设"和"收入确认"？',
      '机器人收入占比 vs PE 是否合理？',
      '"什么情况下判断错了"说清楚了吗？',
      '下一步具体查什么写清楚了吗？'
    ];

    var pHTML = '';
    principles.forEach(function(p, i) {
      pHTML += '<li style="padding:8px 0;font-size:14px;line-height:1.7">' + (i+1) + '. ' + p + '</li>';
    });

    var cHTML = '';
    checklist.forEach(function(q, i) {
      cHTML += '<label style="display:flex;align-items:center;gap:10px;margin:8px 0;font-size:14px;cursor:pointer;padding:6px 0">' +
        '<input type="checkbox" onchange="this.parentElement.style.opacity=this.checked?\'0.5\':\'1\'" style="width:16px;height:16px;cursor:pointer">' +
        '<span>' + (i+1) + '. ' + q + '</span></label>';
    });

    document.getElementById('content-body').innerHTML = '' +
      '<div class="card">' +
        '<h3>方法论核心原则</h3>' +
        '<ol style="line-height:2.2;padding-left:20px">' + pHTML + '</ol>' +
      '</div>' +

      '<div class="card">' +
        '<h3>A股人形机器人快速自查清单</h3>' +
        '<p style="font-size:12px;color:#7f8c8d;margin-bottom:8px">逐项检查，勾选表示已确认</p>' +
        cHTML +
      '</div>' +

      '<div class="card" style="text-align:center;color:#7f8c8d;font-size:13px;line-height:2">' +
        '完整方法论：<a href="file:///C:/Users/17009/Desktop/test/人形机器人投研方法论_最终版_v2.0.md" style="color:#d4a843">方法论 v2.0</a> | ' +
        '<a href="file:///C:/Users/17009/Desktop/test/人形机器人产业链投资逻辑全景.md" style="color:#d4a843">投资逻辑全景</a><br>' +
        '数据来源：293份券商研报 (2025.07-2026.06) | serenity-skill 体系 | 仅供参考' +
      '</div>';
  },

  highlightLayer: function(layerId) {
    var map = {
      0: [1, 9, 10],       // 终端场景 → 先分层级、产能≠收入、转型分段估值
      1: [2, 5, 7],        // 整机 → 技术收敛、双主线、主动降级
      2: [2, 6, 8],        // AI → 技术收敛、证据分级、技术替代风险
      3: [3, 4, 7],        // 执行器 → 连环锁、国产化率梯度、主动降级
      4: [3, 4, 9],        // 传动 → 连环锁、国产化率梯度、产能≠收入
      5: [4, 6, 8],        // 传感器 → 国产化率梯度、证据分级、技术替代
      6: [3, 4, 5],        // 电机 → 连环锁、国产化率梯度、双主线
      7: [3, 9, 10],       // 材料 → 连环锁、产能≠收入、转型分段估值
      8: [3, 4, 10]        // 设备 → 连环锁、国产化率梯度、转型分段估值
    };
    var highlights = map[layerId] || [];
    // Re-render with highlight
    this.render();
    setTimeout(function() {
      var items = document.querySelectorAll('#content-body ol li');
      items.forEach(function(li, i) {
        if (highlights.indexOf(i + 1) >= 0) {
          li.style.borderLeft = '3px solid #d4a843';
          li.style.paddingLeft = '12px';
          li.style.background = 'rgba(212,168,67,0.08)';
          li.style.borderRadius = '0 4px 4px 0';
        }
      });
      // Add hint
      var body = document.getElementById('content-body');
      if (body) {
        var hint = document.createElement('div');
        var layers = App.getData('chain');
        var name = '';
        if (layers) { var l = layers.layers.find(function(x){return x.id===layerId}); if(l) name = l.name; }
        hint.innerHTML = '<p style="color:#d4a843;font-size:12px;margin-bottom:12px">当前层级: ' + (name || ('Layer '+layerId)) + ' — 高亮该层最相关的方法论原则 (' + highlights.length + ' 条)</p>';
        body.insertBefore(hint, body.firstChild);
      }
    }, 100);
  }
};
