/**
 * Tab 4: 估值全景
 * OEM表 + 实时A股估值表(PE/PB/PEG/EV_EBITDA) + 散点图 + 资本流入
 */
var ValuationTab = {
  _liveData: null,
  _scatterMetric: 'pe_2026e',
  _liveSortKey: 'pe_ttm',
  _liveSortDir: 'asc',  // 散点图Y轴: 'pe_2026e' | 'pe_ttm' | 'peg' | 'ev_ebitda'

  render: function() {
    var self = this;
    var data = App.getData('valuation');
    var companies = App.getData('companies');
    if (!data) {
      document.getElementById('content-body').innerHTML = '<p style="color:#7f8c8d;padding:60px;text-align:center">数据加载中...</p>';
      return;
    }

    // OEM表
    var oemRows = '';
    (data.oems || []).forEach(function(o) {
      oemRows += '<tr><td style="font-weight:600">' + o.name + '</td><td>' + o.shipments_2025 + '台</td>' +
        '<td>' + o.global_share_pct + '%</td><td style="font-size:12px">' + o.revenue_2025 + '</td>' +
        '<td style="font-size:12px">' + o.profit_2025 + '</td><td style="color:#d4a843;font-weight:600">' + o.valuation + '</td>' +
        '<td style="font-size:11px">' + o.ipo_status + '</td><td style="font-size:11px;color:#95a5a6">' + (o.note||'') + '</td></tr>';
    });

    // 散点数据(静态)
    var scatterData = [];
    (companies || []).forEach(function(c) {
      var md = c.market_data || {};
      var revShare = md.robot_rev_share ? parseFloat(String(md.robot_rev_share).replace(/[^0-9.]/g, '')) : 0;
      var pe = md.pe_2026e ? parseFloat(String(md.pe_2026e).replace(/[^0-9.]/g, '')) : 0;
      if (pe > 0 && !isNaN(pe)) scatterData.push({name:c.name, code:c.code, revShare:revShare, pe2026e:pe});
    });

    var cm = data.capital_market || {};

    // 渲染骨架(估值看板置顶)
    document.getElementById('content-body').innerHTML = '' +
      '<div class="card"><h3>估值看板 <span style="font-size:11px;color:#7f8c8d;font-weight:400">实时数据 · 腾讯+东方财富</span></h3>' +
        '<div id="live-table-container"><p style="color:#7f8c8d;text-align:center;padding:30px">正在获取实时数据...</p></div>' +
      '</div>' +

      '<div class="card"><h3>OEM 出货与估值对比</h3>' +
        '<table class="data-table"><thead><tr><th>OEM</th><th>2025出货</th><th>份额</th><th>营收</th><th>利润</th><th>估值</th><th>IPO</th><th>备注</th></tr></thead>' +
        '<tbody>' + oemRows + '</tbody></table></div>' +

      '<div class="card"><h3>二级市场: 机器人收入占比 vs 估值水平</h3>' +
        '<div style="margin-bottom:10px"><label style="font-size:12px;color:#95a5a6;margin-right:8px">Y轴指标:</label>' +
          '<select id="scatter-metric" onchange="ValuationTab._switchScatterMetric()" style="background:#2c3e50;color:#ecf0f1;border:1px solid #3d566e;padding:6px 10px;border-radius:4px;font-size:12px">' +
            '<option value="pe_2026e">2026E PE (研报静态)</option>' +
            '<option value="pe_ttm">PE TTM (实时)</option>' +
            '<option value="peg">PEG (实时)</option>' +
            '<option value="ev_ebitda">EV/EBITDA (实时)</option>' +
          '</select></div>' +
        (scatterData.length === 0
          ? '<p style="color:#7f8c8d;text-align:center;padding:30px">暂无散点数据</p>'
          : '<div style="max-width:650px;margin:0 auto"><canvas id="scatter-chart" width="600" height="380"></canvas></div>') +
        '<p style="font-size:11px;color:#7f8c8d;margin-top:8px">数据点: ' + scatterData.length + ' 个 | 切换Y轴指标可对比实时vs静态估值</p></div>' +

      '<div class="card"><h3>一级市场资本流入全景</h3>' +
        '<table class="data-table">' +
          '<tr><td style="width:240px">2025Q1-2026Q1 具身赛道融资</td><td>' + (cm.total_financing||'—') + '</td></tr>' +
          '<tr><td>人形机器人融资</td><td>' + (cm.humanoid_only||'—') + '</td></tr>' +
          '<tr><td>全球融资总额</td><td>' + (cm.global_total||'—') + '</td></tr>' +
          '<tr><td>并购重组</td><td>' + (cm.mergers||'—') + '</td></tr>' +
          '<tr><td>参与机构</td><td>' + (cm.institutions||'—') + '</td></tr>' +
          '<tr><td>百亿估值独角兽</td><td>' + (cm.unicorns||'—') + '</td></tr>' +
        '</table></div>';

    // 异步加载实时数据
    this._loadLiveData(scatterData);
    // 画散点图
    if (scatterData.length > 0) this._drawScatter(scatterData, 'pe2026e', '2026E PE (x)');
  },

  /** 加载实时A股数据 */
  _loadLiveData: function(scatterData) {
    var self = this;
    fetch('/api/live-stocks')
      .then(function(r) { return r.json(); })
      .then(function(liveData) {
        if (liveData && !liveData.error) {
          self._liveData = liveData;
          self._renderLiveTable(liveData);
        } else {
          document.getElementById('live-table-container').innerHTML =
            '<p style="color:#e74c3c;text-align:center;padding:20px">⚠ 实时数据获取失败: ' + (liveData&&liveData.error||'未知错误') + '</p>';
        }
      })
      .catch(function(e) {
        document.getElementById('live-table-container').innerHTML =
          '<p style="color:#e74c3c;text-align:center;padding:20px">⚠ 实时数据加载失败，请确认网络连接</p>';
      });
  },

  /** 渲染实时估值表格 */
  _renderLiveTable: function(liveData) {
    var companies = App.getData('companies') || [];
    var companyMap = {};
    companies.forEach(function(c) { if (c.code) companyMap[c.code] = c; });

    // Sort
    var sk = this._liveSortKey, sd = this._liveSortDir;
    liveData.sort(function(a, b) {
      var va = a[sk], vb = b[sk];
      if (va === null || va === undefined) va = sd === 'asc' ? 1e99 : -1e99;
      if (vb === null || vb === undefined) vb = sd === 'asc' ? 1e99 : -1e99;
      return sd === 'asc' ? va - vb : vb - va;
    });

    // Sortable headers helper
    var self = this;
    function _th(key, label, w) {
      var arrow = '';
      if (sk === key) arrow = sd === 'asc' ? ' ▲' : ' ▼';
      return '<th style="' + (w||'') + 'cursor:pointer;white-space:nowrap" onclick="ValuationTab._setLiveSort(\'' + key + '\')">' + label + arrow + '</th>';
    }

    var rows = '';
    liveData.forEach(function(r) {
      var c = companyMap[r.code];
      var layerRole = c ? (c.layer_role || '').substring(0, 30) : '';
      // PE颜色
      var peCls = '';
      if (r.pe_ttm !== null) {
        if (r.pe_ttm < 30) peCls = 'style="color:#2ecc71;font-weight:600"';
        else if (r.pe_ttm < 50) peCls = 'style="color:#f39c12;font-weight:600"';
        else peCls = 'style="color:#e74c3c;font-weight:600"';
      }
      // PEG颜色
      var pegCls = '';
      if (r.peg !== null) {
        if (r.peg < 1) pegCls = 'style="color:#2ecc71;font-weight:600"';
        else if (r.peg < 2) pegCls = 'style="color:#f39c12;font-weight:600"';
        else pegCls = 'style="color:#e74c3c;font-weight:600"';
      }
      // 涨跌颜色
      var chgCls = '';
      if (r.change_pct !== null) {
        chgCls = r.change_pct >= 0 ? 'style="color:#e74c3c"' : 'style="color:#2ecc71"';
      }

      rows += '<tr>' +
        '<td style="font-size:11px;color:#7f8c8d">' + r.code + '</td>' +
        '<td style="font-weight:600">' + (c ? '<a href="javascript:App.openDetail(\'' + c.id + '\')" style="color:#d4a843;text-decoration:none">' + r.name + '</a>' : r.name) + '</td>' +
        '<td>' + (r.price ? r.price.toFixed(2) : '—') + '</td>' +
        '<td ' + chgCls + '>' + (r.change_pct !== null ? (r.change_pct>0?'+':'')+r.change_pct.toFixed(2)+'%' : '—') + '</td>' +
        '<td ' + peCls + '>' + (r.pe_ttm !== null ? r.pe_ttm.toFixed(1) : '—') + '</td>' +
        '<td>' + (r.pb !== null ? r.pb.toFixed(1) : '—') + '</td>' +
        '<td ' + pegCls + '>' + (r.peg !== null ? r.peg.toFixed(2) : '—') + '</td>' +
        '<td>' + (r.ev_ebitda !== null ? r.ev_ebitda.toFixed(1) : '—') + '</td>' +
        '<td>' + (r.market_cap !== null ? r.market_cap.toFixed(0) + '亿' : '—') + '</td>' +
        '<td style="font-size:11px">' + (r.high_52w !== null && r.low_52w !== null ? r.low_52w.toFixed(1) + ' - ' + r.high_52w.toFixed(1) : '—') + '</td>' +
        '<td style="font-size:11px">' + (r.revenue_growth !== null ? r.revenue_growth.toFixed(1) + '%' : '—') + '</td>' +
        '<td style="font-size:11px;color:#95a5a6;max-width:120px">' + layerRole + '</td>' +
      '</tr>';
    });

    document.getElementById('live-table-container').innerHTML = '' +
      '<div style="overflow-x:auto">' +
      '<table class="data-table" style="font-size:12px">' +
        '<thead><tr>' +
          _th('code','代码','width:60px;') +
          '<th style="width:75px">名称</th>' +
          _th('price','现价','width:55px;') +
          _th('change_pct','涨跌%','width:55px;') +
          _th('pe_ttm','PE(TTM)','width:65px;') +
          _th('pb','PB','width:50px;') +
          _th('peg','PEG','width:55px;') +
          _th('ev_ebitda','EV/EBITDA','width:75px;') +
          _th('market_cap','总市值(亿)','width:75px;') +
          '<th style="width:80px">52周区间</th>' +
          _th('revenue_growth','营收增速%','width:70px;') +
          '<th style="width:100px">卡位</th>' +
        '</tr></thead>' +
        '<tbody>' + rows + '</tbody>' +
      '</table></div>' +
      '<p style="font-size:10px;color:#7f8c8d;margin-top:6px">数据来源: 腾讯财经(实时行情) + 东方财富(增长数据) | PEG=PE/净利润增速 | 颜色: 绿色低估 / 黄色合理 / 红色高估</p>';
  },

  /** 散点图Y轴切换 */
  _switchScatterMetric: function() {
    var sel = document.getElementById('scatter-metric');
    this._scatterMetric = sel ? sel.value : 'pe_2026e';
    this.render(); // 重新渲染(会重新加载实时数据+重画图)
  },

  /** 画散点图 */
  _drawScatter: function(scatterData, metricKey, metricLabel) {
    if (typeof Chart === 'undefined') return;
    var canvas = document.getElementById('scatter-chart');
    if (!canvas) return;
    var sd = scatterData;

    setTimeout(function() {
      if (!document.getElementById('scatter-chart')) return;
      try {
        new Chart(document.getElementById('scatter-chart').getContext('2d'), {
          type: 'scatter',
          data: {
            datasets: [{
              label: 'A股机器人标的',
              data: sd.map(function(p) { return {x: p.revShare, y: p[metricKey] || 0}; }).filter(function(p) { return p.y > 0; }),
              backgroundColor: '#d4a843', pointRadius: 9, pointHoverRadius: 12
            }]
          },
          options: {
            responsive: true, maintainAspectRatio: true,
            scales: {
              x: { title: {text:'机器人收入占比 (%)', color:'#95a5a6', display:true}, grid:{color:'#2c3e50'}, ticks:{color:'#95a5a6', callback:function(v){return v+'%'}} },
              y: { title: {text:metricLabel, color:'#95a5a6', display:true}, grid:{color:'#2c3e50'}, ticks:{color:'#95a5a6'} }
            },
            plugins: {
              tooltip: { callbacks: { label: function(ctx) { var p=sd[ctx.dataIndex]; return p?(p.name+'('+p.code+'): 收入占比'+p.revShare+'%, '+metricLabel.replace(' (x)','')+' '+p[metricKey]+'x'):''; } } },
              legend: { labels: {color:'#ecf0f1'} }
            }
          }
        });
      } catch(e) { console.warn('Scatter error:', e.message); }
    }, 300);
  },

  /** 侧边栏层级筛选 */
  filterByLayer: function(layerId) {
    this.render();
  },

  _setLiveSort: function(key) {
    if (this._liveSortKey === key) { this._liveSortDir = this._liveSortDir === 'asc' ? 'desc' : 'asc'; }
    else { this._liveSortKey = key; this._liveSortDir = 'asc'; }
    if (this._liveData) this._renderLiveTable(this._liveData);
  }
};
