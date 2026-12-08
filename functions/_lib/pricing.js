// создаётся командой node tools/prices.mjs из office/pricing-core.js — не править руками
/* GeoTrip — формула цены. Один и тот же код считает цены на сайте (через /api/prices) и в админке office/prices.html.
   Себестоимость лежит в content/costs.json (в лари, на всю группу, по статьям: [отели, транспорт, команда, прочее]).
   Для туров «Классик» себестоимость считается заново от вводных цен (топливо, машины, гид, суточные, отели по регионам, билеты) —
   по той же модели Finansi; вводные по умолчанию — costs.inputs, админка может их поменять (settings.inputs).
   Цена за 1 человека, $ = себестоимость на человека × (1 + поправка статьи) ÷ курс × (1 + наценка) [+ НДС сверху, если выбрано]. */
var GTPricing = (function () {
  var DEFAULTS = {
    rate: 2.5,            // курс: сколько лари за 1 $ (берём ниже рыночного — запас)
    vat: "in",            // НДС 18% с наценки: "in" — внутри цены, "top" — добавить к цене, "none" — не считать
    groupN: 8,            // на сколько гостей считается цена группового тура
    adj: { hotel: 0, transport: 0, team: 0, other: 0 },  // поправки к себестоимости, %
    markup: { all: 50, legend: 30 },  // наценка, %: all — для всех туров; можно для тура отдельно (slug: %)
    sgl: 50               // наценка на доплату за одноместный номер, %
  };
  var B = ["hotel", "transport", "team", "other"];
  var NUM = { fuel: [1, 15], spr: [0, 3000], vito: [0, 3000], guide: [0, 2000], guide11: [0, 2000], pd: [0, 1000], jeep: [0, 300] };
  /* вводные цены: значения по умолчанию из costs.json + то, что поменяли в админке */
  function inputsOf(costs, s) {
    var d = costs.inputs || {}, u = (s && s.inputs) || {}, o = JSON.parse(JSON.stringify(d));
    Object.keys(NUM).forEach(function (k) { var v = +u[k]; if (u[k] !== undefined && u[k] !== null && u[k] !== "" && isFinite(v)) o[k] = Math.min(NUM[k][1], Math.max(NUM[k][0], v)); });
    if (u.hotels) Object.keys(o.hotels || {}).forEach(function (r) { var a = u.hotels[r]; if (!a) return;
      [0, 1, 2].forEach(function (i) { var v = a[i]; if (v === null) { if (i === 2) o.hotels[r][i] = null; } else if (v !== undefined && v !== "" && isFinite(+v)) o.hotels[r][i] = Math.min(5000, Math.max(0, +v)); }); });
    if (u.tickets) Object.keys(o.tickets || {}).forEach(function (t) { var v = +u.tickets[t]; if (u.tickets[t] !== undefined && u.tickets[t] !== "" && isFinite(v)) o.tickets[t] = Math.min(5000, Math.max(0, v)); });
    return o;
  }
  /* себестоимость тура «Классик» на всю группу, ₾: [отели, транспорт, команда, прочее] */
  function modelRow(slug, m, I, st, N) {
    var h = m.nights.reduce(function (s, r) { var v = I.hotels[r]; return s + (v[st - 3] != null ? v[st - 3] : v[1]); }, 0);
    var hotel = (Math.floor(N / 2) + 0.85 * (N % 2)) * h;
    var fuel = m.km / 100 * 15 * I.fuel, useS = m.sprAlways || N > 6;
    var veh = useS ? m.spr * I.spr : (m.vitoNever ? 0 : m.vito * I.vito);
    var cnt = N <= 6 ? 1 : N <= 12 ? 2 : 3;
    var tr = m.jeep * cnt * I.jeep / 100 + m.tr * (m.trN4 ? N / 4 : 1);
    var team = m.pd * I.pd + m.gFix + m.gDays * (N <= 10 ? m.gLo * I.guide / 125 : m.gHi * I.guide11 / 150);
    var other = ((I.tickets[slug] || 0) + m.otherPP) * N + m.meds;
    return [hotel, fuel + veh + tr, team, other];
  }
  function avgRoom(costs, I, st) { var R = costs.xday_regions || Object.keys(I.hotels), s = 0;
    R.forEach(function (r) { var v = I.hotels[r]; s += v[st - 3] != null ? v[st - 3] : v[1]; }); return s / R.length; }
  function settings(s) {
    s = s || {};
    var o = JSON.parse(JSON.stringify(DEFAULTS));
    ["rate", "vat", "groupN", "sgl"].forEach(function (k) { if (s[k] !== undefined && s[k] !== null) o[k] = s[k]; });
    if (s.adj) B.forEach(function (k) { if (typeof s.adj[k] === "number") o.adj[k] = s.adj[k]; });
    if (s.markup) for (var k in s.markup) if (typeof s.markup[k] === "number") o.markup[k] = s.markup[k];
    if (s.inputs && typeof s.inputs === "object") o.inputs = JSON.parse(JSON.stringify(s.inputs));
    o.rate = Math.min(5, Math.max(1, +o.rate || 2.5));
    o.groupN = Math.min(16, Math.max(2, Math.round(o.groupN)));
    return o;
  }
  function markupOf(S, costs, slug) {
    if (typeof S.markup[slug] === "number") return S.markup[slug];
    return typeof S.markup.all === "number" ? S.markup.all : 50;
  }
  /* разбор одной цены: всё в $ на 1 человека */
  function quote(costs, S, slug, st, N) {
    var t = costs.tours[slug]; if (!t || !t.cost[st]) return null;
    N = Math.min(16, Math.max(1, N));
    var row = t.model ? modelRow(slug, t.model, S._I || inputsOf(costs, S), +st, N) : t.cost[st][N - 1], parts = {}, cost = 0;
    B.forEach(function (k, i) { var v = row[i] * (1 + S.adj[k] / 100) / N / S.rate; parts[k] = v; cost += v; });
    var m = markupOf(S, costs, slug), margin = cost * m / 100, vat = 0, price = cost + margin;
    if (S.vat === "top") { vat = margin * 0.18; price += vat; }
    else if (S.vat === "in") vat = margin * 18 / 118;
    var rounded = Math.round(price / 10) * 10;
    return { price: rounded, cost: cost, parts: parts, markup: m, margin: rounded - cost - (S.vat === "top" ? vat : 0), vat: vat,
      profit: rounded - cost - vat };
  }
  /* все цены для сайта */
  function table(costs, s) {
    var S = settings(s); S._I = inputsOf(costs, S);
    var out = { rate: S.rate, groupN: S.groupN, group: {}, "private": {}, single: {}, xday: {} };
    Object.keys(costs.tours).forEach(function (slug) {
      var t = costs.tours[slug]; out["private"][slug] = {};
      Object.keys(t.cost).forEach(function (st) {
        var row = {};
        for (var N = 1; N <= 16; N++) row[N] = quote(costs, S, slug, st, N).price;
        out["private"][slug][st] = row;
        if (t.kind === "classic") { (out.group[slug] = out.group[slug] || {})[st] = quote(costs, S, slug, st, S.groupN).price; }
      });
    });
    var X = costs.extras, I = S._I, k = 1 + S.sgl / 100;
    [3, 4, 5].forEach(function (st) {
      var room = avgRoom(costs, I, st);
      out.single[st] = Math.round(0.35 * room * (1 + S.adj.hotel / 100) / S.rate * k);
      var trD = I.vito + 200 / 100 * 15 * I.fuel, teamD = I.guide + 2 * I.pd;
      var pp = (trD * (1 + S.adj.transport / 100) + teamD * (1 + S.adj.team / 100)) / 2 + X.xday.other_pp * (1 + S.adj.other / 100) + room * (1 + S.adj.hotel / 100) / 2;
      out.xday[st] = Math.round(pp / S.rate * (1 + (S.markup.all || 50) / 100) / 5) * 5;
    });
    delete S._I;
    return out;
  }
  return { DEFAULTS: DEFAULTS, settings: settings, quote: quote, table: table, markupOf: markupOf, inputsOf: inputsOf };
})();
export default GTPricing;
