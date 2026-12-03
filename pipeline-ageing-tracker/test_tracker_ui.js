#!/usr/bin/env node
const assert = require("assert");
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const root = __dirname;
const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
const scriptMatch = html.match(/<script>\s*([\s\S]*?)\s*<\/script>/);
if (!scriptMatch) throw new Error("Could not extract tracker script");
const script = scriptMatch[1];
const data = JSON.parse(fs.readFileSync(path.join(root, "tracker-data.json"), "utf8"));
const defaultDate = "2027-03-18";

class Element {
  constructor(id) {
    this.id = id;
    this.innerHTML = "";
    this.textContent = "";
    this.value = "";
    this.className = "";
    this.listeners = {};
    this.children = [];
  }
  addEventListener(type, handler) {
    this.listeners[type] = handler;
  }
  appendChild(child) {
    this.children.push(child);
  }
}

class Option {
  constructor() {
    this.value = "";
    this.textContent = "";
  }
}

const elements = {};
const document = {
  getElementById(id) {
    if (!elements[id]) elements[id] = new Element(id);
    return elements[id];
  },
  createElement() {
    return new Option();
  },
};

const context = vm.createContext({
  document,
  fetch: async () => ({ json: async () => data }),
  console,
});

function escapeRegExp(value) {
  return String(value).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function decode(value) {
  return String(value)
    .replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

function plain(value) {
  return decode(String(value).replace(/<[^>]*>/g, " ")).replace(/\s+/g, " ").trim();
}

function kpi(label) {
  const pattern = new RegExp(
    `<div class="kpi-label">${escapeRegExp(label)}</div><div class="kpi-value">([^<]*)</div><div class="kpi-note">([^<]*)</div>`
  );
  const match = elements.kpis.innerHTML.match(pattern);
  return match ? { value: decode(match[1]), note: decode(match[2]) } : null;
}

function stage(label) {
  const pattern = new RegExp(
    `<tr><td>${escapeRegExp(label)}</td><td class="num">([^<]*)</td><td>([^<]*)</td></tr>`
  );
  const match = elements.stages.innerHTML.match(pattern);
  return match ? { value: decode(match[1]), note: decode(match[2]) } : null;
}

function parseNumber(value) {
  return Number(String(value).replace(/,/g, "").replace(/∞/g, "Infinity"));
}

function snapshot() {
  const ids = ["statusPill", "kpis", "stages", "trigger", "actions", "trend", "cohorts", "selectedDatePill"];
  return Object.fromEntries(ids.map((id) => [id, `${elements[id].innerHTML}|${elements[id].textContent}`]));
}

function setDate(value) {
  elements.dateSelect.value = value;
  elements.dateSelect.listeners.change();
}

function check(name, fn) {
  fn();
  console.log(`ok - ${name}`);
}

(async () => {
  new vm.Script(script, { filename: "tracker-inline.js" }).runInContext(context);
  await new Promise((resolve) => setImmediate(resolve));
  await new Promise((resolve) => setImmediate(resolve));

  check("date selector contains every model day and defaults to 18 March", () => {
    assert.strictEqual(elements.dateSelect.children.length, data.daily.length);
    assert.strictEqual(elements.dateSelect.value, defaultDate);
    assert.strictEqual(elements.selectedDatePill.textContent, defaultDate);
    assert.strictEqual(kpi("Open processing backlog").value, "5,708.4");
    assert.strictEqual(kpi("Open processing backlog").note, "Current queue at 2027-03-18");
    assert.strictEqual(stage("Cumulative e-cards issued (cumulative)").value, "17,664.0");
  });

  const baseline = snapshot();

  check("earlier date recalculates every date-dependent section", () => {
    setDate("2027-03-15");
    const earlier = snapshot();
    Object.keys(baseline).forEach((id) => {
      assert.notStrictEqual(earlier[id], baseline[id], `${id} did not update for an earlier date`);
    });
    assert.strictEqual(elements.selectedDatePill.textContent, "2027-03-15");
    assert.strictEqual(kpi("Open processing backlog").value, "0.0");
  });

  check("later date recalculates every date-dependent section", () => {
    const earlier = snapshot();
    setDate("2027-03-22");
    const later = snapshot();
    Object.keys(earlier).forEach((id) => {
      assert.notStrictEqual(later[id], earlier[id], `${id} did not update for a later date`);
    });
    assert.strictEqual(elements.selectedDatePill.textContent, "2027-03-22");
  });

  check("suggested review date restores the default dashboard", () => {
    elements.todayBtn.listeners.click();
    assert.strictEqual(elements.dateSelect.value, defaultDate);
    assert.deepStrictEqual(snapshot(), baseline);
  });

  check("invalid date falls back safely to the default dashboard", () => {
    setDate("2099-01-01");
    assert.strictEqual(elements.dateSelect.value, defaultDate);
    assert.strictEqual(elements.selectedDatePill.textContent, defaultDate);
    assert.deepStrictEqual(snapshot(), baseline);
  });

  check("Sunday shows zero capacity while keeping the selected date explicit", () => {
    setDate("2027-03-21");
    assert.strictEqual(kpi("Capacity today").value, "0");
    assert.strictEqual(kpi("Capacity today").note, "Sunday · zero capacity");
    assert.match(elements.statusPill.textContent, /2027-03-21/);
    assert.match(elements.statusPill.textContent, /SUNDAY/);
    assert.match(elements.trigger.innerHTML, /zero operational processing capacity/);
  });

  check("no operating days left produces an infinite required rate", () => {
    setDate("2027-03-27");
    assert.strictEqual(kpi("Required daily rate").value, "∞");
    assert.match(kpi("Required daily rate").note, /104\.8 processable \/ 0 operating days/);
    assert.match(elements.trigger.innerHTML, /gap <b>∞\/day<\/b>/);
  });

  check("daily e-card throughput is kept separate from the cumulative total", () => {
    setDate("2027-03-27");
    const daily = parseNumber(stage("E-cards issued today (daily throughput)").value);
    const cumulative = parseNumber(stage("Cumulative e-cards issued (cumulative)").value);
    const row = data.daily.find((item) => item.date === "2027-03-27");
    assert.ok(Math.abs(daily - row.ecards) < 0.05);
    assert.ok(Math.abs(cumulative - row.ecards_cumulative) < 0.05);
    assert.ok(cumulative > daily);
  });

  check("future cohorts do not show negative ageing", () => {
    setDate("2027-02-15");
    const cohortText = plain(elements.cohorts.innerHTML);
    assert.doesNotMatch(cohortText, /-\d+ days since arrival/);
    assert.match(cohortText, /Not yet arrived; due in \d+ days/);
  });

  check("capacity trigger excludes insurer and e-card queues", () => {
    setDate(defaultDate);
    assert.match(plain(elements.trigger.innerHTML), /Insurer and e-card queues are excluded from the processable capacity calculation/);
  });

  console.log("Ran 9 tracker UI tests OK");
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
