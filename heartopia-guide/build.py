#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Heartopia Guide — 页面生成器：统一深色卡片外壳 + 各页正文。
改内容只改这里，跑一遍就重生成全部 html。"""

NAV = [
    ("feed.html",     "▦", "Feed",        "feed"),
    ("index.html",    "⌂", "Overview",    "index"),
    ("codes.html",    "⌘", "Codes",       "codes"),
    ("guides.html",   "✎", "Guides",      "guides"),
    ("hobbies.html",  "❖", "Hobbies",     "hobbies"),
    ("tools.html",    "∑", "Calculators", "tools"),
]
TABS = [
    ("feed.html",    "All",       "feed"),
    ("codes.html",   "Codes",     "codes"),
    ("guides.html",  "Beginner",  "guides"),
    ("hobbies.html", "Hobbies",   "hobbies"),
    ("tools.html",   "Money",     "tools"),
]

def shell(page_key, title, desc, tabs_active, top_meta, body, scripts=""):
    nav = "\n".join(
        f'      <a class="{"on" if k==page_key else ""}" href="{href}"><span class="ico">{ico}</span> {label}</a>'
        for href, ico, label, k in NAV)
    tabs = "\n".join(
        f'      <a class="{"on" if k==tabs_active else ""}" href="{href}">{label}</a>'
        for href, label, k in TABS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://yunfanaishuo.github.io/yunfan-site/heartopia-guide/{page_key}.html">
<link rel="stylesheet" href="dark.css">
</head>
<body>
<div class="shell">
  <aside>
    <div class="brand"><span class="mark">H</span> Heartopia</div>
    <nav>
{nav}
      <a href="https://yunfanaishuo.github.io/"><span class="ico">↗</span> Author</a>
    </nav>
    <div class="aside-foot">
      <b>New here?</b>
      <span>Start with the beginner roadmap — it answers the level-5 hobby question in 7 minutes.</span>
      <a href="guides.html">Open guide</a>
    </div>
  </aside>
  <main>
    <div class="topbar">
      <div class="chips">{top_meta}</div>
    </div>
    <div class="tabs">
{tabs}
    </div>
    <div class="content">
{body}
      <footer class="site">
        <span>© 2026 Heartopia Guide · fan-made, not affiliated with the game</span>
        <a href="index.html">Overview</a>
        <a href="https://yunfanaishuo.github.io/">Author</a>
      </footer>
    </div>
  </main>
</div>
{scripts}
</body>
</html>
"""

# ---------------------------------------------------------------- overview
index_body = """
      <span class="eyebrow">Cozy life sim · fan guide</span>
      <h1>Heartopia, without the guesswork</h1>
      <p class="lead">Which hobby to pick at D.G. 5, what to grow first, how codes work, and how much gold an hour of fishing actually earns — collected from public guides and labelled with sources, so you can check anything here.</p>

      <div class="stats">
        <div class="stat"><b>7</b><span>hobbies documented</span></div>
        <div class="stat"><b>6</b><span>codes listed active</span></div>
        <div class="stat"><b>D.G. 1–16</b><span>milestone roadmap</span></div>
        <div class="stat"><b>2</b><span>working calculators</span></div>
      </div>

      <h2>Start here</h2>
      <p class="sub">Four pages cover the first week.</p>
      <div class="grid two">
        <a class="card link" href="codes.html"><h3>Redeem codes →</h3>
          <p>Current codes with expiry dates, how to redeem on mobile and PC, and the ones that no longer work.</p>
          <span class="go">Last checked 12 Dec 2026</span></a>
        <a class="card link" href="guides.html"><h3>Beginner guide →</h3>
          <p>First-day order of operations, the D.G. roadmap, and the mistake most new players make with hobby tickets.</p>
          <span class="go">7 min read</span></a>
        <a class="card link" href="hobbies.html"><h3>Hobby database →</h3>
          <p>All seven hobbies: unlock level, who teaches them, what they pay. Filter by "earns gold" or "late unlock".</p>
          <span class="go">Filterable table</span></a>
        <a class="card link" href="tools.html"><h3>Gold calculators →</h3>
          <p>What an hour of fishing or cooking is worth, and how many days until you can afford the next plot.</p>
          <span class="go">2 tools</span></a>
      </div>

      <h2>The one decision that matters early</h2>
      <p class="sub">You get a limited number of hobby tickets. Most guides agree on the order.</p>
      <div class="grid three">
        <div class="card"><h3>1 · Fishing</h3><p>Free from the tutorial at the Fishing Village. Your first income and your first cooking ingredient.</p></div>
        <div class="card"><h3>2 · Gardening</h3><p>Opens early and grows in real time — plant before you log off, harvest when you come back.</p></div>
        <div class="card"><h3>3 · Cooking</h3><p>Take it in the D.G. 5 slot. Cooked dishes sell for multiples of what the raw ingredients cost.</p></div>
      </div>
      <div class="note">Already spent your choice on Bug Catching or Birdwatching? Those are collection hobbies, not income. Fine later — they just don't pay for your first expansion.</div>

      <h2>What this site is</h2>
      <p>A fan project. Everything factual is sourced to a public guide and dated; prices and drop rates change with patches, so treat numbers as ranges, not promises. If a page is out of date, that is a bug — tell me and it gets fixed.</p>
"""

