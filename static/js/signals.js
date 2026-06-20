/**
 * Tab 3: 拐点信号仪表盘
 * 支持侧边栏层级筛选 → 仅展示影响该层的信号
 * 每张卡片显示关联的产业链层级标签
 */
var SignalsTab = {
  _list: [],
  _filteredLayer: null,   // null = 全部, number = 筛选层级

  render: function() {
    var milestones = App.getData('milestones');
    if (!milestones) {
      document.getElementById('content-body').innerHTML = '<p style="color:#7f8c8d;padding:60px;text-align:center">数据加载中...</p>';
      return;
    }
    this._list = milestones;

    // 如果当前有激活的层级筛选，应用过滤
    var display = milestones;
    if (this._filteredLayer !== null) {
      display = milestones.filter(function(m) {
        return (m.layer_ids || []).indexOf(SignalsTab._filteredLayer) >= 0;
      });
    }

    this._renderCards(display, this._filteredLayer);
  },

  /** 统一渲染卡片 + 统计 + 层级标签 */
  _renderCards: function(milestones, activeLayerId) {
    var layers = App.getData('chain');
    var layerMap = {};
    if (layers) {
      layers.layers.forEach(function(l) { layerMap[l.id] = l.short_name; });
    }

    // 统计
    var trig = 0, appr = 0, pend = 0;
    milestones.forEach(function(m) {
      if (m.status === 'triggered') trig++;
      else if (m.status === 'approaching') appr++;
      else pend++;
    });

    var labels = { approaching: '接近中', triggered: '已触发', pending: '未触发' };

    // 筛选提示条
    var filterBar = '';
    if (activeLayerId !== null) {
      var ln = '';
      if (layers) { var fl = layers.layers.find(function(x){return x.id===activeLayerId}); if(fl) ln = fl.name; }
      filterBar = '<div style="background:#2c3e50;padding:10px 16px;border-radius:8px;margin-bottom:20px;display:flex;align-items:center;justify-content:space-between">' +
        '<span style="font-size:13px">筛选层级: <span style="color:#d4a843;font-weight:600">' + (ln || ('Layer '+activeLayerId)) + '</span> — 相关信号 <strong>' + milestones.length + '</strong> 个 (全部 ' + (this._list||[]).length + ' 个)</span>' +
        '<button onclick="SignalsTab._clearFilter()" style="background:#d4a843;color:#1a1a2e;border:none;padding:6px 14px;border-radius:6px;cursor:pointer;font-size:12px;font-weight:600">显示全部</button>' +
        '</div>';
    }

    // 统计盒
    var statsHTML = '<div style="display:flex;gap:16px;margin-bottom:24px">' +
      '<div class="stat-box"><span style="color:#2ecc71;font-size:28px;font-weight:700">' + trig + '</span><br>已触发</div>' +
      '<div class="stat-box"><span style="color:#f39c12;font-size:28px;font-weight:700">' + appr + '</span><br>接近中</div>' +
      '<div class="stat-box"><span style="color:#7f8c8d;font-size:28px;font-weight:700">' + pend + '</span><br>未触发</div>' +
      '</div>';

    // 卡片
    var self = this;
    var cardsHTML = '';
    if (milestones.length === 0) {
      cardsHTML = '<p style="color:#7f8c8d;text-align:center;padding:60px">该层级暂无关联信号，请尝试其他层级或<a href="javascript:SignalsTab._clearFilter()" style="color:#d4a843">显示全部</a></p>';
    } else {
      cardsHTML = '<div class="signal-grid">';
      milestones.forEach(function(m, i) {
        // 层级标签
        var layerTags = '';
        (m.layer_ids || []).forEach(function(lid) {
          var name = layerMap[lid] || ('L'+lid);
          var isActive = (activeLayerId !== null && lid === activeLayerId);
          layerTags += '<span style="display:inline-block;padding:2px 6px;margin:1px;border-radius:4px;font-size:10px;' +
            (isActive ? 'background:#d4a843;color:#1a1a2e;font-weight:600' : 'background:#2c3e50;color:#95a5a6') + '">' + name + '</span>';
        });

        cardsHTML += '<div class="card signal-card status-' + m.status + '" style="cursor:pointer" data-idx="' + i + '">' +
          '<div style="display:flex;align-items:flex-start;gap:8px">' +
            '<span class="status-dot ' + m.status + '" style="margin-top:3px"></span>' +
            '<div style="flex:1"><h3 style="margin:0;font-size:14px">' + m.name + '</h3>' +
              '<div style="margin-top:6px">' + layerTags + '</div></div>' +
          '</div>' +
          '<p style="font-size:13px;color:#95a5a6;margin-top:10px;line-height:1.6">' + m.description + '</p>' +
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px">' +
            '<span style="font-size:12px;color:' + (m.status === 'triggered' ? '#2ecc71' : m.status === 'approaching' ? '#f39c12' : '#7f8c8d') + '">' + (labels[m.status] || '') + '</span>' +
            '<span style="font-size:11px;color:#7f8c8d">最近: ' + (m.history.length ? m.history[m.history.length-1].date : '—') + '</span>' +
          '</div></div>';
      });
      cardsHTML += '</div>';
    }

    document.getElementById('content-body').innerHTML = filterBar + statsHTML + cardsHTML;

    // 绑定点击
    var displayList = milestones;
    document.querySelectorAll('.signal-card').forEach(function(el) {
      el.addEventListener('click', function() {
        var idx = parseInt(this.getAttribute('data-idx'));
        if (displayList[idx]) SignalsTab._showDetailFor(displayList[idx]);
      });
    });
  },

  /** 侧边栏层级筛选入口 */
  filterByLayer: function(layerId) {
    this._filteredLayer = layerId;
    this.render();
  },

  /** 清除筛选 */
  _clearFilter: function() {
    this._filteredLayer = null;
    // 清除侧边栏高亮
    document.querySelectorAll('.layer-item').forEach(function(el) { el.classList.remove('active'); });
    this.render();
  },

  /** 查看某条信号详情（同时显示关联层级） */
  _showDetailFor: function(m) {
    if (!m) return;
    var layers = App.getData('chain');
    var layerMap = {};
    if (layers) { layers.layers.forEach(function(l) { layerMap[l.id] = l.short_name; }); }

    var layerTags = '';
    (m.layer_ids || []).forEach(function(lid) {
      var name = layerMap[lid] || ('Layer '+lid);
      layerTags += '<span style="display:inline-block;padding:3px 8px;margin:2px;background:#2c3e50;border-radius:4px;font-size:11px;color:#bdc3c7">' + name + '</span>';
    });

    var labels = { approaching: '接近中', triggered: '已触发', pending: '未触发' };
    var eventsHTML = '';
    m.history.forEach(function(h) {
      eventsHTML += '<div style="padding:10px 0;border-bottom:1px solid #2c3e50">' +
        '<span style="color:#d4a843;font-weight:600;font-size:13px">' + h.date + '</span>' +
        '<p style="margin:4px 0 0;font-size:13px;line-height:1.6">' + h.event + '</p>' +
        '<span style="font-size:11px;color:#7f8c8d">来源: ' + h.source + '</span></div>';
    });

    var panel = document.getElementById('detail-panel');
    panel.classList.remove('hidden');
    document.getElementById('detail-name').textContent = m.name;
    document.getElementById('detail-body').innerHTML =
      '<div class="card"><h3>信号详情</h3>' +
        '<p style="font-size:14px;line-height:1.8;color:#bdc3c7">' + m.description + '</p>' +
        '<p style="margin-top:8px;font-size:13px">状态: <span style="color:' + (m.status === 'triggered' ? '#2ecc71' : m.status === 'approaching' ? '#f39c12' : '#7f8c8d') + ';font-weight:600">' + (labels[m.status] || m.status) + '</span></p>' +
        '<div style="margin-top:10px"><span style="font-size:12px;color:#7f8c8d">关联产业链层级: </span>' + (layerTags || '—') + '</div>' +
      '</div>' +
      '<div class="card"><h3>追踪历史</h3>' + eventsHTML + '</div>';
  }
};
