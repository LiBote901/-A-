/**
 * Tab 2: 个股筛选对比
 * 多维筛选表格 + 多选雷达图对比
 */
var StocksTab = {
  selected: new Set(),
  _all: [],
  _sortKey: 'total',
  _sortDir: 'desc',

  render: function() {
    var companies = App.getData('companies');
    if (!companies) {
      document.getElementById('content-body').innerHTML = '<p style="color:#7f8c8d;padding:60px;text-align:center">数据加载中...</p>';
      return;
    }
    this._all = companies;
    this._renderFilters();
    this._renderTable();
  },

  _renderFilters: function() {
    document.getElementById('filter-bar').innerHTML = '' +
      '<select id="filter-layer" onchange="StocksTab._applyFilter()">' +
        '<option value="all">全部层级</option>' +
        '<option value="3">执行器/关节</option>' +
        '<option value="4">精密传动</option>' +
        '<option value="5">传感器</option>' +
        '<option value="6">电机与驱动</option>' +
        '<option value="7">材料与耗材</option>' +
      '</select> ' +
      '<select id="filter-score" onchange="StocksTab._applyFilter()">' +
        '<option value="0">全部评分</option>' +
        '<option value="3">≥ 3.0 分</option>' +
        '<option value="4">≥ 4.0 分</option>' +
      '</select> ' +
      '<select id="filter-level" onchange="StocksTab._applyFilter()">' +
        '<option value="all">全部验证等级</option>' +
        '<option value="L1">L1-批量订单</option>' +
        '<option value="L2">L2-批量供货+客户</option>' +
        '<option value="L4">L4-监管级认证</option>' +
      '</select> ' +
      '<input type="text" id="filter-search" placeholder="搜索名称/代码..." oninput="StocksTab._applyFilter()" style="min-width:140px"> ' +
      '<button id="btn-compare" onclick="StocksTab._doCompare()" disabled>对比选中 (0)</button>';
  },

  _applyFilter: function() {
    this._renderTable();
  },

  _getFilters: function() {
    return {
      layer: (document.getElementById('filter-layer') || {}).value || 'all',
      minScore: parseFloat((document.getElementById('filter-score') || {}).value || 0),
      level: (document.getElementById('filter-level') || {}).value || 'all',
      search: ((document.getElementById('filter-search') || {}).value || '').toLowerCase()
    };
  },

  _renderTable: function() {
    var f = this._getFilters();
    var self = this;
    var filtered = this._all.filter(function(c) {
      if (f.layer !== 'all' && !(c.layer_ids || []).includes(parseInt(f.layer))) return false;
      if ((c.score_total || 0) < f.minScore) return false;
      if (f.level !== 'all' && c.customer_level !== f.level) return false;
      if (f.search) {
        if (c.name.toLowerCase().indexOf(f.search) === -1 && c.code.indexOf(f.search) === -1) return false;
      }
      return true;
    });

    // Sort
    var sk = this._sortKey, sd = this._sortDir;
    filtered.sort(function(a, b) {
      var va, vb;
      if (sk === 'total') { va = a.score_total || 0; vb = b.score_total || 0; }
      else { va = (a.scores && a.scores[sk]) || 0; vb = (b.scores && b.scores[sk]) || 0; }
      return sd === 'desc' ? vb - va : va - vb;
    });

    var dims = ['卡点紧度','替代弹性','需求确定性','竞争力','证据强度'];
    var keys = ['card_point','substitution','demand','competitiveness','evidence'];

    var rows = '';
    if (filtered.length === 0) {
      rows = '<tr><td colspan="11" style="text-align:center;color:#7f8c8d;padding:40px">无匹配标的，请调整筛选条件</td></tr>';
    } else {
      filtered.forEach(function(c) {
        var checked = self.selected.has(c.id) ? 'checked' : '';
        var total = c.score_total || 0;
        var totalCls = total >= 4 ? 'score-4' : total >= 3 ? 'score-3' : 'score-2';
        var sc = '';
        keys.forEach(function(k) {
          var v = c.scores[k] || 0;
          var cls = v >= 5 ? 'score-5' : v >= 4 ? 'score-4' : v >= 3 ? 'score-3' : 'score-1';
          sc += '<td class="' + cls + '">' + v + '</td>';
        });
        rows += '<tr>' +
          '<td><input type="checkbox" ' + checked + ' onchange="StocksTab._toggle(\'' + c.id + '\', this.checked)"></td>' +
          '<td><a href="javascript:void(0)" onclick="App.openDetail(\'' + c.id + '\')" style="color:#d4a843;text-decoration:none;font-weight:600">' + c.name + '</a>' +
            '<br><span style="font-size:11px;color:#7f8c8d">' + c.code + '</span></td>' +
          '<td style="font-size:12px;max-width:170px">' + c.layer_role + '</td>' +
          '<td class="' + totalCls + '" style="font-weight:700;font-size:15px">' + total.toFixed(1) + '</td>' +
          sc +
          '<td><span class="level-badge level-' + (c.customer_level || 'l9').toLowerCase() + '">' + (c.customer_level || 'L9') + '</span></td>' +
          '<td style="font-size:12px;max-width:150px">' + (c.tracking || '—') + '</td>' +
        '</tr>';
      });
    }

    var sortKeys = ['total','card_point','substitution','demand','competitiveness','evidence'];
    var sortLabels = ['总分','卡点紧度','替代弹性','需求确定性','竞争力','证据强度'];
    var sortHeaders = '';
    for (var si = 0; si < sortKeys.length; si++) {
      var arrow = '';
      if (this._sortKey === sortKeys[si]) arrow = this._sortDir === 'desc' ? ' ▼' : ' ▲';
      sortHeaders += '<th style="width:55px;cursor:pointer" onclick="StocksTab._setSort(\'' + sortKeys[si] + '\')">' + sortLabels[si] + arrow + '</th>';
    }

    document.getElementById('content-body').innerHTML = '' +
      '<table class="data-table">' +
        '<thead><tr>' +
          '<th style="width:30px">选</th>' +
          '<th style="width:95px">名称/代码</th>' +
          '<th style="width:170px">卡位环节</th>' +
          sortHeaders +
          '<th style="width:55px">验证</th>' +
          '<th>核心跟踪</th>' +
        '</tr></thead>' +
        '<tbody>' + rows + '</tbody>' +
      '</table>';

    var btn = document.getElementById('btn-compare');
    if (btn) {
      btn.textContent = '对比选中 (' + this.selected.size + ')';
      btn.disabled = this.selected.size < 2;
    }
  },

  _toggle: function(id, checked) {
    if (checked) { this.selected.add(id); }
    else { this.selected.delete(id); }
    var btn = document.getElementById('btn-compare');
    if (btn) {
      btn.disabled = this.selected.size < 2;
      btn.textContent = '对比选中 (' + this.selected.size + ')';
    }
  },

  _doCompare: function() {
    if (this.selected.size < 2) return;
    var self = this;
    var sel = Array.from(this.selected);
    var selected = this._all.filter(function(c) { return sel.indexOf(c.id) >= 0; });
    if (selected.length < 2) return;

    var dims = ['卡点紧度','替代弹性','需求确定性','竞争力','证据强度'];
    var keys = ['card_point','substitution','demand','competitiveness','evidence'];
    var colors = ['#d4a843','#e74c3c','#2ecc71','#3498db','#9b59b6','#1abc9c','#e67e22'];

    var tableRows = '';
    selected.forEach(function(c) {
      var cells = '';
      keys.forEach(function(k) {
        var v = c.scores[k] || 0;
        var cls = v >= 4 ? 'score-4' : v >= 3 ? 'score-3' : 'score-2';
        cells += '<td class="' + cls + '">' + v + '</td>';
      });
      tableRows += '<tr>' +
        '<td style="color:#d4a843;font-weight:600">' + c.name + '</td>' +
        cells +
        '<td style="font-weight:700;font-size:15px">' + (c.score_total || 0).toFixed(1) + '</td>' +
        '<td><span class="level-badge level-' + (c.customer_level || 'l9').toLowerCase() + '">' + (c.customer_level || 'L9') + '</span></td>' +
      '</tr>';
    });

    document.getElementById('content-body').innerHTML = '' +
      '<div class="card"><h3>标的对比 · ' + selected.map(function(s){return s.name;}).join(' vs ') + '</h3>' +
        '<table class="data-table" style="margin-bottom:20px">' +
          '<thead><tr><th>标的</th>' +
            dims.map(function(d){return '<th>' + d + '</th>';}).join('') +
            '<th>总分</th><th>验证</th></tr></thead>' +
          '<tbody>' + tableRows + '</tbody>' +
        '</table>' +
        '<div style="max-width:500px;margin:0 auto"><canvas id="compare-radar" width="450" height="450"></canvas></div>' +
      '</div>' +
      '<button onclick="StocksTab.render()" style="background:#2c3e50;color:#ecf0f1;border:1px solid #3d566e;padding:8px 20px;border-radius:6px;cursor:pointer;font-size:13px">← 返回列表</button>';

    // 雷达图
    if (typeof Chart === 'undefined') return;
    setTimeout(function() {
      var canvas = document.getElementById('compare-radar');
      if (!canvas) return;
      try {
        new Chart(canvas.getContext('2d'), {
          type: 'radar',
          data: {
            labels: dims,
            datasets: selected.map(function(c, i) {
              return {
                label: c.name,
                data: keys.map(function(k) { return c.scores[k] || 0; }),
                borderColor: colors[i % colors.length],
                backgroundColor: colors[i % colors.length] + '22',
                borderWidth: 2,
                pointBackgroundColor: colors[i % colors.length]
              };
            })
          },
          options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
              r: {
                min: 0, max: 5,
                ticks: { stepSize: 1, color: '#95a5a6', backdropColor: 'transparent' },
                grid: { color: '#2c3e50' },
                pointLabels: { color: '#ecf0f1', font: { size: 11 } }
              }
            }
          }
        });
      } catch(e) { console.warn('Compare radar error:', e.message); }
    }, 200);
  },

  filterByLayer: function(layerId) {
    var sel = document.getElementById('filter-layer');
    if (sel) sel.value = String(layerId);
    this._renderTable();
  },

  _setSort: function(key) {
    if (this._sortKey === key) { this._sortDir = this._sortDir === 'desc' ? 'asc' : 'desc'; }
    else { this._sortKey = key; this._sortDir = 'desc'; }
    this._renderTable();
  }
};