# ---------------------------------------------------------------- feed
feed_body = """
      <h2 style="margin-top:0">Everything on this site</h2>
      <p class="sub">Nine pages, sorted by what a new player needs first.</p>
      <div id="feed"></div>
      <div class="note">Every card opens a page with its sources named and a "last checked" date. Nothing here is copied from another guide without saying where it came from — and nothing is invented to fill space.</div>
"""
feed_js = """
<script>
  const CARDS = [
    {href:"codes.html", ic:"⌘", cat:"Codes", mins:"2 min", title:"Every active Heartopia code, with expiry dates", who:"Updated 12 Dec", meta:"Copy-paste redeem, mobile and PC steps"},
    {href:"guides.html", ic:"✎", cat:"Beginner", mins:"7 min", title:"Your first week: what to do in order, and what to skip", who:"Beginner roadmap", meta:"D.G. 1 → 16 milestones"},
    {href:"guides.html", ic:"❖", cat:"Choice", mins:"4 min", title:"The hobby you pick at D.G. 5 decides your income", who:"Hobby picks", meta:"Cooking vs Bug Catching vs Birdwatching"},
    {href:"tools.html", ic:"∑", cat:"Money", mins:"3 min", title:"Is an hour of fishing or cooking worth more?", who:"Calculator", meta:"Put in your real numbers"},
    {href:"tools.html", ic:"⌂", cat:"Plots", mins:"2 min", title:"How many days until your next home plot", who:"Calculator", meta:"Goal − gold ÷ hourly rate"},
    {href:"hobbies.html", ic:"❖", cat:"Database", mins:"5 min", title:"All 7 hobbies: unlock level, teacher, what it pays", who:"Filterable table", meta:"Starter / money / optional / late"},
    {href:"guides.html", ic:"⚡", cat:"Energy", mins:"3 min", title:"Energy is the real clock — cook, eat, gather, cook", who:"Mechanics", meta:"Why spread-thin players stall"},
    {href:"guides.html", ic:"⚠", cat:"Mistakes", mins:"4 min", title:"Four mistakes that cost a new player a week", who:"Beginner", meta:"Tickets, dailies, decorating early"},
    {href:"index.html", ic:"◎", cat:"Start", mins:"1 min", title:"What this site is, and how its data is sourced", who:"About", meta:"Fan-made, no affiliate links"}
  ];
  document.getElementById("feed").innerHTML = CARDS.map(c => `
    <a class="fcard" href="${c.href}">
      <div class="cover"><span class="ic">${c.ic}</span><div class="cat">${c.cat}</div><div class="dur">${c.mins}</div></div>
      <p class="t">${c.title}</p>
      <p class="m"><b>${c.who}</b> · ${c.meta}</p>
    </a>`).join("");
</script>
"""

