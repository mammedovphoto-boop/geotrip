// Пересчёт цен по умолчанию после правки content/costs.json или office/pricing-core.js:
//   node tools/prices.mjs
// Пишет: content/prices.json (цены, которые сайт показывает без админки),
//        functions/_lib/costs.js и functions/_lib/pricing.js (для /api/prices на Cloudflare).
import fs from "fs"; import vm from "vm";
const core = fs.readFileSync("office/pricing-core.js", "utf8");
const ctx = {}; vm.runInNewContext(core + ";this.GTPricing=GTPricing", ctx);
const costs = JSON.parse(fs.readFileSync("content/costs.json", "utf8"));
fs.writeFileSync("content/prices.json", JSON.stringify(ctx.GTPricing.table(costs, {})));
fs.writeFileSync("functions/_lib/costs.js", "// создаётся командой node tools/prices.mjs из content/costs.json — не править руками\nexport default " + JSON.stringify(costs) + ";\n");
fs.writeFileSync("functions/_lib/pricing.js", "// создаётся командой node tools/prices.mjs из office/pricing-core.js — не править руками\n" + core.replace(/if \(typeof window[^\n]*\n/, "") + "export default GTPricing;\n");
console.log("ok", Object.keys(costs.tours).length, "туров");
