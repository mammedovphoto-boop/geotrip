// создаётся командой node tools/prices.mjs из office/pricing-core.js — не править руками
/* GeoTrip — формула цены. Один и тот же код считает цены на сайте (через /api/prices) и в админке office/prices.html.
   Себестоимость лежит в content/costs.json (в лари, на всю группу, по статьям: [отели, транспорт, команда, прочее]).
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
  function settings(s) {
    s = s || {};
    var o = JSON.parse(JSON.stringify(DEFAULTS));
    ["rate", "vat", "groupN", "sgl"].forEach(function (k) { if (s[k] !== undefined && s[k] !== null) o[k] = s[k]; });
    if (s.adj) B.forEach(function (k) { if (typeof s.adj[k] === "number") o.adj[k] = s.adj[k]; });
    if (s.markup) for (var k in s.markup) if (typeof s.markup[k] === "number") o.markup[k] = s.markup[k];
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
    var row = t.cost[st][Math.min(16, Math.max(1, N)) - 1], parts = {}, cost = 0;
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
    var S = settings(s), out = { rate: S.rate, groupN: S.groupN, group: {}, "private": {}, single: {}, xday: {} };
    Object.keys(costs.tours).forEach(function (slug) {
      var t = costs.tours[slug]; out["private"][slug] = {};
      Object.keys(t.cost).forEach(function (st) {
        var row = {};
        for (var N = 1; N <= 16; N++) row[N] = quote(costs, S, slug, st, N).price;
        out["private"][slug][st] = row;
        if (t.kind === "classic") { (out.group[slug] = out.group[slug] || {})[st] = quote(costs, S, slug, st, S.groupN).price; }
      });
    });
    var X = costs.extras, k = 1 + S.sgl / 100;
    [3, 4, 5].forEach(function (st) {
      out.single[st] = Math.round(X.single_night[st] * (1 + S.adj.hotel / 100) / S.rate * k);
      var pp = (X.xday.transport * (1 + S.adj.transport / 100) + X.xday.team * (1 + S.adj.team / 100)) / 2 + X.xday.other_pp * (1 + S.adj.other / 100) + X.xday.hotel_room[st] * (1 + S.adj.hotel / 100) / 2;
      out.xday[st] = Math.round(pp / S.rate * (1 + (S.markup.all || 50) / 100) / 5) * 5;
    });
    return out;
  }
  return { DEFAULTS: DEFAULTS, settings: settings, quote: quote, table: table, markupOf: markupOf };
})();
export default GTPricing;