# ---------------------------------------------------------------- codes
codes_body = """
      <span class="eyebrow">Last checked 12 Dec 2026</span>
      <h1>Heartopia codes</h1>
      <p class="lead">Codes come from the game's official channels and community lists. They expire fast and some are region-locked — if one fails, it is usually dead, not broken.</p>

      <h2>Active codes</h2>
      <p class="sub">Tap "copy", then redeem in game. The reward column is what the source list reports.</p>
      <table>
        <thead><tr><th style="width:190px">Code</th><th>Reward</th><th style="width:140px">Expires</th><th style="width:140px">Source</th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
      <div class="note warn">I have not redeemed every code on a fresh account — these are transcribed from public lists dated the same day. Expect a couple to be region-gated.</div>

      <h2>How to redeem</h2>
      <div class="grid two">
        <div class="card"><h3>On mobile</h3>
          <ol class="steps">
            <li>Open the game and tap your avatar in the top-left corner.</li>
            <li>Go to <b>Settings</b>, find the <b>Gift / Redeem</b> field.</li>
            <li>Paste the code, confirm, then check your in-game <b>Mailbox</b>.</li>
          </ol></div>
        <div class="card"><h3>On PC</h3>
          <ol class="steps">
            <li>Open the menu (Esc) → <b>Settings → Account</b>.</li>
            <li>Use the redeem field, paste the code, confirm.</li>
            <li>Rewards land in the Mailbox — some arrive after a short delay.</li>
          </ol></div>
      </div>

      <h2>Expired codes</h2>
      <p class="sub">Kept for reference. These no longer work.</p>
      <p id="expired" style="font-size:13.5px;color:var(--muted);line-height:2.2"></p>

      <h2>Why codes matter early</h2>
      <p>Moonlight Crystals and Wishing Stars gate cosmetics and event pulls. For a new account, a handful of codes is often worth more than an hour of fishing — claim them before you spend gold on anything.</p>
"""
codes_js = """
<script src="data.js"></script>
<script>
  document.getElementById("rows").innerHTML = CODES.map(c => `
    <tr>
      <td><code>${c.code}</code> <button class="copy" data-c="${c.code}">copy</button></td>
      <td>${c.reward}</td>
      <td>${c.expires}</td>
      <td>${c.src}</td>
    </tr>`).join("");
  document.getElementById("expired").innerHTML = EXPIRED.map(c => `<code>${c}</code>`).join(" ");
  document.addEventListener("click", e => {
    const b = e.target.closest(".copy"); if (!b) return;
    navigator.clipboard.writeText(b.dataset.c).then(() => {
      const t = b.textContent; b.textContent = "copied"; setTimeout(() => b.textContent = t, 1200);
    });
  });
</script>
"""

