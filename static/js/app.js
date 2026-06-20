/**
 * 大A人形机器人投研看板 — 主控制器
 * Tab路由、数据管理、侧边栏层级筛选、右侧详情面板
 */
var App = {
  currentTab: 'chain',
  currentLayer: 0,
  data: null,
  _radarChart: null,

  /** 初始化：绑定事件、渲染侧边栏树、加载数据 */
  async init() {
    this.bindTabs();
    this.bindDetailClose();
    this._showLoading('正在加载数据...');
    try { await this.loadAllData(); } catch(e) { console.error('Data load error:', e); }
    if (!this.data || !this.data.chain) {
      this._showError('数据加载失败，请确认服务器已启动 (python app.py)');
      return;
    }
    this._renderSidebarTree();
    this.switchTab('chain');
  },

  bindTabs() {
    var self = this;
    document.querySelectorAll('.tab').forEach(function(btn) {
      btn.addEventListener('click', function() { self.switchTab(this.dataset.tab); });
    });
  },

  bindDetailClose() {
    var self = this;
    document.getElementById('detail-close').addEventListener('click', function() { self.closeDetail(); });
  },

  /** 渲染侧边栏层级树（仅执行一次，独立于ChainTab） */
  _renderSidebarTree() {
    var layers = (this.data && this.data.chain) ? this.data.chain.layers : [];
    var tree = document.getElementById('layer-tree');
    if (!tree || !layers.length) return;
    var html = '';
    for (var i = 0; i < layers.length; i++) {
      var l = layers[i];
      var rateHTML = '';
      if (l.domestic_rate !== null && l.domestic_rate !== undefined) {
        var cls = l.domestic_rate < 20 ? 'low' : l.domestic_rate < 50 ? 'mid' : 'high';
        rateHTML = '<span class="loc-rate ' + cls + '">' + l.domestic_rate + '%</span>';
      }
      html += '<div class="layer-item" data-layer="' + l.id + '" onclick="App.selectLayer(' + l.id + ')">' +
        '<span class="id-badge">' + l.id + '</span>' + l.short_name + rateHTML + '</div>';
    }
    tree.innerHTML = html;
    this._highlightSidebar(0);
  },

  /** 侧边栏高亮指定层级 */
  _highlightSidebar(layerId) {
    document.querySelectorAll('.layer-item').forEach(function(el) {
      el.classList.toggle('active', parseInt(el.getAttribute('data-layer')) === layerId);
    });
  },

  /** 侧边栏点击 → 路由到当前Tab的层级处理 */
  selectLayer: function(layerId) {
    App.currentLayer = layerId;
    App._highlightSidebar(layerId);

    switch (App.currentTab) {
      case 'chain':
        if (typeof ChainTab !== 'undefined' && ChainTab.showLayer) ChainTab.showLayer(layerId);
        break;
      case 'stocks':
        if (typeof StocksTab !== 'undefined' && StocksTab.filterByLayer) StocksTab.filterByLayer(layerId);
        break;
      case 'signals':
        if (typeof SignalsTab !== 'undefined' && SignalsTab.filterByLayer) SignalsTab.filterByLayer(layerId);
        break;
      case 'valuation':
        if (typeof ValuationTab !== 'undefined' && ValuationTab.filterByLayer) ValuationTab.filterByLayer(layerId);
        break;
      case 'methodology':
        if (typeof MethodologyTab !== 'undefined' && MethodologyTab.highlightLayer) MethodologyTab.highlightLayer(layerId);
        break;
    }
  },

  /** 加载全部API数据 */
  async loadAllData() {
    var endpoints = ['chain', 'companies', 'milestones', 'valuation', 'risks', 'sources'];
    var data = {};
    for (var i = 0; i < endpoints.length; i++) {
      var key = endpoints[i];
      try {
        var resp = await fetch('/api/' + key);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        data[key] = await resp.json();
      } catch(e) {
        console.warn('Failed to load /api/' + key + ':', e.message);
        data[key] = null;
      }
    }
    this.data = data;
  },

  getData: function(key) {
    return (this.data && this.data[key]) ? this.data[key] : null;
  },

  _showLoading: function(msg) {
    var el = document.getElementById('content-body');
    if (el) el.innerHTML = '<p style="color:#7f8c8d;padding:60px;text-align:center;font-size:15px">' + (msg || '加载中...') + '</p>';
  },

  _showError: function(msg) {
    var el = document.getElementById('content-body');
    if (el) el.innerHTML = '<div style="text-align:center;padding:80px 40px">' +
      '<p style="color:#e74c3c;font-size:16px;margin-bottom:12px">⚠ ' + (msg || '数据加载失败') + '</p>' +
      '<button onclick="App.init()" style="margin-top:16px;background:#d4a843;color:#1a1a2e;border:none;padding:8px 24px;border-radius:6px;cursor:pointer;font-weight:600">🔄 重新加载</button></div>';
  },

  /** Tab 切换 */
  switchTab: function(tab) {
    this.currentTab = tab;
    document.querySelectorAll('.tab').forEach(function(b) {
      b.classList.toggle('active', b.dataset.tab === tab);
    });
    document.getElementById('filter-bar').innerHTML = '';
    this.closeDetail();

    // 更新侧边栏标题
    var title = document.querySelector('#sidebar h3');
    if (title) title.textContent = tab === 'chain' ? '产业链层级' : '按层级筛选';

    switch(tab) {
      case 'chain':
        if (typeof ChainTab !== 'undefined') ChainTab.showLayer(App.currentLayer);
        break;
      case 'stocks':
        if (typeof StocksTab !== 'undefined') StocksTab.render();
        break;
      case 'signals':
        if (typeof SignalsTab !== 'undefined') SignalsTab.render();
        break;
      case 'valuation':
        if (typeof ValuationTab !== 'undefined') ValuationTab.render();
        break;
      case 'methodology':
        if (typeof MethodologyTab !== 'undefined') MethodologyTab.render();
        break;
    }
  },

  /** 详情面板 */
  openDetail: function(companyId) {
    var companies = this.getData('companies') || [];
    var c = companies.find(function(x) { return x.id === companyId; });
    if (!c) return;
    var panel = document.getElementById('detail-panel');
    panel.classList.remove('hidden');
    document.getElementById('detail-name').textContent = c.name + ' (' + c.code + ')';
    document.getElementById('detail-body').innerHTML = this.buildDetailHTML(c);
    var self = this;
    setTimeout(function() { self._renderRadarChart(c); }, 200);
  },

  closeDetail: function() {
    if (this._radarChart) { this._radarChart.destroy(); this._radarChart = null; }
    document.getElementById('detail-panel').classList.add('hidden');
  },

  buildDetailHTML: function(c) {
    var total = c.score_total || 0;
    var dimLabels = ['卡点紧度','国产替代弹性','需求确定性','企业竞争力','证据强度'];
    var dimKeys = ['card_point','substitution','demand','competitiveness','evidence'];
    var scoresRows = '';
    for (var i = 0; i < dimLabels.length; i++) {
      var v = c.scores[dimKeys[i]] || 0;
      var cls = v >= 5 ? 'score-5' : v >= 4 ? 'score-4' : v >= 3 ? 'score-3' : 'score-1';
      var stars = ''; for (var si = 0; si < 5; si++) stars += si < v ? '★' : '☆';
      scoresRows += '<tr><td style="font-size:13px">' + dimLabels[i] + '</td><td class="' + cls + '" style="font-size:13px">' + stars + ' ' + v + '/5</td></tr>';
    }
    var factsItems = '';
    (c.facts || []).forEach(function(f) {
      factsItems += '<li style="padding:6px 0;font-size:13px;line-height:1.6;border-bottom:1px solid rgba(44,62,80,0.3)">' + f.text + '<span class="source-tag">[' + f.source + ']</span></li>';
    });
    var risksItems = '';
    (c.risks || []).forEach(function(r) { risksItems += '<li class="risk-item">⚠ ' + r + '</li>'; });
    return '<div class="card"><h3>五维评分 · ' + total.toFixed(1) + ' / 5.0</h3><canvas id="radar-chart" width="320" height="320" style="max-width:100%"></canvas><table class="data-table" style="margin-top:14px">' + scoresRows + '</table></div>' +
      '<div class="card"><h3>客户验证 · ' + (c.customer_level || 'N/A') + '</h3><p style="font-size:13px;color:#bdc3c7">' + (c.customer_note || '') + '</p></div>' +
      '<div class="card"><h3>关键事实</h3><ul>' + factsItems + '</ul></div>' +
      '<div class="card"><h3>主要风险</h3><ul>' + risksItems + '</ul></div>' +
      '<div class="card"><h3>核心跟踪</h3><p style="font-size:14px;color:#d4a843">' + (c.tracking || '—') + '</p></div>';
  },

  _renderRadarChart: function(c) {
    if (typeof Chart === 'undefined') return;
    var canvas = document.getElementById('radar-chart');
    if (!canvas) return;
    var ctx = canvas.getContext('2d');
    if (this._radarChart) this._radarChart.destroy();
    var dims = ['卡点紧度','国产替代弹性','需求确定性','企业竞争力','证据强度'];
    var vals = [c.scores.card_point||0, c.scores.substitution||0, c.scores.demand||0, c.scores.competitiveness||0, c.scores.evidence||0];
    try {
      this._radarChart = new Chart(ctx, {
        type: 'radar', data: { labels: dims, datasets: [{ label: c.name, data: vals, backgroundColor: 'rgba(212,168,67,0.2)', borderColor: '#d4a843', borderWidth: 2, pointBackgroundColor: '#d4a843', pointRadius: 4 }] },
        options: { responsive: true, maintainAspectRatio: true, scales: { r: { min: 0, max: 5, ticks: { stepSize: 1, color: '#95a5a6', backdropColor: 'transparent' }, grid: { color: '#2c3e50' }, pointLabels: { color: '#ecf0f1', font: { size: 11 } } } }, plugins: { legend: { display: false } } }
      });
    } catch(e) { console.warn('Radar error:', e.message); }
  }
};

document.addEventListener('DOMContentLoaded', function() { App.init(); });
