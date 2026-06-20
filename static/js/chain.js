/**
 * Tab 1: 产业链层级导航
 * 左侧层级树点击 → 中央区展示层级详情、国产化率进度条、连环锁、标的chips
 */
var ChainTab = {
  _layers: null,

  render: function() {
    var data = App.getData('chain');
    if (!data) {
      document.getElementById('content-body').innerHTML = '<p style="color:#7f8c8d;padding:60px;text-align:center">数据加载中...</p>';
      return;
    }
    this._layers = data.layers;
    // sidebar tree already rendered by App._renderSidebarTree()
    this.showLayer(App.currentLayer || 0);
  },

  showLayer: function(layerId) {
    var layers = this._layers || (App.getData('chain') || {}).layers || [];
    var layer = layers.find(function(l) { return l.id === layerId; });
    if (!layer) return;

    // 更新树高亮
    document.querySelectorAll('.layer-item').forEach(function(el) {
      el.classList.toggle('active', parseInt(el.getAttribute('data-layer')) === layerId);
    });

    // === 封面区数据 ===
    var pct = (layer.domestic_rate !== null && layer.domestic_rate !== undefined) ? layer.domestic_rate : null;
    var barColor = pct !== null ? (pct < 20 ? '#e74c3c' : pct < 50 ? '#f39c12' : '#2ecc71') : '#7f8c8d';

    // 连环锁标签（细线边框）
    var locksCover = '';
    if (layer.bottleneck_locks && layer.bottleneck_locks.length > 0) {
      locksCover = '<div style="margin-top:12px">' +
        layer.bottleneck_locks.map(function(lk) {
          return '<span style="display:inline-block;padding:3px 10px;margin:2px 4px 2px 0;border:1px solid #e74c3c;border-radius:4px;font-size:11px;color:#e74c3c">' + lk + '</span>';
        }).join('') + '</div>';
    }

    // 标的 chips
    var companiesCover = '';
    if (layer.companies && layer.companies.length > 0) {
      companiesCover = '<div style="margin-top:14px">';
      layer.companies.forEach(function(c) {
        var id = ChainTab._findId(c);
        if (id) {
          companiesCover += '<span class="company-chip" onclick="event.stopPropagation();App.openDetail(\'' + id + '\')">' + c + '</span>';
        } else {
          companiesCover += '<span class="company-chip" style="opacity:0.5;cursor:default">' + c + '</span>';
        }
      });
      companiesCover += '</div>';
    }

    // 右侧数据卡片
    var rightPanel = '';
    if (pct !== null) {
      rightPanel += '' +
        '<div class="ring-chart-container">' +
          '<div class="ring-chart" style="--pct:' + pct + ';--color:' + barColor + '">' +
            '<svg viewBox="0 0 120 120" width="100" height="100">' +
              '<circle cx="60" cy="60" r="52" fill="none" stroke="#2c3e50" stroke-width="10"/>' +
              '<circle cx="60" cy="60" r="52" fill="none" stroke="' + barColor + '" stroke-width="10" ' +
                'stroke-dasharray="' + (pct * 3.267) + ' 326.7" stroke-linecap="round" ' +
                'transform="rotate(-90 60 60)"/>' +
            '</svg>' +
            '<div class="ring-center">' +
              '<span class="ring-value" style="color:' + barColor + '">' + pct + '%</span>' +
              '<span class="ring-label">国产化率</span>' +
            '</div>' +
          '</div>' +
        '</div>';
    }
    if (layer.value_share !== null && layer.value_share !== undefined) {
      rightPanel += '<div style="text-align:center;margin-top:10px"><span style="font-size:11px;color:#7f8c8d">整机成本占比</span><br>' +
        '<span style="font-size:24px;font-weight:700;color:#d4a843">~' + layer.value_share + '%</span></div>';
    }
    rightPanel += '<div style="text-align:center;margin-top:10px;font-size:11px;color:#7f8c8d">标的数量<br><span style="font-size:20px;font-weight:600;color:#ecf0f1">' + (layer.companies ? layer.companies.length : 0) + ' 家</span></div>';

    // === 正文双列 ===
    var leftCol = '';
    if (layer.sub_segments) {
      leftCol += '<div class="body-card"><h3>子领域细分</h3><div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px">' +
        layer.sub_segments.map(function(s) { return '<span style="background:#2c3e50;padding:5px 10px;border-radius:4px;font-size:12px">' + s + '</span>'; }).join('') +
        '</div></div>';
    }
    if (layer.supply_demand) {
      leftCol += '<div class="body-card"><h3>供需格局</h3><p style="font-size:13px;line-height:1.7;color:#bdc3c7;margin-top:8px">' + layer.supply_demand + '</p></div>';
    }

    var rightCol = '';
    if (layer.key_metrics) {
      rightCol += '<div class="body-card"><h3>关键数据</h3><ul style="line-height:2;margin-top:6px;padding-left:16px">' +
        layer.key_metrics.map(function(m) { return '<li style="font-size:13px;color:#bdc3c7">' + m + '</li>'; }).join('') +
        '</ul></div>';
    }
    if (layer.recent_dev) {
      rightCol += '<div class="body-card"><h3>近期动态</h3><ul style="line-height:2;margin-top:6px;padding-left:16px">' +
        layer.recent_dev.map(function(d) { return '<li style="font-size:13px;color:#bdc3c7">' + d + '</li>'; }).join('') +
        '</ul></div>';
    }

    var desc = layer.description || '';
    if (desc.length > 150) desc = desc.substring(0, 150) + '...';

    document.getElementById('content-body').innerHTML = '' +
      // 封面区
      '<div class="cover-card">' +
        '<div class="cover-left">' +
          '<div class="cover-title">Layer ' + layer.id + ': ' + layer.name +
            ' <span style="font-size:14px;color:#7f8c8d;font-weight:400">(' + layer.short_name + ')</span></div>' +
          '<p class="cover-desc">' + desc + '</p>' +
          locksCover +
          companiesCover +
        '</div>' +
        '<div class="cover-right">' + rightPanel + '</div>' +
      '</div>' +

      // 正文双列
      '<div class="body-two-col">' +
        '<div class="body-col-left">' + (leftCol || '&nbsp;') + '</div>' +
        '<div class="body-col-right">' + (rightCol || '&nbsp;') + '</div>' +
      '</div>' +
      '<div style="height:40px"></div>';
  },

  _findId: function(name) {
    var map = {
      '绿的谐波':'lvde_xiebo','拓普集团':'tuopu','伟创电气':'weichuang',
      '中研股份':'zhongyan','宁波华翔':'ningbo_huaxiang','安培龙':'anpeilong',
      '福莱新材':'fulei','三花智控':'sanhua','银轮股份':'yinlun',
      '科达利':'kedali','北特科技':'beite','五洲新春':'wuzhou_xinchun',
      '双环传动':'shuanghuan','恒立液压':'hengli','豪能股份':'haoneng',
      '雷赛智能':'leisai','步科股份':'buke','汇川技术':'huichuan_jishu',
      '鸣志电器':'mingzhi_dianqi','昊志机电':'haozhi_jidian',
      '柯力传感':'keli_chuangan','汉威科技':'hanwei_keji',
      '凌云光':'lingyunguang','奥迪威':'aodiwei','东华测试':'donghua_ceshi',
      '沃特股份':'wote_gufen','新瀚新材':'xinhan_xincai',
      '宇树科技':'yushu','智元机器人':'zhiyuan','优必选':'youbixuan',
      '思进智能':'sijin','华辰装备':'huachen','大洋生物':'dayang',
      '兆威机电':'zhaowei','斯菱智驱':'siling'
    };
    for (var key in map) {
      if (name.indexOf(key) >= 0) return map[key];
    }
    return '';
  }
};