# ---------------------------------------------------------------- guides
guides_body = """
      <span class="eyebrow">Beginner guide</span>
      <h1>Your first week in Heartopia</h1>
      <p class="lead">Heartopia runs on one number — your <b>D.G. level</b> (Developer's Guild). Hobbies, home plots, blueprints and shop rotations all unlock through it. So the goal of week one is not a pretty house; it is D.G. levels.</p>

      <h2>Day one, in order</h2>
      <ol class="steps">
        <li><b>Finish the tutorial and join the D.G. Guild.</b> Starter tools and your first home plot come with it.</li>
        <li><b>Redeem every code on the <a class="inline" href="codes.html">codes page</a>.</b> Two minutes, highest value thing you do all day.</li>
        <li><b>Unlock Fishing</b> at the Fishing Village (Vanya). Catch a few, sell the duplicates — first gold.</li>
        <li><b>Plant something before you log off.</b> Crops grow in real time; a garden you walk away from is free income tomorrow.</li>
        <li><b>Do daily resident requests.</b> The steady D.G. drip — skipping them is the most common reason people stall at level 4.</li>
      </ol>

      <h2>The D.G. roadmap</h2>
      <p class="sub">Milestones as reported by public guides. Numbers shift between patches — treat this as the shape of the curve.</p>
      <table>
        <thead><tr><th style="width:90px">D.G.</th><th>What opens</th><th style="width:250px">Reported by</th></tr></thead>
        <tbody id="ms"></tbody>
      </table>
      <div class="note">Sources disagree on whether the hobby choice lands at D.G. 5 or 6, and whether Gardening is level 2 or 3. The order is consistent even when the numbers are not.</div>

      <h2>Which hobby to pick</h2>
      <p>Cooking. Nearly every guide says the same: it multiplies the value of what you already grow and catch, and cooked dishes sell for a multiple of their ingredients. Bug Catching and Birdwatching are collection hobbies — fun, but they don't pay for your first expansion.</p>
      <p><a class="inline" href="hobbies.html">See the full hobby database →</a></p>

      <h2>Gold: what actually pays</h2>
      <div class="grid three">
        <div class="card"><h3>Fishing</h3><p>Steady and always available. Rare catches are the spike; everything else is baseline.</p></div>
        <div class="card"><h3>Cooking</h3><p>Best return per minute once you have ingredients. The bottleneck is your garden, not your kitchen.</p></div>
        <div class="card"><h3>Events</h3><p>Highest payout per hour, but time-gated — you can't plan a week around them.</p></div>
      </div>

      <h2>Mistakes that cost a week</h2>
      <ol class="steps">
        <li><b>Spending hobby tickets on collection hobbies first.</b> You get few tickets; income hobbies pay them back.</li>
        <li><b>Ignoring daily requests.</b> No D.G. levels means no plots, no blueprints, no shop rotations.</li>
        <li><b>Decorating before expanding.</b> Furniture is cheap to re-buy; a plot you can't afford is a week of waiting.</li>
        <li><b>Hoarding ingredients.</b> Raw crops are worth a fraction of the dish. Cook, then sell.</li>
      </ol>

      <h2>Next</h2>
      <p>Work out whether an hour of fishing or cooking is worth more with the <a class="inline" href="tools.html">gold calculator</a>, then check the <a class="inline" href="hobbies.html">hobby table</a> for what unlocks next.</p>
"""
guides_js = """
<script src="data.js"></script>
<script>
  document.getElementById("ms").innerHTML = MILESTONES.map(m => `
    <tr><td><b>${m.dg}</b></td><td>${m.what}</td><td style="color:var(--muted);font-size:12.5px">${m.src}</td></tr>`).join("");
</script>
"""

# ---------------------------------------------------------------- hobbies
hobbies_body = """
      <span class="eyebrow">Hobby database</span>
      <h1>All 7 hobbies</h1>
      <p class="lead">Each hobby has its own level and its own value. Use the filters to answer the only question that matters early: <i>will this pay for my next plot?</i></p>

      <div class="toolbar">
        <input id="q" type="search" placeholder="Search a hobby, e.g. cooking, pet, fish">
        <select id="tag">
          <option value="">Any type</option>
          <option value="starter">Unlocked for everyone</option>
          <option value="money">Earns gold</option>
          <option value="optional">Collection / optional</option>
          <option value="late">Late unlock</option>
        </select>
      </div>
      <p id="count" style="font-size:12.5px;color:var(--muted);margin:0 0 10px"></p>
      <table>
        <thead><tr><th style="width:150px">Hobby</th><th>Unlocks at</th><th>What it pays</th><th style="width:230px">Worth knowing</th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
      <div class="note">Unlock levels come from several public guides that don't fully agree on the numbers; the ordering is stable. If a milestone feels off in your save, trust your game.</div>

      <h2>How hobbies level up</h2>
      <p>Each hobby has an independent level. Doing the activity gives experience for that hobby only, and higher hobby levels unlock better recipes, better rods and higher-value catches. That is why "a bit of everything" is the slowest strategy: your levels spread thin across seven tracks.</p>

      <h2>Energy is the real clock</h2>
      <p>Fishing, gathering and catching all drain energy, and cooked dishes restore it. The loop is: cook → eat → gather → cook. A player who ignores cooking ends up waiting to regenerate instead of playing.</p>
"""
hobbies_js = """
<script src="data.js"></script>
<script>
  const q = document.getElementById("q"), tag = document.getElementById("tag");
  const rows = document.getElementById("rows"), count = document.getElementById("count");
  const labels = {starter:"Unlocked for everyone", money:"Earns gold", optional:"Collection / optional", late:"Late unlock"};
  function render() {
    const term = q.value.trim().toLowerCase();
    const list = HOBBIES.filter(h => {
      if (tag.value && h.tag !== tag.value) return false;
      if (!term) return true;
      return (h.name + h.unlock + h.pays + h.who).toLowerCase().includes(term);
    });
    count.textContent = list.length + " of " + HOBBIES.length + " hobbies";
    rows.innerHTML = list.map(h => `
      <tr>
        <td><b>${h.icon} ${h.name}</b></td>
        <td>${h.unlock}${h.who !== "—" ? `<br><span style="color:var(--muted);font-size:12.5px">Taught by ${h.who}</span>` : ""}</td>
        <td>${h.pays}</td>
        <td><span class="chip ${h.tag === "money" ? "g" : h.tag === "optional" ? "p" : "t"}">${labels[h.tag]}</span><br><span style="color:var(--muted);font-size:13px">${h.note}</span></td>
      </tr>`).join("");
  }
  q.addEventListener("input", render); tag.addEventListener("change", render); render();
</script>
"""

# ---------------------------------------------------------------- tools
tools_body = """
      <span class="eyebrow">Calculators</span>
      <h1>What is an hour actually worth?</h1>
      <p class="lead">Nobody publishes reliable sell prices — they change with patches. So these calculators take <i>your</i> numbers and do the arithmetic. Put in what you actually get, and they tell you which loop to grind.</p>

      <h2>1 · Gold per hour</h2>
      <p class="sub">Run it once for fishing, once for cooking, compare the two results.</p>
      <div class="calc">
        <div><label>Actions per hour</label><input id="acts" type="number" value="40" min="1"></div>
        <div><label>Average gold per action</label><input id="per" type="number" value="80" min="0"></div>
        <div><label>Ingredient / bait cost per action</label><input id="cost" type="number" value="10" min="0"></div>
        <div><label>Hours you play per day</label><input id="hrs" type="number" value="2" min="0" step="0.5"></div>
      </div>
      <div class="result">Net per hour: <b id="r1">—</b> &nbsp;·&nbsp; Per day: <b id="r2" style="font-size:19px">—</b></div>

      <h2>2 · Days until your next plot</h2>
      <div class="calc">
        <div><label>Plot price (gold)</label><input id="goal" type="number" value="5000" min="0"></div>
        <div><label>Gold you have now</label><input id="have" type="number" value="800" min="0"></div>
        <div><label>Your net gold per hour</label><input id="rate" type="number" value="2800" min="0"></div>
        <div><label>Hours per day</label><input id="hpd" type="number" value="2" min="0" step="0.5"></div>
      </div>
      <div class="result">You need <b id="r3">—</b> hours &nbsp;·&nbsp; about <b id="r4" style="font-size:19px">—</b></div>

      <h2>3 · The comparison most guides skip</h2>
      <table>
        <thead><tr><th>Loop</th><th>Bottleneck</th><th>When it wins</th></tr></thead>
        <tbody>
          <tr><td><b>Fishing</b></td><td>Energy and rod level</td><td>Early game, before your garden produces reliably</td></tr>
          <tr><td><b>Cooking</b></td><td>Ingredients from gardening</td><td>Mid game, once you can queue crops overnight</td></tr>
          <tr><td><b>Events</b></td><td>Availability — time-gated</td><td>Whenever they are up; skip everything else</td></tr>
        </tbody>
      </table>
      <div class="note">These are arithmetic tools, not drop-rate tables. The numbers you type in come from your own inventory, which is the only source that cannot be wrong after a patch.</div>
"""
tools_js = """
<script>
  const $ = id => document.getElementById(id);
  const n = id => Math.max(0, Number($(id).value) || 0);
  const fmt = v => v.toLocaleString("en-US", {maximumFractionDigits: 0});
  function calcGold() {
    const acts = n("acts"), per = n("per"), cost = n("cost"), hrs = n("hrs");
    const net = acts * (per - cost);
    $("r1").textContent = fmt(net) + " G";
    $("r2").textContent = fmt(net * hrs) + " G";
  }
  function calcGoal() {
    const goal = n("goal"), have = n("have"), rate = n("rate"), hpd = n("hpd");
    const need = Math.max(0, goal - have);
    if (rate <= 0) { $("r3").textContent = "—"; $("r4").textContent = "—"; return; }
    const hours = need / rate;
    $("r3").textContent = fmt(hours);
    if (hpd <= 0) { $("r4").textContent = "set hours/day"; }
    else { const d = Math.ceil(hours / hpd); $("r4").textContent = d + (d === 1 ? " day" : " days"); }
  }
  ["acts","per","cost","hrs"].forEach(id => $(id).addEventListener("input", calcGold));
  ["goal","have","rate","hpd"].forEach(id => $(id).addEventListener("input", calcGoal));
  calcGold(); calcGoal();
</script>
"""

PAGES = [
    ("index.html", "index", "Heartopia Guide — Codes, Hobbies, Beginner Tips & Tools",
     "A compact Heartopia guide: active redeem codes, all 7 hobbies and when they unlock, a D.G. roadmap and a gold-per-hour calculator.",
     "index", "<b>7</b> hobbies · <b>6</b> codes · <b>D.G. 1–16</b> · checked <b>12 Dec 2026</b>", index_body, ""),
    ("feed.html", "feed", "Heartopia Feed — Guides, Tips & Tools",
     "Dark card feed of every Heartopia guide on this site: codes, hobby picks, gold math and beginner mistakes.",
     "feed", "Feed · <b>9</b> pages · updated <b>12 Dec 2026</b>", feed_body, feed_js),
    ("codes.html", "codes", "Heartopia Codes (December 2026) — Active Redeem Codes",
     "Heartopia redeem codes checked on 12 December 2026: what each gives, when it expires, and how to redeem on mobile and PC.",
     "codes", "<b>6</b> active · <b>12</b> expired · checked <b>12 Dec 2026</b>", codes_body, codes_js),
    ("guides.html", "guides", "Heartopia Beginner Guide — First Day, D.G. Levels & Hobby Picks",
     "A step-by-step Heartopia beginner guide: day one order, the D.G. 1–16 roadmap, which hobby to pick, and the gold mistakes to avoid.",
     "guides", "Beginner · <b>7 min</b> read · D.G. <b>1–16</b>", guides_body, guides_js),
    ("hobbies.html", "hobbies", "Heartopia Hobbies — All 7 Hobbies, Unlocks & What They Pay",
     "All seven Heartopia hobbies in one filterable table: when each unlocks, who teaches it, and whether it earns gold or is collection-only.",
     "hobbies", "<b>7</b> hobbies · filter by type", hobbies_body, hobbies_js),
    ("tools.html", "tools", "Heartopia Gold Calculator — Fishing vs Cooking Value",
     "Two working Heartopia calculators: gold per hour by activity, and how many days until you can afford your next home plot.",
     "tools", "<b>2</b> calculators · your numbers, our arithmetic", tools_body, tools_js),
]

for fname, key, title, desc, tabs, meta, body, js in PAGES:
    html = shell(key, title, desc, tabs, meta, body, js)
    open(fname, "w", encoding="utf-8").write(html)
    print("wrote", fname, len(html), "bytes")
