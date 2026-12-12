#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مولّد موقع «مستحقاتي» — الإصدار 2 (بناء كامل داخلي)
Mustahaqaty full-site generator. The domain mustahqaty.com was registered
2026-12-02, so building is unblocked; the real site still gets Hossam's
review pass before any public publishing (his standing instruction).

Pages: homepage (hero = EOS calculator), 5 calculator pages wired to the
tested engines in engine/, calculators index, guides index + 3 anchor
guides (verified content), salaries methodology page, updates log,
suggestions form, conformance page, about page.
Design: approved mock (mockup/homepage-v1.html) — SRMG-style header +
language toggle, deep-green hero, floating calc card, trust strip.
Type: Almarai (headings + body) — adopted by Hossam 2026-12-02 for smoothness.
Palette: deep green #0B6B3A, navy #0F2B46, gold #D9A62E, warm bg #FAF7F0.
"""
import os, html, json, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n as _i18n
from guides_batch1 import GUIDES_BATCH1
from guides_remaining import GUIDES_REMAINING

ALL_NEW_GUIDES = GUIDES_BATCH1 + GUIDES_REMAINING

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public")
ENG = os.path.join(HERE, "engine")

SITE = {
    "name": "مستحقاتي",
    "domain": "mustahqaty.com",
    "headline": "احسب مستحقاتك في السعودية",
    "descriptor": "المرجع السعودي لحساب مستحقات العمل والرواتب",
    "independence": "موقع مستقل لا يتبع أي جهة حكومية، والأرقام الملزمة هي الصادرة من الجهات الرسمية.",
    "last_statutory_review": "ديسمبر 2026",
}

LOGO_SVG = """<svg class="brandmark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0B6B3A"/><path d="M17 33.5l9.5 9.5L47 21" fill="none" stroke="#fff" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M17 51h30" stroke="#D9A62E" stroke-width="4" stroke-linecap="round"/></svg>"""

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0B6B3A"/><path d="M17 33.5l9.5 9.5L47 21" fill="none" stroke="#fff" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M17 51h30" stroke="#D9A62E" stroke-width="4" stroke-linecap="round"/></svg>"""

CSS = """
:root{--green:#0B6B3A;--green-dark:#084D2A;--navy:#0F2B46;--gold:#D9A62E;--bg:#FAF7F0;--ink:#1c2733}
*{box-sizing:border-box}
body{margin:0;font-family:'Almarai',Tahoma,sans-serif;background:var(--bg);color:var(--ink);line-height:1.9}
h1,h2,h3,.brand{font-family:'Almarai',sans-serif}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid #e7e2d6;z-index:10;box-shadow:0 10px 26px rgba(8,40,22,.07)}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.hrow{display:flex;align-items:center;gap:22px;padding:18px 0 16px;flex-wrap:wrap}
.brand{font-weight:900;font-size:26px;color:var(--green-dark);text-decoration:none}
nav a{color:var(--navy);text-decoration:none;margin-inline-start:16px;font-weight:700;font-size:17px}
.lang{border:1px solid #e3ddcc;color:var(--green-dark);background:#f7f3e8;border-radius:16px;padding:0 18px;height:44px;font-weight:700;cursor:pointer;box-shadow:0 2px 6px rgba(8,40,22,.05)}
.langwrap{position:relative;display:inline-flex}
.langmenu{position:absolute;top:calc(100% + 6px);inset-inline-start:0;min-width:150px;background:#fff;border:1px solid #e3ddcc;border-radius:14px;box-shadow:0 10px 30px rgba(8,40,22,.16);display:none;z-index:70;overflow:hidden;padding:4px}
.langmenu a{display:block;padding:10px 14px;color:var(--navy);text-decoration:none;font-weight:700;border-radius:9px}
.langmenu a:hover{background:#f7f3e8}
.langmenu a[aria-current="true"]{color:var(--green-dark);background:#eef5ee}
.langwrap.open .langmenu{display:block}
html[data-theme="dark"] .langmenu{background:#1a241c;border-color:#263129}
html[data-theme="dark"] .langmenu a{color:#e6ede7}
html[data-theme="dark"] .langmenu a:hover{background:#263129}
html[data-theme="dark"] .langmenu a[aria-current="true"]{color:#8fd79f;background:#223026}
.contact-ico{margin-inline-start:auto;display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border:1px solid #e3ddcc;border-radius:16px;color:var(--green-dark);text-decoration:none;flex:none;background:#f7f3e8;box-shadow:0 2px 6px rgba(8,40,22,.05)}
.contact-ico svg{width:21px;height:21px}
.cta{background:var(--green);color:#fff;border:none;border-radius:999px;padding:0 22px;height:44px;font-weight:800;cursor:pointer;box-shadow:0 2px 6px rgba(8,40,22,.08)}
.hero{background:linear-gradient(160deg,var(--green) 0%,var(--green-dark) 100%);color:#fff;padding:72px 0;text-align:center}
.hero h1{font-size:54px;font-weight:900;margin:0 0 12px;line-height:1.3}
.hero h1 .gold{color:var(--gold)}
.hero p{max-width:680px;font-size:19px;opacity:.88;margin-inline:auto}
.trust{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px;justify-content:center}
.trust span{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:4px 14px;font-size:14px}
.calc-card{background:#fff;border-radius:18px;box-shadow:0 24px 60px rgba(8,40,22,.28);padding:32px;margin-top:24px;color:var(--ink)}
.calc-card h2{margin-top:0;color:var(--green-dark)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px}
label{font-weight:600;font-size:14px;display:block}
input,select,textarea{width:100%;padding:9px 12px;border:1.5px solid #d8d2c2;border-radius:12px;font:inherit;margin-top:4px;background:#fff}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--green);box-shadow:0 0 0 3px rgba(11,107,58,.15)}
button.calc{background:var(--green);color:#fff;border:none;border-radius:12px;padding:12px 26px;font-size:17px;font-weight:800;cursor:pointer;margin-top:16px}
.result{margin-top:18px;border-top:2px dashed #e3ddcc;padding-top:14px;display:none}
.result table{width:100%;border-collapse:collapse}
.result td,.result th{padding:6px 4px;border-bottom:1px solid #eee7d3;text-align:start}
.result .total{font-size:20px;font-weight:900;color:var(--green-dark)}
section.block{padding:76px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.card{background:#fff;border:1px solid #e7e2d6;border-radius:16px;padding:28px;box-shadow:0 6px 18px rgba(8,40,22,.05)}
.card h3{margin:0 0 6px;color:var(--navy)}
.card a{color:var(--green-dark);font-weight:700}
a.card{display:block;text-decoration:none;color:inherit}
section.block a.card{color:inherit;font-weight:inherit}
a.card:focus-visible{outline:2px solid var(--green);outline-offset:2px}
section.block a{color:var(--green-dark);font-weight:600}
footer{background:var(--navy);color:#dfe7ee;padding:44px 0 0;margin-top:30px;position:relative;overflow:hidden}
footer a{color:#fff}
.small{font-size:13px;opacity:.85}
.flag{background:#fdf3d7;border:1px solid #e5cf8a;border-radius:8px;padding:2px 8px;font-size:12.5px}
table.conf{width:100%;border-collapse:collapse;background:#fff}
table.conf td,table.conf th{border:1px solid #e7e2d6;padding:8px 10px;text-align:start}
.diag{background:#fdf3d7;border:1px solid #e5cf8a;border-radius:10px;padding:10px 14px;margin-top:8px}
.ok{color:var(--green-dark);font-weight:800}
.bad{color:#a33;font-weight:800}
html,body{overflow-x:hidden}
img,table{max-width:100%}
/* --- Mobile side menu (hamburger) --- */
.burger{display:none;background:#f7f3e8;border:1px solid #e3ddcc;border-radius:16px;width:44px;height:44px;cursor:pointer;padding:11px 11px;flex:none;box-shadow:0 2px 6px rgba(8,40,22,.05)}
.burger span{display:block;height:2.5px;background:var(--green-dark);border-radius:3px;margin:4.5px 0}
.backdrop{position:fixed;inset:0;background:rgba(10,25,18,.45);opacity:0;pointer-events:none;transition:opacity .25s;z-index:40}
.drawer{position:fixed;top:0;inset-inline-start:0;width:290px;max-width:84vw;height:100dvh;background:#fff;z-index:50;transform:translateX(-105%);transition:transform .28s ease;overflow-y:auto;padding:18px 20px 30px;box-shadow:0 0 40px rgba(0,0,0,.25)}
html[dir="rtl"] .drawer{transform:translateX(105%)}
body.menu-open .drawer{transform:translateX(0)!important}
body.menu-open .backdrop{opacity:1;pointer-events:auto}
.drawer .dhead{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}
.drawer .dbrand{font-weight:900;font-size:24px;color:var(--green-dark);text-decoration:none}
.drawer .close{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;flex:none;background:#f7f3e8;border:1.5px solid #e3ddcc;border-radius:50%;font-size:22px;line-height:1;cursor:pointer;color:var(--green-dark);box-shadow:0 2px 6px rgba(8,40,22,.06)}
.drawer a{display:block;color:var(--navy);text-decoration:none;font-weight:700;padding:9px 2px;border-bottom:1px solid #f0ebdb}
.drawer a.sub{font-weight:600;padding-inline-start:16px;font-size:15px}
.drawer .dsec{margin:14px 0 2px;font-size:13px;font-weight:800;color:var(--green-dark)}
.toast{position:fixed;bottom:22px;inset-inline:0;margin:0 auto;width:fit-content;max-width:88vw;background:var(--navy);color:#fff;border-radius:999px;padding:10px 20px;font-size:14.5px;font-weight:700;opacity:0;pointer-events:none;transition:opacity .25s;z-index:60;text-align:center}
.toast.show{opacity:1}
/* --- Brand mark, icons and result buttons --- */
.brand{display:inline-flex;align-items:center;gap:9px}
.brandmark{width:36px;height:36px;flex:none}
.dbrand{display:inline-flex;align-items:center;gap:8px}
.card .ico{width:50px;height:50px;color:var(--green);margin-bottom:10px;background:#eef5ee;border-radius:16px;display:flex;align-items:center;justify-content:center}
.card .ico svg{width:26px;height:26px}
.brandmark{filter:drop-shadow(0 3px 5px rgba(8,40,22,.18))}
.theme-btn{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border:1px solid #e3ddcc;border-radius:16px;color:var(--green-dark);background:#f7f3e8;cursor:pointer;flex:none;box-shadow:0 2px 6px rgba(8,40,22,.05)}
.theme-btn svg{width:20px;height:20px}
.racts{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.racts button{background:#fff;border:1.5px solid var(--green);color:var(--green-dark);border-radius:999px;padding:7px 18px;font-weight:800;cursor:pointer;font:inherit;font-size:14.5px}
.stackbar{display:flex;height:18px;border-radius:999px;overflow:hidden;margin:12px 0 4px;background:#eee7d3}
.stackbar div{height:100%}
.stackleg{font-size:13px;margin:2px 0 8px}
/* --- Comparison tools and retirement countdown --- */
.duo{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.duo .subcard{background:#fff;border:1px solid #e7e2d6;border-radius:16px;padding:22px;box-shadow:0 6px 18px rgba(8,40,22,.05)}
html[data-theme="dark"] .duo .subcard{background:#16211a;border-color:#263129}
.progress{height:20px;border-radius:999px;background:#eee7d3;overflow:hidden;margin:10px 0 6px}
.progress div{height:100%;background:linear-gradient(90deg,var(--green),var(--gold));transition:width .4s ease}
html[data-theme="dark"] .progress{background:#263129}
.verdict{font-size:19px;font-weight:900;color:var(--green-dark)}
html[data-theme="dark"] .verdict{color:#8fd79f}
/* --- Trust stats strip --- */
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.stat{background:#fff;border:1px solid #e7e2d6;border-radius:14px;padding:20px 16px;text-align:center}
.stat-n{display:block;font-size:24px;font-weight:900;color:var(--green-dark);line-height:1.5}
.stat-l{display:block;font-size:14px;margin-top:4px}
html[data-theme="dark"] .stat{background:#16211a;border-color:#263129}
html[data-theme="dark"] .stat-n{color:#8fd79f}
/* --- Green result band and two-column calculator layout --- */
.rband{background:linear-gradient(135deg,var(--green) 0%,var(--green-dark) 100%);color:#fff;font-weight:900;font-size:19px;padding:16px 20px;border-radius:14px;margin-bottom:14px;position:relative;overflow:hidden}
.rband::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.055) 0 10px,transparent 10px 22px);pointer-events:none}
.rband .ramt{display:block;font-size:31px;margin-top:2px}
.rplaceholder{opacity:.75}
@media (min-width:900px){
  .calc-card.split{display:grid;grid-template-columns:1.05fr .95fr;gap:28px;align-items:start}
  .calc-card.split h2{grid-column:1/-1}
  .calc-card.split .result{display:block;grid-column:2;margin-top:0;border-top:none;background:#fff;border:1px solid #e7e2d6;border-radius:16px;padding:20px;box-shadow:0 10px 26px rgba(8,40,22,.07)}
  html[data-theme="dark"] .calc-card.split .result{background:#10160f;border-color:#263129}
  .calc-card.split-tall>p:first-child{grid-column:1/-1}
  .calc-card.split-tall .result{grid-row:2/span 2}
  .calc-card.split>p.small{grid-column:1/-1}
}
/* --- Footer source badges and watermark --- */
.srcbadges{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 6px}
.srcbadges span{border:1px solid rgba(255,255,255,.35);color:#eaf2ec;border-radius:999px;padding:4px 14px;font-size:13.5px;font-weight:700}
.watermark{font-size:clamp(84px,17vw,180px);font-weight:900;line-height:.95;text-align:center;color:rgba(255,255,255,.05);user-select:none;pointer-events:none;margin-top:4px}
/* --- Light animations --- */
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.calc-card{animation:rise .45s ease both}
.result.show{animation:rise .35s ease both}
.card{transition:transform .18s ease,box-shadow .18s ease}
.card:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(8,40,22,.10)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
/* --- Dark mode --- */
html[data-theme="dark"] body{background:#0d130f;color:#e6ede7}
html[data-theme="dark"] header{background:#131a15;border-color:#263129}
html[data-theme="dark"] nav a{color:#cfe0d2}
html[data-theme="dark"] .calc-card,html[data-theme="dark"] .card{background:#16211a;color:#e6ede7;border-color:#263129;box-shadow:0 24px 60px rgba(0,0,0,.5)}
html[data-theme="dark"] input,html[data-theme="dark"] select,html[data-theme="dark"] textarea{background:#0f1712;color:#e6ede7;border-color:#33453a}
html[data-theme="dark"] .drawer{background:#131a15}
html[data-theme="dark"] .drawer a{color:#e6ede7;border-color:#263129}
html[data-theme="dark"] .lang,html[data-theme="dark"] .contact-ico,html[data-theme="dark"] .burger,html[data-theme="dark"] .theme-btn,html[data-theme="dark"] .racts button{background:#1a241c;color:#8fd79f;border-color:#263129}
html[data-theme="dark"] .card .ico{background:#1b2a20}
html[data-theme="dark"] header{box-shadow:0 10px 26px rgba(0,0,0,.35)}
html[data-theme="dark"] .burger span{background:#8fd79f}
html[data-theme="dark"] .result{border-color:#33453a}
html[data-theme="dark"] .result td,html[data-theme="dark"] .result th,html[data-theme="dark"] table.conf td,html[data-theme="dark"] table.conf th{border-color:#263129}
html[data-theme="dark"] table.conf{background:#16211a}
html[data-theme="dark"] section.block a,html[data-theme="dark"] .card a{color:#8fd79f}
html[data-theme="dark"] section.block a.card{color:#e6ede7}
html[data-theme="dark"] .brand,html[data-theme="dark"] .calc-card h2,html[data-theme="dark"] .card h3,html[data-theme="dark"] .result .total,html[data-theme="dark"] .ok{color:#8fd79f}
html[data-theme="dark"] .drawer .dsec,html[data-theme="dark"] .drawer .dbrand{color:#8fd79f}
html[data-theme="dark"] .diag,html[data-theme="dark"] .flag{background:#2a2410;border-color:#6b5a1e;color:#f0d98c}
html[data-theme="dark"] .stackbar{background:#263129}
/* --- Site search --- */
.searchbar{background:#fff;border-bottom:1px solid transparent;padding:0;max-height:0;overflow:hidden;transition:max-height .35s ease,padding .35s ease}
body.search-open .searchbar{max-height:110px;padding:12px 0;border-bottom-color:#e7e2d6;overflow:visible}
.dctrl{display:flex;gap:8px;flex-wrap:wrap;padding:14px 0 2px;margin-top:10px;border-top:1px solid #f0ebdb}
.dctrl button,.dctrl a{flex:1 1 30%;text-align:center;background:#f7f3e8;border:1px solid #e3ddcc;border-radius:14px;padding:9px 4px;font:inherit;font-size:14.5px;font-weight:700;color:var(--green-dark);text-decoration:none;cursor:pointer;white-space:nowrap}
.drawer .dctrl a{border-bottom:1px solid #e3ddcc}
html[data-theme="dark"] .dctrl{border-top-color:#263129}
html[data-theme="dark"] .dctrl button,html[data-theme="dark"] .dctrl a{background:#1a241c;border-color:#263129;color:#8fd79f}
.sbox{position:relative;max-width:780px;margin:0 auto;display:flex;align-items:center;gap:10px}
.sclose{flex:none;width:44px;height:44px;border-radius:50%;border:1.5px solid #e3ddcc;background:#f7f3e8;color:var(--green-dark);font-size:20px;line-height:1;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(8,40,22,.05)}
html[data-theme="dark"] .sclose{background:#1a241c;border-color:#263129;color:#8fd79f}
html[data-theme="dark"] .drawer .close{background:#1a241c;border-color:#263129;color:#8fd79f}
.sbox input{flex:1;min-width:0;padding:13px 18px;padding-inline-start:48px;border:1.5px solid #b9d6c0;border-radius:999px;font-size:16.5px;background:#fff;margin-top:0;box-shadow:0 4px 14px rgba(8,40,22,.06)}
.sbox input:focus{outline:none;border-color:var(--gold);box-shadow:0 0 0 3px rgba(217,166,46,.25)}
.sico{position:absolute;inset-inline-start:17px;top:15px;width:21px;height:21px;color:var(--green-dark);pointer-events:none}
.sres{position:absolute;top:calc(100% + 6px);inset-inline:0;background:#fff;border:1px solid #e7e2d6;border-radius:14px;box-shadow:0 18px 40px rgba(8,40,22,.18);overflow:hidden;display:none;z-index:30;text-align:start}
.sres.show{display:block}
.sres a{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:11px 16px;text-decoration:none;color:var(--ink);border-bottom:1px solid #f0ebdb;font-weight:600}
.sres a:last-child{border-bottom:none}
.sres a:hover,.sres a.act{background:#f4f1e6}
.sres .tag{font-size:12px;color:var(--green-dark);font-weight:800;white-space:nowrap;background:#eef5ee;border-radius:999px;padding:2px 10px}
.sres .none{padding:12px 16px;color:#777}
html[data-theme="dark"] .searchbar{background:#131a15;border-color:#263129}
html[data-theme="dark"] .sres{background:#16211a;border-color:#263129}
html[data-theme="dark"] .sres a{color:#e6ede7;border-color:#263129}
html[data-theme="dark"] .sres a:hover,html[data-theme="dark"] .sres a.act{background:#1b2a20}
html[data-theme="dark"] .sres .tag{background:#1b2a20;color:#8fd79f}
html[data-theme="dark"] .sico{color:#8fd79f}
/* --- FAQ --- */
details.faq{background:#fff;border:1px solid #e7e2d6;border-radius:14px;padding:16px 20px;margin-bottom:12px;box-shadow:0 4px 14px rgba(8,40,22,.04)}
details.faq summary{font-weight:800;cursor:pointer;color:var(--navy);font-size:17px;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px}
details.faq summary::-webkit-details-marker{display:none}
details.faq summary::after{content:"+";font-size:26px;font-weight:900;color:var(--green);line-height:1;flex:none}
details.faq[open ] summary::after{content:"−"}
details.faq p{margin:8px 0 2px}
html[data-theme="dark"] details.faq{background:#16211a;border-color:#263129}
html[data-theme="dark"] details.faq summary{color:#cfe0d2}
/* --- Print --- */
.print-head{display:none}
@media print{
  header,footer,.drawer,.backdrop,.toast,.racts,.burger,button,.searchbar{display:none!important}
  body{background:#fff}
  .calc-card{box-shadow:none;margin:0;animation:none}
  input,select,textarea{border:none;padding:2px 0}
  label{margin-top:8px}
  .result{display:block!important}
  .print-head{display:block;font-weight:900;font-size:20px;color:var(--green-dark);margin-bottom:8px}
  section.block{padding:6px 0}
}
/* --- Mobile responsiveness --- */
@media (min-width:721px){.hrow{gap:12px}nav a{margin-inline-start:9px}}
@media (max-width:720px){
  .hrow{flex-wrap:nowrap;gap:8px;padding:14px 0 12px}
  .brand{font-size:19px;white-space:nowrap}
  .brandmark{width:30px;height:30px}
  .lang{height:40px;padding:0 12px;font-size:13px}
  .theme-btn,.contact-ico{width:40px;height:40px}
  .burger{width:40px;height:40px;padding:9px}
  header nav{display:none}
  header .hctl{display:none}
  header .cta{display:none}
  .burger{display:block}
  .lang{padding:3px 12px;font-size:14px}
  .hero{padding:40px 0 44px}
  .hero h1{font-size:32px;line-height:1.3}
  .hero p{font-size:16px}
  .trust span{font-size:12.5px;padding:3px 10px}
  .calc-card{padding:20px 16px;margin-top:20px}
  section.block{padding:48px 0}
  section.block h1{font-size:25px;line-height:1.6}
  .grid{grid-template-columns:1fr}
  .result table{display:block;overflow-x:auto}
  table.conf{display:block;overflow-x:auto}
  button.calc{width:100%}
  .wrap{padding:0 14px}
}
"""

# Pages with a full English + Urdu + Bengali version (Phase 2: the whole
# site in en/ur; Phase 3 adds bn). Any page NOT listed here is
# Arabic-only; links to it stay Arabic, and the language menu on it falls
# back to that language's homepage. When a new section is translated,
# add its paths here and its links, menu entries and hreflang follow
# automatically.
I18N_PATHS = {"", "calculators/", "guides/", "questions/", "privacy/",
              "about/", "conformance/", "salaries/", "suggest/", "updates/",
              "404.html"} | {f"calculators/{c}/" for c in (
    "end-of-service", "net-salary", "iqama", "retirement",
    "settlement-review", "overtime", "date-converter", "offer-compare",
    "family-plan", "wage-check", "final-settlement", "leave-balance",
    "notice-period", "daily-wage", "service-length")} | {
    f"guides/{g}/" for g in (
        "end-of-service-calculation", "iqama-fees", "gosi-two-systems",
        *(g["slug"] for g in ALL_NEW_GUIDES))}

# Unique meta descriptions for pages that have one; every other page
# keeps the site descriptor.  The Arabic description is an i18n fragment,
# so localized copies receive their translated description.
with open(os.path.join(HERE, "meta-descriptions-ar.json"), encoding="utf-8") as _f:
    PAGE_DESCRIPTIONS = json.load(_f)

def _lang_url(rel, lang):
    """URL of page rel in lang; falls back to that language's homepage
    when the page has no version in that language (Arabic-only pages)."""
    _p = _i18n.url_for(rel, "ar")
    if lang == "ar" or _p[1:] in I18N_PATHS:
        return _i18n.url_for(rel, lang)
    return "/" + lang + "/"

def _prefix_i18n_links(html, lang):
    """On a non-Arabic page, point every internal link to a translated
    page at that language's copy (/en/..., /ur/... or /bn/...). Links to
    Arabic-only pages (guides, salaries, ...) are left alone, as are
    assets, anchors and external URLs. Skipped segments — already
    per-language correct and must NOT be prefixed: the language menu
    (.langmenu, whose العربية link is the Arabic URL), the drawer
    controls (.dctrl, same language links), and hreflang <link> tags
    (whose ar/x-default alternates are Arabic URLs by design)."""
    def _rewrite(seg):
        def _rep(m):
            _path = m.group(2)
            _base = _path.split("#", 1)[0].split("?", 1)[0]
            if _base[1:] in I18N_PATHS:
                return m.group(1) + "/" + lang + _path + m.group(3)
            return m.group(0)
        seg = re.sub(r'((?:href|u)\s*[:=]\s*["\'])(/[^"\']*?)(["\'])', _rep, seg)
        seg = re.sub(r'(location\.href\s*=\s*["\'])(/[^"\']*?)(["\'])', _rep, seg)
        seg = re.sub(r'(https://mustahqaty\.com)(/[^"\']*?)(["\'])', _rep, seg)
        return seg
    _parts = re.split(
        r'(<div class="(?:langmenu|dctrl)"[^>]*>.*?</div>'
        r'|<link\b[^>]*\brel="alternate"[^>]*>)', html, flags=re.S)
    return "".join(_p if i % 2 else _rewrite(_p) for i, _p in enumerate(_parts))

def header(lang="ar", rel=""):
    _btn_label = {"ar": "اللغة", "en": "Language", "ur": "زبان", "bn": "ভাষা"}[lang]
    _links = "".join(
        f'<a href="{_lang_url(rel, l)}"{ " aria-current=\"true\"" if l == lang else ""}>{_i18n.LANGS[l]["label"]}</a>'
        for l in ("ar", "en", "ur", "bn"))
    _is_home = rel == "index.html"
    if _is_home:
        _globe = ('<svg viewBox="0 0 24 24" width="23" height="23" fill="none" '
                  'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
                  'stroke-linejoin="round" aria-hidden="true">'
                  '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/>'
                  '<path d="M12 3c2.5 2.6 3.8 5.7 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.7-3.8-9S9.5 5.6 12 3z"/></svg>')
        _menu_align = (' style="inset-inline-start:auto;inset-inline-end:0"'
                       if lang in ("en", "bn") else "")
        _menu = (f'<div class="langwrap"><button class="lang lang-globe" type="button" '
                 f'style="width:44px;height:44px;padding:0;display:inline-flex;align-items:center;justify-content:center;flex:none" '
                 f'aria-label="{_btn_label}" title="{_btn_label}" aria-haspopup="true" aria-expanded="false" '
                 f'onclick="toggleLang(event)">{_globe}</button>'
                 f'<div class="langmenu" role="menu"{_menu_align}>{_links}</div></div>')
    else:
        _menu = (f'<div class="langwrap hctl"><button class="lang" type="button" aria-haspopup="true" aria-expanded="false" '
                 f'onclick="toggleLang(event)">{_btn_label} <span aria-hidden="true">▾</span></button>'
                 f'<div class="langmenu" role="menu">{_links}</div></div>')
    _drawer_langs = "".join(
        f'<a href="{_lang_url(rel, l)}">{_i18n.LANGS[l]["label"]}</a>'
        for l in ("ar", "en", "ur", "bn"))
    _h = f"""<header><div class="wrap hrow">
<button class="burger" type="button" aria-label="القائمة" onclick="toggleMenu(true)"><span></span><span></span><span></span></button>
<a class="brand" href="{_lang_url("index.html", lang)}">{LOGO_SVG}{SITE['name']}</a>
<nav><a href="/calculators/">الحاسبات</a><a href="/guides/">شروحات الخدمات</a><a href="/salaries/">الرواتب</a><a href="/updates/">تحديثات النظام</a><a href="/about/">من نحن</a></nav>
<a class="contact-ico hctl" href="/suggest/" aria-label="تواصل معنا" title="تواصل معنا"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M3 7l9 6 9-6"/></svg></a>
<button class="theme-btn hctl" type="button" aria-label="الوضع الليلي" title="الوضع الليلي" onclick="toggleTheme()"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8z"/></svg></button>
{_menu}
<button class="cta" type="button" onclick="location.href='/calculators/end-of-service/'">احسب مكافأتك</button>
<button class="theme-btn search-btn" type="button" aria-label="بحث في خدمات الموقع" title="بحث في خدمات الموقع" onclick="toggleSearch()"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20.5 20.5L16.7 16.7"/></svg></button>
</div></header>
<div class="searchbar"><div class="wrap"><div class="sbox">
<svg class="sico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20.5 20.5L16.7 16.7"/></svg>
<input id="mq-search" type="search" placeholder="ابحث في خدمات الموقع…" autocomplete="off" aria-label="بحث في خدمات الموقع">
<button class="sclose" type="button" aria-label="إغلاق البحث" title="إغلاق البحث" onclick="closeSearch()">×</button>
<div class="sres" id="mq-sres"></div>
</div></div></div>
<div class="backdrop" onclick="toggleMenu(false)"></div>
<aside class="drawer" id="drawer" aria-label="قائمة الموقع">
<div class="dhead"><a class="dbrand" href="{_lang_url("index.html", lang)}">{LOGO_SVG}{SITE['name']}</a><button class="close" type="button" aria-label="إغلاق" onclick="toggleMenu(false)">×</button></div>
<a href="/">الرئيسية</a>
<p class="dsec">الحاسبات</p>
<a class="sub" href="/calculators/end-of-service/">حاسبة نهاية الخدمة</a>
<a class="sub" href="/calculators/net-salary/">حاسبة صافي الراتب</a>
<a class="sub" href="/calculators/iqama/">حاسبة رسوم الإقامة والمرافقين</a>
<a class="sub" href="/calculators/retirement/">حاسبة معاش التقاعد</a>
<a class="sub" href="/calculators/settlement-review/">راجع تسويتك</a>
<a class="sub" href="/calculators/overtime/">حاسبة أجر العمل الإضافي</a>
<a class="sub" href="/calculators/date-converter/">محول التاريخ الهجري والميلادي</a>
<a class="sub" href="/calculators/offer-compare/">مقارنة عرضَي عمل</a>
<a class="sub" href="/calculators/family-plan/">مخطط تكلفة الأسرة لسنوات</a>
<a class="sub" href="/calculators/wage-check/">فاحص الأجر المسجل في التأمينات</a>
<a class="sub" href="/calculators/final-settlement/">المخالصة النهائية الشاملة</a>
<a class="sub" href="/calculators/leave-balance/">حاسبة رصيد الإجازات</a>
<a class="sub" href="/calculators/notice-period/">حاسبة فترة الإشعار وآخر يوم عمل</a>
<a class="sub" href="/calculators/daily-wage/">حاسبة أجر اليوم وخصم الغياب</a>
<a class="sub" href="/calculators/service-length/">حاسبة مدة الخدمة</a>
<a class="sub" href="/calculators/">كل الحاسبات</a>
<p class="dsec">خدمات الموقع</p>
<a href="/guides/">شروحات الخدمات</a>
<a href="/salaries/">رواتب المهن</a>
<a href="/updates/">تحديثات النظام</a>
<a href="/questions/">أسئلة وأجوبة</a>
<a href="/suggest/">تواصل معنا</a>
<a href="/conformance/">اختبار المطابقة</a>
<a href="/about/">من نحن</a>
<div class="dctrl">
{_drawer_langs}
<button type="button" onclick="toggleTheme()">الوضع الليلي</button>
<a href="/suggest/">تواصل معنا</a>
</div>
</aside>
<script>
function toggleMenu(open){{document.body.classList.toggle('menu-open',open);}}
function toggleLang(e){{e.stopPropagation();var w=e.currentTarget.parentElement;var open=w.classList.toggle('open');e.currentTarget.setAttribute('aria-expanded',open?'true':'false');}}
document.addEventListener('click',function(){{var w=document.querySelector('.langwrap.open');if(w){{w.classList.remove('open');var b=w.querySelector('.lang');if(b)b.setAttribute('aria-expanded','false');}}}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'){{var w=document.querySelector('.langwrap.open');if(w){{w.classList.remove('open');var b=w.querySelector('.lang');if(b)b.setAttribute('aria-expanded','false');}}}}}});
function toggleTheme(){{var h=document.documentElement;var d=h.getAttribute('data-theme')==='dark';h.setAttribute('data-theme',d?'':'dark');try{{localStorage.setItem('mq-theme',d?'':'dark');}}catch(e){{}}}}
var MQ_INDEX=[
{{t:'حاسبة نهاية الخدمة',u:'/calculators/end-of-service/',tag:'حاسبة',k:'مكافأة نهاية الخدمة مستحقات ترك العمل استقالة فصل تعويض رصيد إجازات مهلة إشعار'}},
{{t:'حاسبة صافي الراتب',u:'/calculators/net-salary/',tag:'حاسبة',k:'راتب راتبي رواتب صافي إجمالي تأمينات خصم استقطاع أجر'}},
{{t:'حاسبة رسوم الإقامة والمرافقين',u:'/calculators/iqama/',tag:'حاسبة',k:'إقامة تجديد مرافقين تابعين مقابل مالي رسوم غرامة تأشيرة خروج وعودة منبه انتهاء صلاحية'}},
{{t:'حاسبة معاش التقاعد',u:'/calculators/retirement/',tag:'حاسبة',k:'تقاعد معاش تأمينات تقاعد مبكر شيخوخة'}},
{{t:'راجع تسويتك',u:'/calculators/settlement-review/',tag:'أداة',k:'تسوية تسويتي تسويه مراجعة فرق صاحب عمل حقوق مقارنة نهاية خدمة'}},
{{t:'حاسبة أجر العمل الإضافي',u:'/calculators/overtime/',tag:'حاسبة',k:'إضافي أوفرتايم ساعات زيادة أجر عمل'}},
{{t:'محول التاريخ الهجري والميلادي',u:'/calculators/date-converter/',tag:'أداة',k:'تاريخ هجري ميلادي تحويل أم القرى تقويم'}},
{{t:'مقارنة عرضَي عمل',u:'/calculators/offer-compare/',tag:'حاسبة',k:'مقارنة عرض عروض عمل وظيفة عرضين أفضل راتب انتقال قبول'}},
{{t:'مخطط تكلفة الأسرة لسنوات',u:'/calculators/family-plan/',tag:'حاسبة',k:'أسرة عائلة مرافقون تابعون تخطيط سنوات تكلفة إقامة مستقبل ميزانية'}},
{{t:'فاحص الأجر المسجل في التأمينات',u:'/calculators/wage-check/',tag:'أداة',k:'أجر مسجل تأمينات فحص فرق اشتراك معاش تسجيل أقل فعلي'}},
{{t:'المخالصة النهائية الشاملة',u:'/calculators/final-settlement/',tag:'حاسبة',k:'مخالصة نهائية شاملة تصفية مستحقات كاملة إجازات إشعار متأخرات رواتب'}},
{{t:'حاسبة رصيد الإجازات',u:'/calculators/leave-balance/',tag:'حاسبة',k:'إجازة إجازات رصيد سنوية مستحقة قيمة أيام أجرة'}},
{{t:'حاسبة فترة الإشعار وآخر يوم عمل',u:'/calculators/notice-period/',tag:'حاسبة',k:'إشعار مهلة آخر يوم عمل استقالة إنهاء تعويض إشعار'}},
{{t:'حاسبة أجر اليوم وخصم الغياب',u:'/calculators/daily-wage/',tag:'حاسبة',k:'أجر يوم ساعة غياب خصم تأخير يومية'}},
{{t:'حاسبة مدة الخدمة',u:'/calculators/service-length/',tag:'حاسبة',k:'مدة خدمة سنوات شهور هجري ميلادي فترة عمل'}},
{{t:'حاسبة معاش التقاعد — عدّاد الشهور المتبقية',u:'/calculators/retirement/',tag:'حاسبة',k:'متبقي شهور استحقاق عدّاد متى أتقاعد'}},
{{t:'أسئلة وأجوبة — اسأل مستحقاتي',u:'/questions/',tag:'صفحة',k:'أسئلة أجوبة اسأل سؤال شائعة استفسار'}},
{{t:'كل الحاسبات',u:'/calculators/',tag:'صفحة',k:'حاسبات أدوات خدمات'}},
{{t:'شروحات الخدمات',u:'/guides/',tag:'صفحة',k:'شرح كيف تحسب أدلة خدمات'}},
{{t:'شرح حساب مكافأة نهاية الخدمة',u:'/guides/end-of-service-calculation/',tag:'شرح',k:'شرح نهاية الخدمة مكافأة مواد نظام العمل'}},
{{t:'شرح رسوم الإقامة والمقابل المالي',u:'/guides/iqama-fees/',tag:'شرح',k:'شرح إقامة رسوم مقابل مالي مرافقين'}},
{{t:'شرح نظامي التأمينات القديم والجديد',u:'/guides/gosi-two-systems/',tag:'شرح',k:'تأمينات اجتماعية نظامين قديم جديد فئة انتقالية'}},
{{t:'رواتب المهن في السعودية',u:'/salaries/',tag:'صفحة',k:'رواتب راتب مهن وظائف متوسط أجور سوق عمل'}},
{{t:'تحديثات النظام وسجل التغييرات',u:'/updates/',tag:'صفحة',k:'تحديثات تغييرات نظام جديد'}},
{{t:'تواصل معنا واقترح تطويراً',u:'/suggest/',tag:'صفحة',k:'تواصل اقتراح ملاحظة بريد'}},
{{t:'اختبار المطابقة',u:'/conformance/',tag:'صفحة',k:'مطابقة اختبار تحقق حسابات'}},
{{t:'من نحن',u:'/about/',tag:'صفحة',k:'عن الموقع مستحقاتي'}},
{{t:'الصفحة الرئيسية',u:'/',tag:'صفحة',k:'رئيسية بداية'}}
];
function mqNorm(s){{return (s||'').replace(/[ً-ٰٟ]/g,'').replace(/[إأآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/\s+/g,' ').trim().toLowerCase();}}
function mqSearch(){{
  var inp=document.getElementById('mq-search'),box=document.getElementById('mq-sres');
  if(!inp||!box){{return;}}
  var q=mqNorm(inp.value);
  if(!q){{box.className='sres';box.innerHTML='';return;}}
  var words=q.split(' '),hits=[];
  for(var i=0;i<MQ_INDEX.length;i++){{var it=MQ_INDEX[i],hay=mqNorm(it.t+' '+it.k),ok=true;
    for(var w=0;w<words.length;w++){{if(hay.indexOf(words[w])===-1){{ok=false;break;}}}}
    if(ok){{hits.push(it);}}}}
  hits=hits.slice(0,8);
  if(!hits.length){{box.innerHTML='<div class="none">لا توجد خدمة مطابقة — جرّب كلمة أخرى مثل: إقامة، راتب، تقاعد</div>';box.className='sres show';return;}}
  var h='';
  for(var j=0;j<hits.length;j++){{h+='<a href="'+hits[j].u+'"'+(j===0?' class="act"':'')+'><span>'+hits[j].t+'</span><span class="tag">'+hits[j].tag+'</span></a>';}}
  box.innerHTML=h;box.className='sres show';
}}
document.addEventListener('DOMContentLoaded',function(){{
  var inp=document.getElementById('mq-search'),box=document.getElementById('mq-sres');
  if(!inp||!box){{return;}}
  inp.addEventListener('input',mqSearch);
  inp.addEventListener('keydown',function(e){{
    if(e.key==='Enter'){{var f=box.querySelector('a');if(f){{location.href=f.getAttribute('href');}}}}
    if(e.key==='Escape'){{box.className='sres';}}
  }});
  document.addEventListener('click',function(e){{if(!e.target.closest||!e.target.closest('.sbox')){{box.className='sres';}}}});
}});
function toggleSearch(){{var b=document.body;var open=b.classList.toggle('search-open');if(open){{setTimeout(function(){{var i=document.getElementById('mq-search');if(i){{i.focus();}}}} ,90);}}else{{var r=document.getElementById('mq-sres');if(r){{r.className='sres';}}}}}}
function closeSearch(){{document.body.classList.remove('search-open');var r=document.getElementById('mq-sres');if(r){{r.className='sres';}}}}
function printResult(){{window.print();}}
function shareWA(){{var t=window._shareText||('حسبت نتيجتي في موقع مستحقاتي: '+location.href);window.open('https://wa.me/?text='+encodeURIComponent(t),'_blank');}}
function resultActs(){{return '<div class="racts"><button type="button" onclick="printResult()">طباعة النتيجة أو حفظها</button><button type="button" onclick="shareWA()">مشاركة عبر واتساب</button></div>';}}
// ==== MQDATES START ====
// Service duration: by dates or by duration (years/months/days). In duration
// mode equivalent dates are built from a fixed base (2000-01-01) so the
// engines' date-based calculation stays the single source of truth, and the
// duration is displayed as entered.
function mqModeToggle(p) {{
  var m = document.getElementById(p + 'mode');
  var dur = m && m.value === 'duration';
  var sc = document.getElementById(p + 'start-cell'), ec = document.getElementById(p + 'end-cell');
  if (sc) sc.style.display = dur ? 'none' : '';
  if (ec) ec.style.display = dur ? 'none' : '';
  var s = document.getElementById(p + 'start'), e = document.getElementById(p + 'end');
  if (s) s.required = !dur;
  if (e) e.required = !dur;
  var cells = document.querySelectorAll('.durcell[data-p="' + p + '"]');
  for (var i = 0; i < cells.length; i++) cells[i].style.display = dur ? '' : 'none';
}}
function mqGetDates(p) {{
  var m = document.getElementById(p + 'mode');
  if (m && m.value === 'duration') {{
    var y = +document.getElementById(p + 'dur-y').value || 0;
    var mo = +document.getElementById(p + 'dur-m').value || 0;
    var d = +document.getElementById(p + 'dur-d').value || 0;
    if (y + mo + d <= 0) throw new Error('duration required');
    var e2 = new Date(Date.UTC(2000 + y, mo, 1));
    e2.setUTCDate(e2.getUTCDate() + d);
    return {{ startDate: '2000-01-01', endDate: e2.toISOString().slice(0, 10),
             entered: {{ years: y, months: mo, days: d }} }};
  }}
  return {{ startDate: document.getElementById(p + 'start').value,
           endDate: document.getElementById(p + 'end').value, entered: null }};
}}
// ==== MQDATES END ====
function downloadReminder() {{
  var v = document.getElementById('r-expiry').value;
  if (!v) {{ alert('أدخل تاريخ انتهاء الإقامة أولاً.'); return; }}
  var dt = v.replace(/-/g, '');
  var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Mustahaqaty//Iqama Reminder//AR',
    'BEGIN:VEVENT', 'UID:iqama-' + dt + '@mustahqaty.com', 'DTSTAMP:' + dt + 'T090000',
    'DTSTART;VALUE=DATE:' + dt, 'DTEND;VALUE=DATE:' + dt,
    'SUMMARY:انتهاء الإقامة اليوم — جدّد فوراً إن لم تكن جددت',
    'DESCRIPTION:تذكير من موقع مستحقاتي بانتهاء إقامتك. تأخير التجديد غرامته 500 ر.س أول مرة و1,000 ثاني مرة والإبعاد في الثالثة.',
    'BEGIN:VALARM', 'TRIGGER:-P30D', 'ACTION:DISPLAY', 'DESCRIPTION:بقي 30 يوماً على انتهاء إقامتك — ابدأ التجديد', 'END:VALARM',
    'BEGIN:VALARM', 'TRIGGER:-P7D', 'ACTION:DISPLAY', 'DESCRIPTION:بقي 7 أيام على انتهاء إقامتك', 'END:VALARM',
    'END:VEVENT', 'END:VCALENDAR'].join('\\r\\n');
  var a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([ics], {{ type: 'text/calendar' }}));
  a.download = 'iqama-expiry-reminder.ics';
  a.click();
  setTimeout(function () {{ URL.revokeObjectURL(a.href); }}, 4000);
}}
</script>"""
    if lang != "ar":
        # Search normalisation per language (Arabic diacritics/tatweel rules
        # do not apply to English; Urdu maps ة/ى/ے to their Urdu forms).
        _mq = {
            "en": "function mqNorm(s){return (s||'').replace(/\\s+/g,' ').trim().toLowerCase();}",
            "ur": "function mqNorm(s){return (s||'').replace(/[ً-ٰٟ]/g,'').replace(/[إأآ]/g,'ا').replace(/ة/g,'ہ').replace(/ى/g,'ی').replace(/ے/g,'ی').replace(/\\s+/g,' ').trim().toLowerCase();}",
            "bn": "function mqNorm(s){return (s||'').replace(/\\s+/g,' ').trim().toLowerCase();}",
        }[lang]
        _h = re.sub(r"function mqNorm\(s\)\{[^}]*\}", lambda m: _mq, _h, count=1)
    return _h

def footer(lang="ar"):
    _f = f"""<footer><div class="wrap">
<p><strong>{SITE['name']}</strong> — {SITE['descriptor']}</p>
<p class="small">{SITE['independence']}</p>
<p class="small" style="margin-top:16px">جهات المصادر الرسمية التي تُبنى عليها أرقام الموقع:</p>
<div class="srcbadges"><span>وزارة الموارد البشرية والتنمية الاجتماعية</span><span>هيئة الخبراء بمجلس الوزراء</span><span>المؤسسة العامة للتأمينات الاجتماعية GOSI</span><span>منصة قوى</span></div>
<p class="small"><a href="/questions/">أسئلة وأجوبة</a> · <a href="/conformance/">اختبار المطابقة</a> · <a href="/updates/">سجل التغييرات وتحديثات النظام</a> · <a href="/suggest/">اقترح تطويراً أو أكمل معلومة ناقصة</a> · <a href="/privacy/">سياسة الخصوصية</a></p>
<p class="small">تواصل معنا: <a href="mailto:contact@mustahqaty.com">contact@mustahqaty.com</a></p>
<p class="small">آخر مراجعة نظامية: {SITE['last_statutory_review']}</p>
</div><div class="watermark">مستحقاتي</div></footer>"""
    return _i18n.localize(_f, lang) if lang != "ar" else _f

def page(title, body, schema="", lang="ar", rel=""):
    body = _insert_source_token(body, rel)
    ld = f'<script type="application/ld+json">{schema}</script>' if schema else ""
    _cfg = _i18n.LANGS[lang]
    _fonts = {
        "ur": "<link href=\"https://fonts.googleapis.com/css2?family=Almarai:wght@400;700;800&family=Noto+Naskh+Arabic:wght@400;700&display=swap\" rel=\"stylesheet\">",
        "bn": "<link href=\"https://fonts.googleapis.com/css2?family=Almarai:wght@400;700;800&family=Noto+Sans+Bengali:wght@400;700&display=swap\" rel=\"stylesheet\">",
    }.get(lang, "<link href=\"https://fonts.googleapis.com/css2?family=Almarai:wght@400;700;800&display=swap\" rel=\"stylesheet\">")
    _hreflang = "".join(
        f"<link rel=\"alternate\" hreflang=\"{l}\" href=\"https://mustahqaty.com{_i18n.url_for(rel, l)}\">"
        for l in ("ar", "en", "ur", "bn")
        if l == "ar" or _i18n.url_for(rel, "ar")[1:] in I18N_PATHS)
    _hreflang += f"<link rel=\"alternate\" hreflang=\"x-default\" href=\"https://mustahqaty.com{_i18n.url_for(rel, 'ar')}\">"
    _fontstyle = f"<style>{_cfg['font_css']}</style>" if _cfg["font_css"] else ""
    _pg = f"""<!DOCTYPE html>
<html lang="{_cfg['html_lang']}" dir="{_cfg['dir']}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | {SITE['name']}</title>
<meta name="description" content="{html.escape(PAGE_DESCRIPTIONS.get(rel, SITE['descriptor']), quote=True)}">
<meta name="theme-color" content="#0B6B3A">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{_hreflang}
<!-- Google tag (gtag.js) — GA4 Mustahaqaty G-KRP7QVPXD2 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-KRP7QVPXD2"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-KRP7QVPXD2');
</script>
<script>try{{var _t=localStorage.getItem('mq-theme');if(_t)document.documentElement.setAttribute('data-theme',_t);}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{_fonts}
<style>{CSS}</style>{_fontstyle}{ld}</head>
<body><div class="print-head">{SITE['name']} — mustahqaty.com</div>{header(lang, rel)}{body}{footer(lang)}</body></html>"""
    if lang != "ar":
        _pg = _pg.replace('"inLanguage": "ar"', '"inLanguage": "%s"' % lang)
        _pg = _i18n.localize(_pg, lang)
        _pg = _prefix_i18n_links(_pg, lang)
    if _SRC_TOKEN in _pg:
        # After localize on purpose: the line is written per language
        # in _SRC_TEXT, never through the fragment tables.
        _pg = _pg.replace(_SRC_TOKEN, source_line(_calc_slug(rel), lang))
    return _pg

def read_engine(name):
    with open(os.path.join(ENG, name), encoding="utf-8") as f:
        return f.read()

# ------------------------------------------------- calculator source line
# Small «last updated + official source» line under every calculator card
# (Hossam, 2026-12-11). Dates are the last DOCUMENTED update of each
# calculator's data, never the build date: the two official-source
# verification passes of 2026-12-02 (verification-pass-1/2.md) and the
# engine versions built on them (eos 0.3.0 and the leave/notice/overtime/
# daily-wage engines are dated 2026-12-03 in engine/*.js; a calculator
# assembled from several engines carries the newest of their dates; the
# date converter shipped in v4 on 2026-12-02, site2-prep.md). Source URLs
# are the ones those passes actually verified from — no invented links,
# and the two purely calendrical tools say so instead of borrowing one.
# The line is rendered per language AFTER i18n.localize (a token in the
# Arabic body is swapped in page()), so it never goes through the Arabic
# fragment-replacement tables and cannot leak Arabic into en/ur/bn.
_SRC_URLS = {
    "hrsd_labor": "https://www.hrsd.gov.sa/%D8%B9%D9%84%D8%A7%D9%82%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%84",
    "hrsd_levy": "https://www.hrsd.gov.sa/sites/default/files/2021-11/07032022.pdf",
    "gosi_rates": "https://awareness.gosi.gov.sa/businessJourney.html",
    "gosi_annuity": "https://www.gosi.gov.sa/GOSIOnline/Annuity",
    "boe_m273": "https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/eaee8a20-3a54-4aaf-b0d9-b1ad00998962/1",
    "spa_jawazat": "https://spa.gov.sa/453fdfed0d",
}

_SRC_TEXT = {
    "ar": {
        "updated": "آخر تحديث لهذه الحاسبة:", "source": "المصدر الرسمي:",
        "article": "المادة", "articles": "المواد", "sep": "؛ ",
        "dates": {"2026-12-02": "2 ديسمبر 2026", "2026-12-03": "3 ديسمبر 2026"},
        "hrsd_labor": "نظام العمل — وزارة الموارد البشرية والتنمية الاجتماعية (النص الموحّد الحالي)",
        "hrsd_levy": "قواعد حساب المقابل المالي في رخص العمل — وزارة الموارد البشرية والتنمية الاجتماعية",
        "gosi_rates": "المؤسسة العامة للتأمينات الاجتماعية — المنصة التوعوية (نسب الاشتراكات والأجر الخاضع)",
        "gosi_annuity": "المؤسسة العامة للتأمينات الاجتماعية — صفحة المعاشات",
        "boe_m273": "نظام التأمينات الاجتماعية (م/273) — هيئة الخبراء بمجلس الوزراء",
        "spa_jawazat": "بيان المديرية العامة للجوازات في مقابل المرافقين — وكالة الأنباء السعودية (واس)",
        "daily_note": "اشتقاق أجر اليوم (الأجر الفعلي ÷ 30) عُرف حسابي معلن في هذا الموقع، لا نصّ نظامي.",
        "iqama_note": "رسم هوية مقيم (650 ر.س) ما زال بانتظار توثيق رسمي بالمبلغ، كما هو موسوم في النتيجة، ولا يؤكّده أيٌّ من هذين المصدرين؛ وغرامات تأخير التجديد من بيان المديرية العامة للجوازات الرسمي (2020).",
        "family_note": "رسم هوية مقيم (650 ر.س) ما زال بانتظار توثيق رسمي بالمبلغ، كما هو موسوم في النتيجة، ولا يؤكّده أيٌّ من هذين المصدرين، والخطة تفترض ثبات الرسوم طوال المدة.",
        "retirement_note": "حاسبة تقديرية: بعض أرقام النظام الجديد ما زالت قيد التثبيت النهائي كما هو موسوم في النتائج، وحساب المؤسسة هو الملزم.",
        "wage_note": "أثر المعاش تقدير توضيحي مبسّط، وحساب المؤسسة هو الملزم.",
        "date_basis": "الأساس: تقويم أم القرى المدمج في متصفحك — أداة تقويمية لا أرقام نظامية فيها، فلا نصّ رسمي واحد تُبنى عليه.",
        "service_basis": "الأساس: حساب تقويمي بين التاريخين، والتاريخان الهجريان من تقويم أم القرى المدمج في متصفحك؛ وتحويل أجزاء السنة (الأيام ÷ 360) عُرف حسابي معلن في هذا الموقع — لا رقم نظامي في الأداة.",
    },
    "en": {
        "updated": "This calculator was last updated on", "source": "Official source:",
        "article": "Article", "articles": "Articles", "sep": "; ",
        "dates": {"2026-12-02": "2 December 2026", "2026-12-03": "3 December 2026"},
        "hrsd_labor": "the Saudi Labour Law — Ministry of Human Resources and Social Development (current consolidated text)",
        "hrsd_levy": "Rules for calculating the financial levy on work permits — Ministry of Human Resources and Social Development",
        "gosi_rates": "GOSI (General Organization for Social Insurance) — awareness platform (contribution rates and subscription wage)",
        "gosi_annuity": "GOSI — Annuities (pensions) page",
        "boe_m273": "the Social Insurance Law (Royal Decree M/273) — Bureau of Experts at the Council of Ministers",
        "spa_jawazat": "the Jawazat (General Directorate of Passports) statement on the dependents levy — Saudi Press Agency",
        "daily_note": "Deriving the daily wage (actual wage ÷ 30) is this site’s stated calculation convention, not a statutory text.",
        "iqama_note": "The resident ID fee (SAR 650) still awaits an official amount-bearing source, as flagged in the result, and is not confirmed by either source; the late-renewal fines come from the official Jawazat statement (2020).",
        "family_note": "The resident ID fee (SAR 650) still awaits an official amount-bearing source, as flagged in the result, and is not confirmed by either source, and the plan assumes the fees stay unchanged throughout.",
        "retirement_note": "An estimate: some new-system figures are still being finally pinned down, as flagged in the results; GOSI’s own calculation is the binding one.",
        "wage_note": "The pension effect is a simplified illustrative estimate; GOSI’s calculation is the binding one.",
        "date_basis": "Basis: the Umm al-Qura calendar built into your browser — a calendar tool with no statutory figures, so no single official text underlies it.",
        "service_basis": "Basis: calendar arithmetic between the two dates, with the Hijri dates from the Umm al-Qura calendar built into your browser; converting fractions of a year (days ÷ 360) is this site’s stated convention — the tool contains no statutory figure.",
    },
    "ur": {
        "updated": "اس کیلکولیٹر کی آخری تازہ کاری:", "source": "سرکاری ماخذ:",
        "article": "دفعہ", "articles": "دفعات", "sep": "؛ ",
        "dates": {"2026-12-02": "2 دسمبر 2026ء", "2026-12-03": "3 دسمبر 2026ء"},
        "hrsd_labor": "سعودی قانونِ محنت — وزارتِ انسانی وسائل و سماجی ترقی (موجودہ یکجا متن)",
        "hrsd_levy": "ورک پرمٹ پر مالی محصول کے حساب کے قواعد — وزارتِ انسانی وسائل و سماجی ترقی",
        "gosi_rates": "عام ادارہ برائے سماجی بیمہ (GOSI) — آگاہی پلیٹ فارم (اشتراک کی شرحیں اور قابلِ اشتراک اجرت)",
        "gosi_annuity": "عام ادارہ برائے سماجی بیمہ (GOSI) — پنشن کا صفحہ",
        "boe_m273": "قانونِ سماجی بیمہ (شاہی فرمان م/273) — مجلسِ وزرا کا ماہرین بورڈ",
        "spa_jawazat": "جوازات کا زیرِ کفالت محصول پر بیان — سعودی پریس ایجنسی",
        "daily_note": "روزانہ اجرت کا اخذ (اصل اجرت ÷ 30) اس سائٹ کا اعلان کردہ حسابی رواج ہے، قانونی نص نہیں۔",
        "iqama_note": "مقیم کارڈ کی فیس (650 ریال) ابھی رقم سمیت سرکاری توثیق کی منتظر ہے، جیسا نتیجے میں نشان زد ہے، اور ان دونوں ماخذوں میں سے کوئی اس کی تصدیق نہیں کرتا؛ تجدید میں تاخیر کے جرمانے جوازات کے سرکاری بیان (2020ء) سے ہیں۔",
        "family_note": "مقیم کارڈ کی فیس (650 ریال) ابھی رقم سمیت سرکاری توثیق کی منتظر ہے، جیسا نتیجے میں نشان زد ہے، اور ان دونوں ماخذوں میں سے کوئی اس کی تصدیق نہیں کرتا، اور منصوبہ پوری مدت فیسوں کو ثابت فرض کرتا ہے۔",
        "retirement_note": "یہ تخمینی حساب ہے: نئے نظام کے بعض اعداد ابھی حتمی تثبیت کے مرحلے میں ہیں، جیسا نتائج میں نشان زد ہے؛ ادارے کا اپنا حساب ہی پابند ہے۔",
        "wage_note": "پنشن پر اثر ایک سادہ وضاحتی تخمینہ ہے؛ ادارے کا حساب ہی پابند ہے۔",
        "date_basis": "بنیاد: آپ کے براؤزر میں شامل تقویمِ ام القریٰ — یہ تقویمی آلہ ہے، اس میں قانونی اعداد نہیں، اس لیے اس کی بنیاد کوئی ایک سرکاری نص نہیں۔",
        "service_basis": "بنیاد: دونوں تاریخوں کے درمیان تقویمی حساب، اور ہجری تاریخیں آپ کے براؤزر کی تقویمِ ام القریٰ سے؛ سال کے اجزا کی تبدیلی (دن ÷ 360) اس سائٹ کا اعلان کردہ رواج ہے — اس آلے میں کوئی قانونی عدد نہیں۔",
    },
    "bn": {
        "updated": "এই ক্যালকুলেটরের সর্বশেষ হালনাগাদ:", "source": "সরকারি উৎস:",
        "article": "ধারা", "articles": "ধারা", "sep": "; ",
        "dates": {"2026-12-02": "2 ডিসেম্বর 2026", "2026-12-03": "3 ডিসেম্বর 2026"},
        "hrsd_labor": "সৌদি শ্রম আইন — মানবসম্পদ ও সামাজিক উন্নয়ন মন্ত্রণালয় (বর্তমান সমন্বিত পাঠ)",
        "hrsd_levy": "ওয়ার্ক পারমিটে আর্থিক লেভি হিসাবের নিয়ম — মানবসম্পদ ও সামাজিক উন্নয়ন মন্ত্রণালয়",
        "gosi_rates": "সাধারণ সামাজিক বীমা প্রতিষ্ঠান (GOSI) — সচেতনতা প্ল্যাটফর্ম (অবদানের হার ও সাবস্ক্রিপশন মজুরি)",
        "gosi_annuity": "সাধারণ সামাজিক বীমা প্রতিষ্ঠান (GOSI) — পেনশন পৃষ্ঠা",
        "boe_m273": "সামাজিক বীমা আইন (রাজকীয় ডিক্রি M/273) — মন্ত্রিপরিষদের বিশেষজ্ঞ ব্যুরো",
        "spa_jawazat": "নির্ভরশীল লেভি বিষয়ে জাওয়াজাতের বিবৃতি — সৌদি প্রেস এজেন্সি",
        "daily_note": "দৈনিক মজুরির হিসাব (প্রকৃত মজুরি ÷ 30) এই সাইটের ঘোষিত হিসাব-রীতি, আইনি পাঠ নয়।",
        "iqama_note": "মুকিম কার্ডের ফি (650 রিয়াল) এখনও পরিমাণসহ সরকারি নথির অপেক্ষায়, ফলাফলে যেমন চিহ্নিত আছে, এবং এই দুই উৎসের কোনোটিই তা নিশ্চিত করে না; নবায়নে বিলম্বের জরিমানা জাওয়াজাতের সরকারি বিবৃতি (2020) থেকে।",
        "family_note": "মুকিম কার্ডের ফি (650 রিয়াল) এখনও পরিমাণসহ সরকারি নথির অপেক্ষায়, ফলাফলে যেমন চিহ্নিত আছে, এবং এই দুই উৎসের কোনোটিই তা নিশ্চিত করে না, এবং পরিকল্পনাটি পুরো সময় ফি অপরিবর্তিত ধরে নেয়।",
        "retirement_note": "এটি একটি প্রাক্কলন: নতুন ব্যবস্থার কিছু সংখ্যা এখনও চূড়ান্ত যাচাইয়ের পর্যায়ে, ফলাফলে যেমন চিহ্নিত; প্রতিষ্ঠানের নিজের হিসাবই বাধ্যতামূলক।",
        "wage_note": "পেনশনের প্রভাব একটি সরলীকৃত দৃষ্টান্তমূলক প্রাক্কলন; প্রতিষ্ঠানের হিসাবই বাধ্যতামূলক।",
        "date_basis": "ভিত্তি: আপনার ব্রাউজারে অন্তর্নির্মিত উম্মুল কুরা ক্যালেন্ডার — এটি ক্যালেন্ডার-সরঞ্জাম, এতে আইনি সংখ্যা নেই, তাই এর ভিত্তি একক কোনো সরকারি পাঠ নয়।",
        "service_basis": "ভিত্তি: দুই তারিখের মধ্যে ক্যালেন্ডার-হিসাব, হিজরি তারিখ আপনার ব্রাউজারের উম্মুল কুরা ক্যালেন্ডার থেকে; বছরের ভগ্নাংশ রূপান্তর (দিন ÷ 360) এই সাইটের ঘোষিত রীতি — সরঞ্জামটিতে কোনো আইনি সংখ্যা নেই।",
    },
}

# slug -> (last documented data update, [(source key, article numbers or
# None, single-article?)], note/basis key or None). An empty source list
# means a purely calendrical tool: the basis sentence replaces the link.
CALC_SOURCES = {
    "end-of-service": ("2026-12-03", [("hrsd_labor", "75–77 · 80 · 81 · 84 · 85 · 87 · 109 · 111", False)], None),
    "settlement-review": ("2026-12-03", [("hrsd_labor", "75–77 · 84 · 85 · 109 · 111", False)], None),
    "final-settlement": ("2026-12-03", [("hrsd_labor", "75–77 · 84 · 85 · 109 · 111", False)], None),
    "leave-balance": ("2026-12-03", [("hrsd_labor", "109 · 111", False)], None),
    "notice-period": ("2026-12-03", [("hrsd_labor", "75 · 76", False)], None),
    "overtime": ("2026-12-03", [("hrsd_labor", "107", True)], None),
    "daily-wage": ("2026-12-03", [("hrsd_labor", "2", True)], "daily_note"),
    "offer-compare": ("2026-12-03", [("gosi_rates", None, False), ("hrsd_labor", "84", True)], None),
    "net-salary": ("2026-12-02", [("gosi_rates", None, False), ("boe_m273", "8", True)], None),
    "wage-check": ("2026-12-02", [("gosi_rates", None, False), ("gosi_annuity", None, False)], "wage_note"),
    "retirement": ("2026-12-02", [("gosi_annuity", None, False), ("boe_m273", None, False)], "retirement_note"),
    "iqama": ("2026-12-02", [("hrsd_levy", None, False), ("spa_jawazat", None, False)], "iqama_note"),
    "family-plan": ("2026-12-02", [("hrsd_levy", None, False), ("spa_jawazat", None, False)], "family_note"),
    "service-length": ("2026-12-03", [], "service_basis"),
    "date-converter": ("2026-12-02", [], "date_basis"),
}

_SRC_TOKEN = "<!--MQ-SOURCE-LINE-->"

def _calc_slug(rel):
    _p = rel.replace(os.sep, "/").split("/")
    if len(_p) == 3 and _p[0] == "calculators" and _p[2] == "index.html":
        return _p[1] if _p[1] in CALC_SOURCES else None
    return None

def _insert_source_token(body, rel):
    """Put the source-line token right after the last calculator card
    (the date converter and retirement pages carry two cards)."""
    if not _calc_slug(rel):
        return body
    _starts = [m.start() for m in re.finditer(r'<div class="calc-card', body)]
    if not _starts:
        raise ValueError("no calc-card on calculator page: " + rel)
    _depth = 0
    for _m in re.finditer(r"<div\b|</div>", body[_starts[-1]:]):
        _depth += 1 if _m.group(0) != "</div>" else -1
        if _depth == 0:
            _at = _starts[-1] + _m.end()
            return body[:_at] + "\n" + _SRC_TOKEN + body[_at:]
    raise ValueError("unbalanced calc-card on: " + rel)

def source_line(slug, lang):
    _t = _SRC_TEXT[lang]
    _iso, _sources, _note = CALC_SOURCES[slug]
    # Existing .small class + inline margin, no new CSS rule: the CSS is
    # inlined in every page, so a rule would rewrite (and force re-upload
    # of) the whole site for a 60-page change.
    _out = (f'<p class="small srcline" style="margin:12px 2px 0">{_t["updated"]} '
            f'<time datetime="{_iso}">{_t["dates"][_iso]}</time>')
    if _sources:
        _links = []
        for _key, _arts, _single in _sources:
            _a = (f' ({_t["article" if _single else "articles"]} {_arts})'
                  if _arts else "")
            _links.append(f'<a href="{_SRC_URLS[_key]}" target="_blank" '
                          f'rel="noopener noreferrer">{_t[_key]}</a>{_a}')
        _out += f' · {_t["source"]} ' + _t["sep"].join(_links) + "."
    if _note:
        _out += (" " if _sources else " · ") + _t[_note]
    return _out + "</p>"

def trust_line(version):
    return (f"<p class=\"small\">آخر مراجعة نظامية: {SITE['last_statutory_review']} · "
            f"إصدار الخوارزمية: {version} · <a href=\"/conformance/\">اختبار المطابقة</a> · "
            f"<a href=\"/updates/\">سجل التغييرات</a></p>")

def review_note():
    """«آخر مراجعة نظامية» line placed directly under every result area."""
    return (f"<p class=\"small\" style=\"margin-top:8px\">آخر مراجعة نظامية: "
            f"{SITE['last_statutory_review']} — تُراجع الأرقام مع كل تعديل نظامي "
            f"وتُسجَّل في <a href=\"/updates/\">سجل التغييرات</a>.</p>")

def result_placeholder():
    """Empty state of a side result card (Jisr-style): green band + hint."""
    return ('<div class="rband">نتيجتك</div>'
            '<p class="rplaceholder">أدخل بياناتك واضغط زر الحساب، وستظهر '
            'نتيجتك هنا مفصلة بنداً ببنداً بمادتها النظامية.</p>')

# Number of calculators/tools (CALC_CARDS minus the iqama reminder card,
# which points into the iqama page). Used by the homepage pill + stats.
CALC_COUNT = 15

# ---------------------------------------------------------------- EOS form
def eos_form(prefix="", standalone=True):
    form_open = (f"<form id=\"{prefix}eos-form\" onsubmit=\"return runEOS(event,'{prefix}')\">"
                 if standalone else f"<form id=\"{prefix}eos-form\" onsubmit=\"return false\">")
    form_tail = ("<button class=\"calc\" type=\"submit\">احسب مستحقاتي</button>\n</form>\n"
                 f"<div class=\"result\" id=\"{prefix}result\">{result_placeholder()}</div>\n" + review_note()) if standalone else "</form>"
    return form_open + f"""
<div class="grid">
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="{prefix}w-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="{prefix}w-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="{prefix}w-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="{prefix}w-other" min="0" step="any" value="0"></div>
<div><label>إدخال مدة الخدمة</label><select id="{prefix}mode" onchange="mqModeToggle('{prefix}')">
<option value="dates">بالتواريخ</option>
<option value="duration">بالمدة (سنوات وشهور وأيام)</option>
</select></div>
<div id="{prefix}start-cell"><label>تاريخ بداية العمل</label><input type="date" id="{prefix}start" required></div>
<div id="{prefix}end-cell"><label>تاريخ نهاية العمل</label><input type="date" id="{prefix}end" required></div>
<div class="durcell" data-p="{prefix}" style="display:none"><label>مدة الخدمة — سنوات</label><input type="number" id="{prefix}dur-y" min="0" max="60" step="1" value="0"></div>
<div class="durcell" data-p="{prefix}" style="display:none"><label>مدة الخدمة — شهور</label><input type="number" id="{prefix}dur-m" min="0" max="11" step="1" value="0"></div>
<div class="durcell" data-p="{prefix}" style="display:none"><label>مدة الخدمة — أيام</label><input type="number" id="{prefix}dur-d" min="0" max="364" step="1" value="0"></div>
<div><label>سبب انتهاء العلاقة</label><select id="{prefix}reason">
<option value="contract_end">انتهاء العقد أو مدته</option>
<option value="mutual">اتفاق الطرفين</option>
<option value="employer">إنهاء من صاحب العمل لسبب مشروع</option>
<option value="resignation">استقالة (المادة 85)</option>
<option value="resignation_87">استقالة ضمن حالات المادة 87</option>
<option value="worker_art81">ترك العمل لسبب من المادة 81</option>
<option value="employer_art80">فسخ بالمادة 80</option>
<option value="force_majeure">قوة قاهرة / إغلاق نهائي</option>
<option value="probation">خلال فترة التجربة</option>
</select></div>
<div><label>نوع العقد</label><select id="{prefix}ctype">
<option value="indefinite">غير محدد المدة</option>
<option value="fixed">محدد المدة</option>
</select></div>
<div><label>رصيد إجازات غير مستعمل (يوم)</label><input type="number" id="{prefix}leave" min="0" step="any" value="0"></div>
<div><label>الأشهر المتبقية من العقد (للعقد المحدد عند الإنهاء غير المشروع)</label><input type="number" id="{prefix}remain" min="0" step="any" value="0"></div>
</div>
<div style="margin-top:10px" id="{prefix}flags">
<label><input type="checkbox" id="{prefix}unlawful" style="width:auto"> الإنهاء كان لسبب غير مشروع (تعويض المادة 77)</label>
<label><input type="checkbox" id="{prefix}nonotice" style="width:auto"> صاحب العمل لم يلتزم بمهلة الإشعار (المادتان 75 و76)</label>
</div>
""" + form_tail

def eos_script(engine_src):
    return f"""<script>
{engine_src}
var LINE_LABELS = {{
  eos_award: 'مكافأة نهاية الخدمة',
  art77_compensation: 'تعويض الإنهاء غير المشروع (م 77)',
  notice_compensation: 'تعويض مهلة الإشعار (م 75 و76)',
  leave_balance: 'أجر رصيد الإجازات (م 109 و111)'
}};
var _enteredDur = null;
function eosInput(p) {{
  function v(id) {{ return document.getElementById(p + id); }}
  var dates = mqGetDates(p);
  _enteredDur = dates.entered;
  return {{
    workerType: 'regular',
    wage: {{ basic: +v('w-basic').value || 0, housing: +v('w-housing').value || 0,
            transport: +v('w-transport').value || 0, other: +v('w-other').value || 0 }},
    startDate: dates.startDate, endDate: dates.endDate,
    reason: v('reason').value, contractType: v('ctype').value,
    remainingMonths: +v('remain').value || 0,
    unlawfulTermination: v('unlawful').checked,
    noticeNotObserved: v('nonotice').checked,
    paidMonthly: true,
    unusedLeaveDays: +v('leave').value || 0
  }};
}}
function runEOS(ev, p) {{
  ev.preventDefault();
  try {{
    var r = calculateEOS(eosInput(p));
    var rows = r.lines.map(function (l) {{
      return '<tr><td>' + LINE_LABELS[l.key] + '</td><td>' + l.amount.toLocaleString('en-US') + ' ر.س</td></tr>';
    }}).join('');
    var box = document.getElementById(p + 'result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت مستحقات نهاية خدمتي في موقع مستحقاتي: الإجمالي المستحق ' + r.total.toLocaleString('en-US') + ' ر.س — ' + location.href;
    var dur = _enteredDur || r.duration;
    box.innerHTML = '<div class="rband">الإجمالي المستحق<span class="ramt">' + r.total.toLocaleString('en-US') + ' ر.س</span></div>' +
      '<p>مدة الخدمة: ' + dur.years + ' سنة و' + dur.months +
      ' شهر و' + dur.days + ' يوم · الأجر الفعلي: ' + r.actualWage.toLocaleString('en-US') + ' ر.س</p>' +
      '<table>' + rows + '</table>' +
      '<p class="small">حساب تقديري مبني على نظام العمل السعودي — إصدار الخوارزمية ' + r.engineVersion +
      '. الرقم الملزم هو تسوية صاحب العمل الموثقة ومراجعة الجهات المختصة.</p>' + resultActs();
  }} catch (e) {{
    alert('تحقق من المدخلات: التاريخ والأجر مطلوبان بصورة صحيحة.');
  }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- net salary
def net_form():
    return """<form onsubmit="return runNet(event)">
<div class="grid">
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="n-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="n-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="n-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="n-other" min="0" step="any" value="0"></div>
<div><label>الجنسية</label><select id="n-nat">
<option value="saudi">سعودي</option><option value="non_saudi">غير سعودي</option></select></div>
<div><label>نظام التأمينات (للسعودي)</label><select id="n-track">
<option value="old">المشتركون قبل 3 يوليو 2024</option>
<option value="new">النظام الجديد (م/273)</option></select></div>
<div><label>السنة</label><input type="number" id="n-year" min="2024" max="2035" value="2026"></div>
<div><label>الشهر</label><input type="number" id="n-month" min="1" max="12" value="12"></div>
</div>
<button class="calc" type="submit">احسب الصافي</button>
<div class="result" id="n-result"></div>
</form>""" + review_note()

def net_script(src):
    return f"""<script>
{src}
var NET_LABELS = {{
  pension_employee: 'اشتراك المعاشات — يتحمله العامل',
  saned_employee: 'ساند — يتحمله العامل',
  pension_employer: 'اشتراك المعاشات — يتحمله صاحب العمل',
  hazards_employer: 'الأخطار المهنية — يتحملها صاحب العمل',
  saned_employer: 'ساند — يتحمله صاحب العمل'
}};
function runNet(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var r = calculateNetSalary({{
      basic: +v('n-basic').value || 0, housing: +v('n-housing').value || 0,
      transport: +v('n-transport').value || 0, other: +v('n-other').value || 0,
      nationality: v('n-nat').value, track: v('n-track').value,
      year: +v('n-year').value || 2026, month: +v('n-month').value || 1
    }});
    var rows = r.lines.map(function (l) {{
      return '<tr><td>' + NET_LABELS[l.key] + ' (' + (l.rate * 100) + '%)</td><td>' + l.amount.toLocaleString('en-US') + ' ر.س</td></tr>';
    }}).join('');
    var box = v('n-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت صافي راتبي في موقع مستحقاتي: الصافي ' + r.net.toLocaleString('en-US') + ' ر.س من إجمالي ' + r.gross.toLocaleString('en-US') + ' ر.س — ' + location.href;
    box.innerHTML = '<p>الأجر الخاضع للاشتراك (الأساسي + السكن، بسقف 45,000): ' + r.subscriptionWage.toLocaleString('en-US') +
      ' ر.س · الإجمالي قبل الاستقطاع: ' + r.gross.toLocaleString('en-US') + ' ر.س</p><table>' + rows + '</table>' +
      '<p class="total">صافي الراتب: ' + r.net.toLocaleString('en-US') + ' ر.س</p>' +
      '<p class="small">تكلفة صاحب العمل الكلية: ' + r.employerTotalCost.toLocaleString('en-US') + ' ر.س · إصدار الخوارزمية ' + r.engineVersion + '</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- iqama
def iqama_forms():
    return """<form onsubmit="return runIqama(event)">
<h3>فاتورة التجديد السنوية</h3>
<div class="grid">
<div><label>عدد سنوات التجديد</label><input type="number" id="q-years" min="1" max="5" value="1"></div>
<div><label>عدد المرافقين والتابعين</label><input type="number" id="q-deps" min="0" step="1" value="0"></div>
<div><label>فئة المقابل المالي على العامل</label><select id="q-tier">
<option value="over">أكثر من السعوديين (800 ر.س شهرياً)</option>
<option value="under">لا يتجاوزون السعوديين (700 ر.س شهرياً)</option>
<option value="exempt">منشأة صغيرة معفاة</option></select></div>
</div>
<button class="calc" type="submit">احسب الفاتورة</button>
<div class="result" id="q-result"></div>
</form>""" + review_note() + """
<form onsubmit="return runVisa(event)" style="margin-top:34px">
<h3>رسوم تأشيرة الخروج والعودة</h3>
<div class="grid">
<div><label>نوع التأشيرة</label><select id="v-type">
<option value="single">مفردة (سفرة واحدة)</option><option value="multiple">متعددة</option></select></div>
<div><label>المدة الكلية (شهر)</label><input type="number" id="v-months" min="1" max="24" value="2"></div>
<div><label>التمديد وأنت خارج المملكة؟</label><select id="v-outside">
<option value="no">لا</option><option value="yes">نعم — رسم الشهر الإضافي يتضاعف</option></select></div>
</div>
<button class="calc" type="submit">احسب رسم التأشيرة</button>
<div class="result" id="v-result"></div>
</form>""" + review_note()

def iqama_script(src):
    return f"""<script>
{src}
var IQ_LABELS = {{
  iqama_fee: 'رسم إصدار/تجديد هوية مقيم',
  work_permit: 'رسم رخصة العمل',
  financial_levy: 'المقابل المالي على العامل الوافد',
  dependents_fee: 'المقابل المالي على المرافقين (يُستحصل مقدماً عن السنة)'
}};
function runIqama(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  var r = calculateIqamaBill({{ years: +v('q-years').value || 1, dependents: +v('q-deps').value || 0, levyTier: v('q-tier').value }});
  var rows = r.lines.map(function (l) {{
    return '<tr><td>' + IQ_LABELS[l.key] + (l.verified ? '' : ' <span class="flag">بانتظار توثيق رسمي بالمبلغ</span>') +
      '</td><td>' + l.amount.toLocaleString('en-US') + ' ر.س</td></tr>';
  }}).join('');
  var box = v('q-result');
  box.style.display = 'block';
  box.classList.add('show');
  window._shareText = 'حسبت فاتورة تجديد الإقامة في موقع مستحقاتي: الإجمالي ' + r.total.toLocaleString('en-US') + ' ر.س — ' + location.href;
  box.innerHTML = '<table>' + rows + '</table><p class="total">إجمالي الفاتورة: ' + r.total.toLocaleString('en-US') +
    ' ر.س</p><p class="small">إصدار الخوارزمية ' + r.engineVersion + ' · غرامة تأخير التجديد: 500 ر.س أول مرة، و1,000 ثاني مرة، والثالثة إبعاد.</p>' + resultActs();
  return false;
}}
function runVisa(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  var r = exitReentryFee({{ type: v('v-type').value, months: +v('v-months').value || 1, outsideKingdom: v('v-outside').value === 'yes' }});
  var box = v('v-result');
  box.style.display = 'block';
  box.classList.add('show');
  window._shareText = 'حسبت رسم تأشيرة الخروج والعودة في موقع مستحقاتي: الإجمالي ' + r.total.toLocaleString('en-US') + ' ر.س — ' + location.href;
  box.innerHTML = '<p>الرسم الأساسي: ' + r.base + ' ر.س (يغطي ' + r.coveredMonths + ' شهر) · أشهر إضافية: ' + r.extraMonths +
    ' × ' + r.extraRate + ' ر.س</p><p class="total">الإجمالي: ' + r.total.toLocaleString('en-US') + ' ر.س</p>' + resultActs();
  return false;
}}
</script>"""

# ---------------------------------------------------------- pension
def pension_form():
    return """<form onsubmit="return runPension(event)">
<div class="grid">
<div><label>فئة المشترك</label><select id="p-branch">
<option value="old">مشترك قبل 3 يوليو 2024 (النظام السابق)</option>
<option value="old_modified">مشترك قديم ضمن الفئة الانتقالية المعدَّلة</option>
<option value="new">النظام الجديد (م/273)</option></select></div>
<div><label>متوسط الأجر (ر.س)</label><input type="number" id="p-avg" min="0" step="any" required></div>
<div><label>العمر الحالي</label><input type="number" id="p-age" min="18" max="80" value="60"></div>
</div>
<h3>بيانات النظام القديم</h3>
<div class="grid">
<div><label>أشهر الاشتراك قبل 1/1/1422هـ</label><input type="number" id="p-pre" min="0" step="1" value="0"></div>
<div><label>أشهر الاشتراك بعد 1/1/1422هـ</label><input type="number" id="p-post" min="0" step="1" value="240"></div>
<div><label>عدد المعالين</label><input type="number" id="p-deps" min="0" step="1" value="0"></div>
</div>
<h3>بيانات الفئة الانتقالية المعدَّلة (من جدولي التدرج في النظام)</h3>
<div class="grid">
<div><label>السن النظامية المتدرجة</label><input type="number" id="p-statutory" min="58" max="65" placeholder="اختياري"></div>
<div><label>أشهر التقاعد المبكر المتدرجة</label><input type="number" id="p-early" min="300" max="360" placeholder="اختياري"></div>
</div>
<h3>بيانات النظام الجديد</h3>
<div class="grid">
<div><label>إجمالي أشهر الاشتراك</label><input type="number" id="p-months" min="0" step="1" value="0"></div>
</div>
<p class="small">متوسط الأجر: للقديم متوسط آخر سنتين؛ وللجديد متوسط أعلى 180 شهراً.</p>
<button class="calc" type="submit">احسب المعاش التقديري</button>
<div class="result" id="p-result"></div>
</form>""" + review_note()

def pension_script(src):
    return f"""<script>
{src}
function runPension(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  function num(id) {{ var x = v(id).value; return x === '' ? null : +x; }}
  try {{
    var r = calculatePension({{
      branch: v('p-branch').value,
      averageWage: +v('p-avg').value || 0,
      age: num('p-age'),
      monthsPre1422: +v('p-pre').value || 0,
      monthsPost1422: +v('p-post').value || 0,
      dependents: +v('p-deps').value || 0,
      months: +v('p-months').value || 0,
      statutoryAge: num('p-statutory'),
      earlyMonths: num('p-early')
    }});
    var elig = r.eligible == null ? '' : (r.eligible
      ? '<p class="ok">مستوفٍ لشرط الاستحقاق (' + (r.eligibilityKind === 'normal' ? 'تقاعد نظامي' : 'تقاعد مبكر') + ')</p>'
      : '<p class="bad">غير مستوفٍ بعد لشروط الاستحقاق بهذه المدخلات</p>');
    var extra = '';
    if (r.reductionRate) extra += '<p>نسبة خصم التقاعد المبكر: ' + (r.reductionRate * 100) + '%</p>';
    if (r.partialVerification) extra += '<p><span class="flag">أرقام هذا الفرع قيد التثبيت النهائي من نصوص النظام</span></p>';
    if (r.notes.indexOf('transitional_tables_pending') >= 0) extra += '<p><span class="flag">أدخل السن النظامية وأشهر المبكر من جدول التدرج الانتقالي لحسم الاستحقاق</span></p>';
    var box = v('p-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت معاشي التقاعدي التقديري في موقع مستحقاتي: ' + r.pension.toLocaleString('en-US') + ' ر.س شهرياً — ' + location.href;
    box.innerHTML = elig + extra + '<p class="total">المعاش التقديري: ' + r.pension.toLocaleString('en-US') +
      ' ر.س شهرياً</p><p class="small">قبل تطبيق الحد الأدنى كان: ' + r.rawPension.toLocaleString('en-US') +
      ' ر.س · الحد الأدنى المطبق: ' + r.minimumApplied.toLocaleString('en-US') + ' ر.س · إصدار الخوارزمية ' + r.engineVersion + '</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- settlement review
def settlement_form():
    return """<p>أدخل بيانات حالتك أولاً، ثم أرقام التسوية التي عرضها عليك صاحب العمل، وسنقارنها بالمستحق النظامي بنداً ببنداً.</p>
""" + eos_form("s-", standalone=False) + """
<form onsubmit="return runReview(event)" style="margin-top:26px">
<h3>أرقام التسوية المعروضة عليك (ر.س)</h3>
<div class="grid">
<div><label>مكافأة نهاية الخدمة المعروضة</label><input type="number" id="o-award" min="0" step="any"></div>
<div><label>أجر رصيد الإجازات المعروض</label><input type="number" id="o-leave" min="0" step="any"></div>
<div><label>تعويض الإشعار المعروض</label><input type="number" id="o-notice" min="0" step="any"></div>
<div><label>تعويض الإنهاء غير المشروع المعروض</label><input type="number" id="o-art77" min="0" step="any"></div>
<div><label>أو الإجمالي المعروض فقط</label><input type="number" id="o-total" min="0" step="any"></div>
</div>
<button class="calc" type="submit">راجع التسوية</button>
<div class="result" id="o-result"></div>
</form>""" + review_note()

def settlement_script(eos_src, review_src):
    shim = "var eos = { calculateEOS: calculateEOS };"
    review_src = review_src.replace("var eos = require('./eos.js');", shim)
    return f"""<script>
{eos_src}
{review_src}
var DIAG_LABELS = {{
  basic_only: 'يبدو أن التسوية حُسبت على الأجر الأساسي وحده — والصحيح نظاماً هو الأجر الفعلي كاملاً بكل بدلاته.',
  fraction_ignored: 'المعروض يساوي المكافأة كاملة دون تطبيق نسبة الاستقالة في المادة 85.',
  fraction_mismatch: 'النسبة المطبقة على مكافأة الاستقالة لا تطابق نسب المادة 85.',
  leave_missing: 'رصيد الإجازات غير المستعملة غير موجود في التسوية المعروضة وهو مستحق بالمادتين 109 و111.',
  notice_missing: 'تعويض مهلة الإشعار غير موجود في التسوية المعروضة رغم عدم التزام صاحب العمل بها.'
}};
var REV_LABELS = {{ eos_award: 'مكافأة نهاية الخدمة', leave_balance: 'أجر رصيد الإجازات', notice_compensation: 'تعويض الإشعار', art77_compensation: 'تعويض الإنهاء غير المشروع' }};
var _enteredDur = null;
function eosInput(p) {{
  function v(id) {{ return document.getElementById(p + id); }}
  var dates = mqGetDates(p);
  _enteredDur = dates.entered;
  return {{
    workerType: 'regular',
    wage: {{ basic: +v('w-basic').value || 0, housing: +v('w-housing').value || 0,
            transport: +v('w-transport').value || 0, other: +v('w-other').value || 0 }},
    startDate: dates.startDate, endDate: dates.endDate,
    reason: v('reason').value, contractType: v('ctype').value,
    remainingMonths: +v('remain').value || 0,
    unlawfulTermination: v('unlawful').checked,
    noticeNotObserved: v('nonotice').checked,
    paidMonthly: true,
    unusedLeaveDays: +v('leave').value || 0
  }};
}}
function runReview(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  function opt(id) {{ var x = v(id).value; return x === '' ? null : +x; }}
  try {{
    var offered = {{}};
    if (opt('o-total') != null && opt('o-award') == null) offered.total = opt('o-total');
    else {{
      if (opt('o-award') != null) offered.eos_award = opt('o-award');
      if (opt('o-leave') != null) offered.leave_balance = opt('o-leave');
      if (opt('o-notice') != null) offered.notice_compensation = opt('o-notice');
      if (opt('o-art77') != null) offered.art77_compensation = opt('o-art77');
    }}
    var r = reviewSettlement(eosInput('s-'), offered);
    var verdict = r.verdict === 'matches' ? '<p class="ok">التسوية المعروضة تطابق المستحق النظامي</p>'
      : r.verdict === 'short' ? '<p class="bad">التسوية المعروضة أقل من المستحق النظامي</p>'
      : '<p class="ok">التسوية المعروضة أعلى من الحد النظامي الأدنى</p>';
    var rows = r.lines.map(function (l) {{
      return '<tr><td>' + REV_LABELS[l.key] + '</td><td>' + l.due.toLocaleString('en-US') + '</td><td>' +
        (l.offered == null ? 'غير مذكور' : l.offered.toLocaleString('en-US')) + '</td></tr>';
    }}).join('');
    var diags = r.diagnoses.map(function (d) {{ return '<div class="diag">' + DIAG_LABELS[d] + '</div>'; }}).join('');
    var COLORS = ['#0B6B3A', '#D9A62E', '#0F2B46', '#7fb069'];
    var bar = '', leg = '';
    if (r.dueTotal > 0 && r.lines.length) {{
      bar = '<div class="stackbar">' + r.lines.map(function (l, i) {{
        var pct = Math.max(0, l.due / r.dueTotal * 100);
        return '<div style="width:' + pct + '%;background:' + COLORS[i % COLORS.length] + '"></div>';
      }}).join('') + '</div>';
      leg = '<p class="stackleg">' + r.lines.map(function (l, i) {{
        return '<span style="color:' + COLORS[i % COLORS.length] + '">■</span> ' + REV_LABELS[l.key] + ' ' +
          Math.round(l.due / r.dueTotal * 100) + '%';
      }}).join(' · ') + '</p>';
    }}
    var box = v('o-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'راجعت تسويتي في موقع مستحقاتي: المستحق ' + r.dueTotal.toLocaleString('en-US') + ' ر.س والمعروض ' +
      r.offeredTotal.toLocaleString('en-US') + ' ر.س — ' + location.href;
    box.innerHTML = verdict + (rows ? '<table><tr><th>البند</th><th>المستحق</th><th>المعروض</th></tr>' + rows + '</table>' : '') + bar + leg +
      '<p class="total">المستحق: ' + r.dueTotal.toLocaleString('en-US') + ' ر.س · المعروض: ' + r.offeredTotal.toLocaleString('en-US') +
      ' ر.س · الفرق: ' + r.difference.toLocaleString('en-US') + ' ر.س (' + r.differencePercent + '%)</p>' + diags +
      '<p class="small">مراجعة تقديرية للاسترشاد — الفصل في أي نزاع للمحكمة العمالية والجهات المختصة.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من مدخلات الحالة والتسوية.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- offer compare
def _offer_side(p, name):
    return f"""<div class="subcard"><h3 style="margin-top:0">{name}</h3>
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="{p}-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="{p}-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="{p}-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="{p}-other" min="0" step="any" value="0"></div>
<div><label>الجنسية</label><select id="{p}-nat">
<option value="saudi">سعودي</option><option value="non_saudi">غير سعودي</option></select></div>
<div><label>نظام التأمينات (للسعودي)</label><select id="{p}-track">
<option value="old">المشتركون قبل 3 يوليو 2024</option>
<option value="new">النظام الجديد (م/273)</option></select></div>
</div>"""

def offer_form():
    return """<form onsubmit="return runCompare(event)">
<div class="duo">""" + _offer_side("oa", "العرض الأول") + _offer_side("ob", "العرض الثاني") + """</div>
<div class="grid" style="margin-top:14px">
<div><label>السنة (لحساب نسبة النظام الجديد)</label><input type="number" id="oc-year" min="2024" max="2035" value="2026"></div>
<div><label>الشهر</label><input type="number" id="oc-month" min="1" max="12" value="12"></div>
</div>
<button class="calc" type="submit">قارن العرضين</button>
<div class="result" id="oc-result"></div>
</form>""" + review_note()

def offer_script(net_src, eos_src):
    return f"""<script>
{net_src}
{eos_src}
// ==== CORE START ====
function offerValue(o, year, month) {{
  var net = calculateNetSalary({{
    basic: o.basic, housing: o.housing, transport: o.transport, other: o.other,
    nationality: o.nat, track: o.track, year: year, month: month
  }});
  var eos = calculateEOS({{
    workerType: 'regular',
    wage: {{ basic: o.basic, housing: o.housing, transport: o.transport, other: o.other }},
    startDate: '2025-01-01', endDate: '2026-01-01',
    reason: 'contract_end', contractType: 'indefinite'
  }});
  var eosYear = eos.total;
  return {{
    gross: net.gross, subscriptionWage: net.subscriptionWage,
    employeeDeductions: net.employeeDeductions, net: net.net,
    employerTotalCost: net.employerTotalCost,
    eosYear: eosYear, eosMonthly: eosYear / 12,
    monthlyValue: net.net + eosYear / 12
  }};
}}
function compareOffers(a, b, year, month) {{
  var va = offerValue(a, year, month), vb = offerValue(b, year, month);
  var diff = va.monthlyValue - vb.monthlyValue;
  return {{ a: va, b: vb, diffMonthly: diff, diffYearly: diff * 12,
            winner: diff > 0 ? 'a' : (diff < 0 ? 'b' : 'tie') }};
}}
// ==== CORE END ====
function readOffer(p) {{
  function v(id) {{ return document.getElementById(p + id); }}
  return {{ basic: +v('-basic').value || 0, housing: +v('-housing').value || 0,
            transport: +v('-transport').value || 0, other: +v('-other').value || 0,
            nat: v('-nat').value, track: v('-track').value }};
}}
function fmt(n) {{ return n.toLocaleString('en-US'); }}
function runCompare(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var r = compareOffers(readOffer('oa'), readOffer('ob'),
      +v('oc-year').value || 2026, +v('oc-month').value || 1);
    function row(label, x, y) {{
      return '<tr><td>' + label + '</td><td>' + fmt(x) + '</td><td>' + fmt(y) + '</td></tr>';
    }}
    var verdict;
    if (r.winner === 'tie') {{
      verdict = '<p class="verdict">العرضان متكافئان في القيمة الشهرية الكلية بهذه الأرقام.</p>';
    }} else {{
      var wname = r.winner === 'a' ? 'العرض الأول' : 'العرض الثاني';
      verdict = '<p class="verdict">' + wname + ' أفضل بقيمة ' + fmt(Math.round(Math.abs(r.diffMonthly) * 100) / 100) +
        ' ر.س شهرياً — أي ' + fmt(Math.round(Math.abs(r.diffYearly) * 100) / 100) + ' ر.س في السنة.</p>';
    }}
    var box = v('oc-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'قارنت بين عرضَي عمل في موقع مستحقاتي: الفرق ' + fmt(Math.round(Math.abs(r.diffMonthly) * 100) / 100) +
      ' ر.س شهرياً لصالح ' + (r.winner === 'tie' ? 'لا أحد — متكافئان' : (r.winner === 'a' ? 'العرض الأول' : 'العرض الثاني')) + ' — ' + location.href;
    box.innerHTML = '<table><tr><th>البند</th><th>العرض الأول</th><th>العرض الثاني</th></tr>' +
      row('الإجمالي الشهري قبل الاستقطاع', r.a.gross, r.b.gross) +
      row('صافي الراتب الشهري', r.a.net, r.b.net) +
      row('استحقاق نهاية خدمة سنة واحدة (تقديري)', r.a.eosYear, r.b.eosYear) +
      row('ما يعادله شهرياً من نهاية الخدمة', Math.round(r.a.eosMonthly * 100) / 100, Math.round(r.b.eosMonthly * 100) / 100) +
      row('القيمة الشهرية الكلية (صافي + نهاية خدمة)', Math.round(r.a.monthlyValue * 100) / 100, Math.round(r.b.monthlyValue * 100) / 100) +
      row('تكلفة صاحب العمل الكلية شهرياً', r.a.employerTotalCost, r.b.employerTotalCost) +
      '</table>' + verdict +
      '<p class="small">استحقاق نهاية الخدمة تقديري لسنة عمل واحدة بفرض الاستحقاق الكامل (كأن تنتهي العلاقة بانتهاء العقد)؛ عند الاستقالة تُطبق نسب المادة 85 فتقل القيمة. المقارنة بالأرقام وحدها — الاستقرار وطبيعة العمل وفرص الترقي عوامل لا تُقاس هنا.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من مدخلات العرضين.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- family plan
def family_form():
    return """<form onsubmit="return runFamily(event)">
<div class="grid">
<div><label>عدد المرافقين والتابعين</label><input type="number" id="f-deps" min="0" max="30" step="1" value="2"></div>
<div><label>فئة المقابل المالي على العامل</label><select id="f-tier">
<option value="over">أكثر من السعوديين (800 ر.س شهرياً)</option>
<option value="under">لا يتجاوزون السعوديين (700 ر.س شهرياً)</option>
<option value="exempt">منشأة صغيرة معفاة</option></select></div>
<div><label>عدد السنوات للأمام</label><input type="number" id="f-years" min="1" max="10" step="1" value="5"></div>
</div>
<button class="calc" type="submit">ابنِ خطة السنوات</button>
<div class="result" id="f-result"></div>
</form>""" + review_note()

def family_script(src):
    return f"""<script>
{src}
// ==== CORE START ====
function familyPlan(deps, tier, years) {{
  var one = calculateIqamaBill({{ years: 1, dependents: deps, levyTier: tier }});
  var lm = {{}};
  one.lines.forEach(function (l) {{ lm[l.key] = l.amount; }});
  var rows = [], prevCum = 0;
  for (var y = 1; y <= years; y++) {{
    var cum = calculateIqamaBill({{ years: y, dependents: deps, levyTier: tier }}).total;
    rows.push({{ year: y, iqama: lm.iqama_fee || 0, permit: lm.work_permit || 0,
                 levy: lm.financial_levy || 0, deps: lm.dependents_fee || 0,
                 total: cum - prevCum, cumulative: cum }});
    prevCum = cum;
  }}
  return {{ rows: rows, grandTotal: prevCum, unverified: one.hasUnverifiedLines }};
}}
// ==== CORE END ====
function fmt(n) {{ return n.toLocaleString('en-US'); }}
function runFamily(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var r = familyPlan(+v('f-deps').value || 0, v('f-tier').value,
      Math.min(10, Math.max(1, +v('f-years').value || 1)));
    var rows = r.rows.map(function (x) {{
      return '<tr><td>السنة ' + x.year + '</td><td>' + fmt(x.iqama) + '</td><td>' + fmt(x.permit) +
        '</td><td>' + fmt(x.levy) + '</td><td>' + fmt(x.deps) + '</td><td>' + fmt(x.total) +
        '</td><td>' + fmt(x.cumulative) + '</td></tr>';
    }}).join('');
    var box = v('f-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'خططت تكلفة إقامة أسرتي في موقع مستحقاتي: الإجمالي التراكمي ' + fmt(r.grandTotal) + ' ر.س — ' + location.href;
    box.innerHTML = '<table><tr><th>السنة</th><th>رسم الإقامة</th><th>رخصة العمل</th><th>المقابل المالي</th><th>المرافقون</th><th>إجمالي السنة</th><th>التراكمي</th></tr>' +
      rows + '</table>' +
      '<p class="total">الإجمالي التراكمي: ' + fmt(r.grandTotal) + ' ر.س</p>' +
      (r.unverified ? '<p><span class="flag">رسم إصدار/تجديد هوية مقيم (650 ر.س) بانتظار توثيق رسمي بالمبلغ</span></p>' : '') +
      '<p class="small">الخطة بافتراض ثبات الرسوم الحالية وعدد المرافقين طوال المدة — أي تغيير نظامي أو تغيّر في عدد التابعين يغيّر الأرقام. المقابل المالي على المرافقين يُستحصل مقدماً عن كل سنة.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- wage check
def wage_form():
    return """<form onsubmit="return runWageCheck(event)">
<div class="duo">
<div class="subcard"><h3 style="margin-top:0">أجرك الفعلي الحقيقي</h3>
<div><label>الأجر الأساسي الفعلي (ر.س)</label><input type="number" id="wa-basic" min="0" step="any" required></div>
<div><label>بدل السكن الفعلي (ر.س)</label><input type="number" id="wa-housing" min="0" step="any" value="0"></div>
</div>
<div class="subcard"><h3 style="margin-top:0">الأجر المسجل في التأمينات</h3>
<div><label>الأساسي المسجل (ر.س)</label><input type="number" id="wr-basic" min="0" step="any" required></div>
<div><label>بدل السكن المسجل (ر.س)</label><input type="number" id="wr-housing" min="0" step="any" value="0"></div>
</div>
</div>
<div class="grid" style="margin-top:14px">
<div><label>الجنسية</label><select id="w-nat">
<option value="saudi">سعودي</option><option value="non_saudi">غير سعودي</option></select></div>
<div><label>نظام التأمينات (للسعودي)</label><select id="w-track">
<option value="old">المشتركون قبل 3 يوليو 2024</option>
<option value="new">النظام الجديد (م/273)</option></select></div>
<div><label>إجمالي أشهر الاشتراك المتوقعة (لتقدير أثر المعاش)</label><input type="number" id="w-months" min="12" max="600" step="1" value="360"></div>
<div><label>السنة</label><input type="number" id="w-year" min="2024" max="2035" value="2026"></div>
<div><label>الشهر</label><input type="number" id="w-month" min="1" max="12" value="12"></div>
</div>
<button class="calc" type="submit">افحص الفرق</button>
<div class="result" id="w-result"></div>
</form>""" + review_note()

def wage_script(net_src, pension_src):
    return f"""<script>
{net_src}
{pension_src}
// ==== CORE START ====
function wageCheck(aBasic, aHousing, rBasic, rHousing, nat, track, branch, months, year, month) {{
  function subWage(b, h) {{ return Math.min(b + h, 45000); }}
  var inA = {{ basic: aBasic, housing: aHousing, transport: 0, other: 0, nationality: nat, track: track, year: year, month: month }};
  var inR = {{ basic: rBasic, housing: rHousing, transport: 0, other: 0, nationality: nat, track: track, year: year, month: month }};
  var netA = calculateNetSalary(inA), netR = calculateNetSalary(inR);
  var out = {{
    subActual: subWage(aBasic, aHousing), subRegistered: subWage(rBasic, rHousing),
    empGap: netA.employeeDeductions - netR.employeeDeductions,
    emprGap: netA.employerContributions - netR.employerContributions,
    totalGapMonthly: (netA.employeeDeductions + netA.employerContributions) -
                     (netR.employeeDeductions + netR.employerContributions),
    pensionActual: null, pensionRegistered: null, pensionGap: null, partial: false
  }};
  if (nat === 'saudi') {{
    var pA, pR;
    if (branch === 'new') {{
      pA = calculatePension({{ branch: 'new', averageWage: out.subActual, months: months, age: 65 }});
      pR = calculatePension({{ branch: 'new', averageWage: out.subRegistered, months: months, age: 65 }});
      out.partial = true;
    }} else {{
      pA = calculatePension({{ branch: 'old', averageWage: out.subActual, monthsPre1422: 0, monthsPost1422: months, dependents: 0, age: 60 }});
      pR = calculatePension({{ branch: 'old', averageWage: out.subRegistered, monthsPre1422: 0, monthsPost1422: months, dependents: 0, age: 60 }});
    }}
    out.pensionActual = pA.pension; out.pensionRegistered = pR.pension;
    out.pensionGap = pA.pension - pR.pension;
  }}
  return out;
}}
// ==== CORE END ====
function fmt(n) {{ return n.toLocaleString('en-US'); }}
function runWageCheck(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var nat = v('w-nat').value;
    var branch = v('w-track').value === 'new' ? 'new' : 'old';
    var r = wageCheck(+v('wa-basic').value || 0, +v('wa-housing').value || 0,
      +v('wr-basic').value || 0, +v('wr-housing').value || 0,
      nat, v('w-track').value, branch, +v('w-months').value || 360,
      +v('w-year').value || 2026, +v('w-month').value || 1);
    var gap2 = function (n) {{ return Math.round(n * 100) / 100; }};
    var h = '<table><tr><th>البند</th><th>بالأجر الفعلي</th><th>بالأجر المسجل</th><th>الفرق شهرياً</th></tr>' +
      '<tr><td>الأجر الخاضع للاشتراك</td><td>' + fmt(r.subActual) + '</td><td>' + fmt(r.subRegistered) + '</td><td>' + fmt(r.subActual - r.subRegistered) + '</td></tr></table>';
    if (r.totalGapMonthly === 0) {{
      h += '<p class="ok">لا فرق: الأجر المسجل يطابق أجرك الفعلي بهذه الأرقام.</p>';
    }} else {{
      h += '<p class="total">فرق الاشتراكات الكلي: ' + fmt(gap2(r.totalGapMonthly)) + ' ر.س شهرياً — ' +
        fmt(gap2(r.totalGapMonthly * 12)) + ' ر.س في السنة</p>' +
        '<p>منه ما كان سيتحمله صاحب العمل زيادة: ' + fmt(gap2(r.emprGap)) + ' ر.س شهرياً' +
        (nat === 'saudi' ? '، وما كان سيُستقطع منك: ' + fmt(gap2(r.empGap)) + ' ر.س شهرياً.' : '.</p>');
      if (nat === 'saudi') {{
        h += '<p>أثره التقديري على المعاش: بافتراض بقاء التسجيل على هذا الأجر طوال مدة الاشتراك المدخلة ومساواة متوسط الأجر الخاضع للأجر الحالي، معاشك التقديري ' +
          fmt(r.pensionActual) + ' ر.س بالأجر الفعلي مقابل ' + fmt(r.pensionRegistered) +
          ' ر.س بالأجر المسجل — فرق تقديري ' + fmt(gap2(r.pensionGap)) + ' ر.س شهرياً مدى الحياة. <span class="flag">تقدير توضيحي مبسّط لا حساب نهائي</span></p>';
        if (r.partial) h += '<p><span class="flag">أرقام فرع النظام الجديد قيد التثبيت النهائي من نصوص النظام</span></p>';
      }} else {{
        h += '<p>غير السعودي لا يشترك في فرع المعاشات، فلا أثر معاشياً — الفرق يقتصر على اشتراكات الأخطار المهنية التي يتحملها صاحب العمل.</p>';
      }}
    }}
    h += '<div class="diag">تنبيه مهم: مكافأة نهاية الخدمة تُحسب قانوناً على أجرك الفعلي الأخير كاملاً (الأساسي وكل البدلات الثابتة) مهما كان الأجر المسجل في التأمينات — تسجيل أجر أقل لا ينقص مكافأتك، لكنه ينقص معاشك ومزايا التأمينات المبنية على الأجر الخاضع.</div>';
    var box = v('w-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'فحصت أجري المسجل في التأمينات بموقع مستحقاتي: فرق الاشتراكات ' + fmt(gap2(r.totalGapMonthly)) + ' ر.س شهرياً — ' + location.href;
    box.innerHTML = h + '<p class="small">الأجر الخاضع للاشتراك = الأساسي + السكن بسقف 45,000 ر.س. الأرقام تقديرية للاسترشاد، وبيانات اشتراكك الرسمية لدى المؤسسة العامة للتأمينات الاجتماعية.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- leave balance
def leave_form():
    return """<form onsubmit="return runLeave(event)">
<div class="grid">
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="l-w-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="l-w-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="l-w-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="l-w-other" min="0" step="any" value="0"></div>
<div><label>إدخال مدة الخدمة</label><select id="l-mode" onchange="mqModeToggle('l-')">
<option value="dates">بالتواريخ</option>
<option value="duration">بالمدة (سنوات وشهور وأيام)</option>
</select></div>
<div id="l-start-cell"><label>تاريخ بداية العمل</label><input type="date" id="l-start" required></div>
<div id="l-end-cell"><label>تاريخ نهاية العمل</label><input type="date" id="l-end" required></div>
<div class="durcell" data-p="l-" style="display:none"><label>مدة الخدمة — سنوات</label><input type="number" id="l-dur-y" min="0" max="60" step="1" value="0"></div>
<div class="durcell" data-p="l-" style="display:none"><label>مدة الخدمة — شهور</label><input type="number" id="l-dur-m" min="0" max="11" step="1" value="0"></div>
<div class="durcell" data-p="l-" style="display:none"><label>مدة الخدمة — أيام</label><input type="number" id="l-dur-d" min="0" max="364" step="1" value="0"></div>
<div><label>أيام إجازة استُعملت فعلاً خلال الخدمة (يوم)</label><input type="number" id="l-used" min="0" step="any" value="0"></div>
</div>
<button class="calc" type="submit">احسب رصيد إجازاتي</button>
<div class="result" id="l-result"></div>
</form>""" + review_note()

def leave_script(eos_src, leave_src):
    shim = "var eos = { serviceDuration: serviceDuration };"
    leave_src = leave_src.replace("var eos = require('./eos.js');", shim)
    return f"""<script>
{eos_src}
{leave_src}
function runLeave(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var dates = mqGetDates('l-');
    var r = calculateLeave({{
      wage: {{ basic: +v('l-w-basic').value || 0, housing: +v('l-w-housing').value || 0,
              transport: +v('l-w-transport').value || 0, other: +v('l-w-other').value || 0 }},
      startDate: dates.startDate, endDate: dates.endDate,
      usedDays: +v('l-used').value || 0
    }});
    var dur = dates.entered || r.duration;
    var box = v('l-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت رصيد إجازاتي في موقع مستحقاتي: ' + r.remainingDays + ' يوماً بقيمة ' + r.cashValue.toLocaleString('en-US') + ' ر.س — ' + location.href;
    box.innerHTML = '<p>مدة الخدمة: ' + dur.years + ' سنة و' + dur.months + ' شهر و' + dur.days +
      ' يوم · الأجر الفعلي: ' + r.actualWage.toLocaleString('en-US') + ' ر.س</p>' +
      '<table>' +
      '<tr><td>الرصيد المستحق عن كامل المدة (21 يوماً ثم 30 بعد خمس سنوات)</td><td>' + r.accruedDays + ' يوم</td></tr>' +
      '<tr><td>المستعمل فعلاً</td><td>' + r.usedDays + ' يوم</td></tr>' +
      '<tr><td>الرصيد المتبقي</td><td>' + r.remainingDays + ' يوم</td></tr>' +
      '<tr><td>أجر اليوم الواحد (الأجر الفعلي ÷ 30)</td><td>' + r.dailyWage.toLocaleString('en-US') + ' ر.س</td></tr>' +
      '</table>' +
      (r.excessUsedDays > 0 ? '<p><span class="flag">تنبيه: المستعمل أكبر من المستحق عن المدة بمقدار ' + r.excessUsedDays + ' يوم — راجع سجل إجازاتك، فقد تكون أياماً من رصيد سابق أو إجازات بدون أجر.</span></p>' : '') +
      '<p class="total">القيمة النقدية للرصيد المتبقي: ' + r.cashValue.toLocaleString('en-US') + ' ر.س</p>' +
      '<p class="small">الاستحقاق بالمادة 109 وأجرة الرصيد عند ترك العمل بالمادة 111 — إصدار الخوارزمية ' + r.engineVersion + '.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات: التاريخ والأجر مطلوبان بصورة صحيحة.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- notice period
def notice_form():
    return """<form onsubmit="return runNotice(event)">
<div class="grid">
<div><label>من الذي ينهي العقد؟</label><select id="np-who">
<option value="employer">صاحب العمل</option>
<option value="worker">العامل</option>
</select></div>
<div><label>نوع العقد</label><select id="np-ctype">
<option value="indefinite">غير محدد المدة</option>
<option value="fixed">محدد المدة</option>
</select></div>
<div><label>هل يُدفع الأجر شهرياً؟</label><select id="np-paid">
<option value="yes">نعم — أجر شهري</option>
<option value="no">لا — أجر غير شهري</option>
</select></div>
<div><label>تاريخ تقديم الإشعار</label><input type="date" id="np-date" required></div>
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="np-w-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="np-w-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="np-w-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="np-w-other" min="0" step="any" value="0"></div>
<div><label>أيام من المهلة لن تُراعى (لحساب تعويض المادة 76)</label><input type="number" id="np-unobserved" min="0" step="1" value="0"></div>
</div>
<button class="calc" type="submit">احسب فترة الإشعار</button>
<div class="result" id="np-result"></div>
</form>""" + review_note()

def notice_script(src):
    return f"""<script>
{src}
function runNotice(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var r = calculateNotice({{
      who: v('np-who').value, contractType: v('np-ctype').value,
      paidMonthly: v('np-paid').value === 'yes',
      noticeDate: v('np-date').value,
      wage: {{ basic: +v('np-w-basic').value || 0, housing: +v('np-w-housing').value || 0,
              transport: +v('np-w-transport').value || 0, other: +v('np-w-other').value || 0 }},
      daysNotObserved: +v('np-unobserved').value || 0
    }});
    var box = v('np-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت فترة إشعاري في موقع مستحقاتي: المهلة ' + r.noticeDays + ' يوماً وآخر يوم عمل ' + r.lastWorkingDay + ' — ' + location.href;
    box.innerHTML = '<table>' +
      '<tr><td>مهلة الإشعار النظامية (المادة 75)</td><td>' + r.noticeDays + ' يوماً</td></tr>' +
      '<tr><td>آخر يوم عمل (بانتهاء المهلة من تاريخ الإشعار)</td><td>' + r.lastWorkingDay + '</td></tr>' +
      '<tr><td>أجر اليوم (الأجر الفعلي ÷ 30)</td><td>' + r.dailyWage.toLocaleString('en-US') + ' ر.س</td></tr>' +
      (r.daysNotObserved > 0 ? '<tr><td>تعويض الأيام غير المراعاة (المادة 76)</td><td>' + r.noticeCompensation.toLocaleString('en-US') + ' ر.س عن ' + r.daysNotObserved + ' يوم</td></tr>' : '') +
      '</table>' +
      (r.fixedTermNote ? '<p><span class="flag">تنبيه: مهلة الإشعار من خصائص العقد غير محدد المدة؛ إنهاء العقد محدد المدة قبل نهايته يخضع لتعويض المادة 77 لا لمهلة الإشعار.</span></p>' : '') +
      '<p class="small">الإشعار بالمادة 75 بصيغتها المعدلة بالمرسوم م/44 (2025): صاحب العمل 60 يوماً للأجر الشهري و30 لغيره، والعامل 30 يوماً دائماً — إصدار الخوارزمية ' + r.engineVersion + '.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- daily wage
def dailywage_form():
    return """<form onsubmit="return runDailyWage(event)">
<div class="grid">
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="dw-w-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="dw-w-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="dw-w-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="dw-w-other" min="0" step="any" value="0"></div>
<div><label>أيام الغياب بدون إذن أو عذر مقبول (يوم)</label><input type="number" id="dw-absence" min="0" step="any" value="0"></div>
<div><label>ساعات التأخير (ساعة)</label><input type="number" id="dw-late" min="0" step="any" value="0"></div>
</div>
<button class="calc" type="submit">احسب أجر اليوم والخصم</button>
<div class="result" id="dw-result"></div>
</form>""" + review_note()

def dailywage_script(src):
    return f"""<script>
{src}
function runDailyWage(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var r = calculateDailyWage({{
      wage: {{ basic: +v('dw-w-basic').value || 0, housing: +v('dw-w-housing').value || 0,
              transport: +v('dw-w-transport').value || 0, other: +v('dw-w-other').value || 0 }},
      absenceDays: +v('dw-absence').value || 0,
      lateHours: +v('dw-late').value || 0
    }});
    var box = v('dw-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت أجر يومي في موقع مستحقاتي: أجر اليوم ' + r.dailyWage.toLocaleString('en-US') + ' ر.س وأجر الساعة ' + r.hourlyWage.toLocaleString('en-US') + ' ر.س — ' + location.href;
    box.innerHTML = '<table>' +
      '<tr><td>الأجر الفعلي الشهري</td><td>' + r.actualWage.toLocaleString('en-US') + ' ر.س</td></tr>' +
      '<tr><td>أجر اليوم (الفعلي ÷ 30)</td><td>' + r.dailyWage.toLocaleString('en-US') + ' ر.س</td></tr>' +
      '<tr><td>أجر الساعة (الفعلي ÷ 240)</td><td>' + r.hourlyWage.toLocaleString('en-US') + ' ر.س</td></tr>' +
      '<tr><td>خصم الغياب</td><td>' + r.absenceDeduction.toLocaleString('en-US') + ' ر.س</td></tr>' +
      '<tr><td>خصم التأخير</td><td>' + r.latenessDeduction.toLocaleString('en-US') + ' ر.س</td></tr>' +
      '</table>' +
      '<p class="total">إجمالي الخصم: ' + r.totalDeductions.toLocaleString('en-US') + ' ر.س</p>' +
      '<p class="small">الخصم مقابل زمن لم يُعمل فعلاً؛ الجزاءات التأديبية الأخرى لها ضوابطها في لائحة تنظيم العمل والمادة 66 وما بعدها — إصدار الخوارزمية ' + r.engineVersion + '.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- service length
def service_form():
    return """<form onsubmit="return runService(event)">
<div class="grid">
<div><label>تاريخ بداية العمل</label><input type="date" id="sl-start" required></div>
<div><label>تاريخ نهاية العمل (أو تاريخ اليوم)</label><input type="date" id="sl-end" required></div>
</div>
<button class="calc" type="submit">احسب مدة الخدمة</button>
<div class="result" id="sl-result"></div>
</form>""" + review_note()

def service_script(eos_src):
    return f"""<script>
{eos_src}
// ==== CORE START ====
var SL_FMT = new Intl.DateTimeFormat('en-SA-u-ca-islamic', {{ timeZone: 'UTC', day: 'numeric', month: 'numeric', year: 'numeric' }});
function slHijriParts(d) {{
  var p = {{}};
  SL_FMT.formatToParts(d).forEach(function (x) {{ p[x.type] = parseInt(x.value, 10); }});
  return p;
}}
function serviceLength(startISO, endISO) {{
  var greg = serviceDuration(startISO, endISO);
  var s = new Date(startISO + 'T12:00:00Z'), e = new Date(endISO + 'T12:00:00Z');
  var hs = slHijriParts(s), he = slHijriParts(e);
  var years = he.year - hs.year, months = he.month - hs.month, days = he.day - hs.day;
  if (days < 0) {{
    months -= 1;
    // Length of the Hijri month before the end month: the day before the
    // first day of the end month carries the last day number of the
    // previous month.
    var firstOfEndMonth = new Date(e.getTime() - (he.day - 1) * 86400000);
    var prevDay = new Date(firstOfEndMonth.getTime() - 86400000);
    days += slHijriParts(prevDay).day;
  }}
  if (months < 0) {{ years -= 1; months += 12; }}
  return {{ gregorian: greg, hijriStart: hs, hijriEnd: he,
           hijri: {{ years: years, months: months, days: days }} }};
}}
// ==== CORE END ====
var SL_FMT_AR = new Intl.DateTimeFormat('ar-SA-u-ca-islamic', {{ timeZone: 'UTC', day: 'numeric', month: 'long', year: 'numeric' }});
function runService(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var sISO = v('sl-start').value, eISO = v('sl-end').value;
    var r = serviceLength(sISO, eISO);
    var totalDays = Math.round((new Date(eISO + 'T00:00:00Z') - new Date(sISO + 'T00:00:00Z')) / 86400000);
    var box = v('sl-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت مدة خدمتي في موقع مستحقاتي: ' + r.gregorian.years + ' سنة و' + r.gregorian.months + ' شهر و' + r.gregorian.days + ' يوم — ' + location.href;
    box.innerHTML = '<table>' +
      '<tr><td>مدة الخدمة ميلادياً</td><td>' + r.gregorian.years + ' سنة و' + r.gregorian.months + ' شهر و' + r.gregorian.days + ' يوم (' + totalDays + ' يوماً إجمالاً)</td></tr>' +
      '<tr><td>تاريخ البداية هجرياً (أم القرى)</td><td>' + SL_FMT_AR.format(new Date(sISO + 'T12:00:00Z')) + '</td></tr>' +
      '<tr><td>تاريخ النهاية هجرياً (أم القرى)</td><td>' + SL_FMT_AR.format(new Date(eISO + 'T12:00:00Z')) + '</td></tr>' +
      '<tr><td>مدة الخدمة هجرياً</td><td>' + r.hijri.years + ' سنة و' + r.hijri.months + ' شهر و' + r.hijri.days + ' يوم</td></tr>' +
      '</table>' +
      '<p class="small">المدة الميلادية هي المعتمدة في حسابات مستحقاتي كلها (أجزاء السنة: الشهور ÷ 12 والأيام ÷ 360)، والهجرية للاسترشاد وتوثيق التواريخ.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من التاريخين وترتيبهما.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- final settlement
def final_form():
    return """<p>أدخل بيانات حالتك أولاً، ثم بنود المخالصة الإضافية، وستخرج لك مخالصة واحدة مفصلة بنداً ببنداً بإجمالي واحد.</p>
""" + eos_form("f-", standalone=False) + """
<form onsubmit="return runFinal(event)" style="margin-top:26px">
<h3>بنود إضافية في المخالصة</h3>
<div class="grid">
<div><label>أيام مهلة الإشعار التي لم يلتزم بها صاحب العمل (يوم)</label><input type="number" id="fs-notice-days" min="0" step="1" value="0"></div>
<div><label>رواتب ومتأخرات مستحقة لم تُصرف (ر.س)</label><input type="number" id="fs-arrears" min="0" step="any" value="0"></div>
</div>
<p class="small">رصيد الإجازات غير المستعمل يُدخَل في نموذج الحالة بالأعلى فيُحسب بأجره في المخالصة. وإن تركت أيام الإشعار صفراً وعلّمت خيار «لم يلتزم بمهلة الإشعار» في النموذج، حُسب تعويض المهلة كاملة بالمادتين 75 و76.</p>
<button class="calc" type="submit">احسب المخالصة النهائية</button>
</form>
<div class="result" id="fs-result">""" + result_placeholder() + """</div>
""" + review_note()

def final_script(eos_src, notice_src):
    return f"""<script>
{eos_src}
{notice_src}
var _enteredDur = null;
function eosInput(p) {{
  function v(id) {{ return document.getElementById(p + id); }}
  var dates = mqGetDates(p);
  _enteredDur = dates.entered;
  return {{
    workerType: 'regular',
    wage: {{ basic: +v('w-basic').value || 0, housing: +v('w-housing').value || 0,
            transport: +v('w-transport').value || 0, other: +v('w-other').value || 0 }},
    startDate: dates.startDate, endDate: dates.endDate,
    reason: v('reason').value, contractType: v('ctype').value,
    remainingMonths: +v('remain').value || 0,
    unlawfulTermination: v('unlawful').checked,
    noticeNotObserved: v('nonotice').checked,
    paidMonthly: true,
    unusedLeaveDays: +v('leave').value || 0
  }};
}}
var FS_LABELS = {{
  eos_award: 'مكافأة نهاية الخدمة',
  leave_balance: 'أجر رصيد الإجازات غير المستعملة',
  notice_compensation: 'تعويض مهلة الإشعار',
  art77_compensation: 'تعويض الإنهاء غير المشروع',
  arrears: 'رواتب ومتأخرات مستحقة'
}};
// ==== CORE START ====
function fsRound2(n) {{ return Math.round((n + Number.EPSILON) * 100) / 100; }}
// Final Settlement: every item from its own engine — the End-of-Service
// Award and its items from the EOS engine, the daily notice compensation
// from the notice engine (Articles 75-76), and arrears as entered.
// No duplicated formulas here.
function finalSettlement(eosIn, extras) {{
  var inp = {{}};
  Object.keys(eosIn).forEach(function (k) {{ inp[k] = eosIn[k]; }});
  inp.unusedLeaveDays = extras.leaveDays || 0;
  var useEngineNotice = !(extras.noticeDays > 0) && !!eosIn.noticeNotObserved;
  inp.noticeNotObserved = useEngineNotice;
  var r = calculateEOS(inp);
  var lines = r.lines.slice();
  if (extras.noticeDays > 0) {{
    var n = calculateNotice({{ who: 'employer', contractType: eosIn.contractType,
      paidMonthly: eosIn.paidMonthly !== false, noticeDate: eosIn.endDate,
      wage: eosIn.wage, daysNotObserved: extras.noticeDays }});
    lines.push({{ key: 'notice_compensation', amount: n.noticeCompensation, article: '75-76' }});
  }}
  if (extras.arrears > 0) lines.push({{ key: 'arrears', amount: fsRound2(extras.arrears), article: '' }});
  var ORDER = {{ eos_award: 1, leave_balance: 2, notice_compensation: 3, art77_compensation: 4, arrears: 5 }};
  lines.sort(function (a, b) {{ return (ORDER[a.key] || 9) - (ORDER[b.key] || 9); }});
  var total = lines.reduce(function (s, l) {{ return s + l.amount; }}, 0);
  return {{ lines: lines, total: fsRound2(total), eosResult: r }};
}}
// ==== CORE END ====
function runFinal(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var inp = eosInput('f-');
    var r = finalSettlement(inp, {{
      leaveDays: inp.unusedLeaveDays,
      noticeDays: +v('fs-notice-days').value || 0,
      arrears: +v('fs-arrears').value || 0
    }});
    var dur = _enteredDur || r.eosResult.duration;
    var rows = r.lines.map(function (l) {{
      var art = l.article && l.article !== 'domestic_reg' ? ' <span class="small">(المادة ' + String(l.article).replace('-', ' و') + ')</span>' : '';
      return '<tr><td>' + FS_LABELS[l.key] + art + '</td><td>' + l.amount.toLocaleString('en-US') + ' ر.س</td></tr>';
    }}).join('');
    var box = v('fs-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت مخالصتي النهائية في موقع مستحقاتي: الإجمالي المستحق ' + r.total.toLocaleString('en-US') + ' ر.س — ' + location.href;
    box.innerHTML = '<div class="rband">إجمالي المخالصة النهائية<span class="ramt">' + r.total.toLocaleString('en-US') + ' ر.س</span></div>' +
      '<p>مدة الخدمة: ' + dur.years + ' سنة و' + dur.months + ' شهر و' + dur.days +
      ' يوم · الأجر الفعلي: ' + r.eosResult.actualWage.toLocaleString('en-US') + ' ر.س</p>' +
      '<table>' + rows + '</table>' +
      '<p class="small">مخالصة تقديرية ببنود نظام العمل — التوقيع على مخالصة نهائية يبرئ الذمة، فلا توقّع قبل التحقق من كل بند، والفصل في النزاع للمحكمة العمالية.</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات: التاريخ والأجر مطلوبان بصورة صحيحة.'); }}
  return false;
}}
</script>"""

# ---------------------------------------------------------- retirement countdown
def countdown_card():
    return """<div class="calc-card" style="margin-top:22px"><h2>عدّاد الشهور المتبقية للاستحقاق</h2>
<p class="small">كم بقي لك على استحقاق المعاش؟ أدخل عمرك ومدة اشتراكك الحالية وسترى أقرب طريق للاستحقاق وتقدمك نحوه.</p>
<form onsubmit="return runCountdown(event)">
<div class="grid">
<div><label>فئة المشترك</label><select id="cd-branch">
<option value="old">مشترك قبل 3 يوليو 2024 (النظام السابق)</option>
<option value="old_modified">مشترك قديم ضمن الفئة الانتقالية المعدَّلة</option>
<option value="new">النظام الجديد (م/273)</option></select></div>
<div><label>تاريخ الميلاد (ميلادي) — أو اتركه وأدخل العمر</label><input type="date" id="cd-birth"></div>
<div><label>العمر الحالي بالسنوات (إن لم تُدخل تاريخ الميلاد)</label><input type="number" id="cd-age" min="15" max="80" placeholder="مثال: 45"></div>
<div><label>أشهر الاشتراك المنجزة حتى اليوم</label><input type="number" id="cd-months" min="0" step="1" value="120"></div>
</div>
<h3>للفئة الانتقالية المعدَّلة فقط (من جدولي التدرج في النظام)</h3>
<div class="grid">
<div><label>السن النظامية المتدرجة (58–65)</label><input type="number" id="cd-statutory" min="58" max="65" placeholder="اختياري"></div>
<div><label>أشهر التقاعد المبكر المتدرجة (300–360)</label><input type="number" id="cd-early" min="300" max="360" placeholder="اختياري"></div>
</div>
<button class="calc" type="submit">احسب المتبقي</button>
<div class="result" id="cd-result"></div>
</form>""" + review_note() + """</div>"""

def countdown_script():
    return """<script>
// ==== CORE START ====
// Mirrors the eligibility rules in pension.js (engine 0.1.0):
// old: normal = age 60 + 120 months; early = 300 months.
// old_modified: same amounts; statutory age (58-65) and early months (300-360)
//   come from the M/273 graduation tables — passed in, never invented here.
// new: normal = age 65 + 180 months; early = 360 months and age 55+.
function retirementCountdown(branch, ageMonthsTotal, haveMonths, statutoryAge, earlyMonths) {
  function path(kind, label, needMonths, needAgeMonths, pending) {
    if (pending) return { kind: kind, label: label, pending: true, remaining: null, pct: 0 };
    var rem = Math.max(needMonths - haveMonths, needAgeMonths - ageMonthsTotal, 0);
    return { kind: kind, label: label, pending: false, remaining: rem,
             pct: needMonths > 0 ? Math.min(100, Math.round(haveMonths / needMonths * 1000) / 10) : 100 };
  }
  var paths = [], partial = false, pending = false;
  if (branch === 'old') {
    paths.push(path('normal', 'التقاعد النظامي: سن 60 واشتراك 120 شهراً', 120, 60 * 12, false));
    paths.push(path('early', 'التقاعد المبكر: اشتراك 300 شهر', 300, 0, false));
  } else if (branch === 'old_modified') {
    var pN = statutoryAge == null, pE = earlyMonths == null;
    pending = pN || pE;
    paths.push(path('normal', 'التقاعد النظامي: السن المتدرجة واشتراك 120 شهراً', 120, (statutoryAge || 0) * 12, pN));
    paths.push(path('early', 'التقاعد المبكر: أشهر التدرج الانتقالية', earlyMonths || 0, 0, pE));
  } else if (branch === 'new') {
    partial = true;
    paths.push(path('normal', 'التقاعد النظامي: سن 65 واشتراك 180 شهراً', 180, 65 * 12, false));
    paths.push(path('early', 'التقاعد المبكر: اشتراك 360 شهراً وسن 55 فأكثر (مع خصم)', 360, 55 * 12, false));
  } else { throw new Error('unknown branch'); }
  var best = null;
  paths.forEach(function (p) { if (!p.pending && (best === null || p.remaining < best.remaining)) best = p; });
  return { paths: paths, best: best, partial: partial, pending: pending };
}
// ==== CORE END ====
function runCountdown(ev) {
  ev.preventDefault();
  function v(id) { return document.getElementById(id); }
  function num(id) { var x = v(id).value; return x === '' ? null : +x; }
  try {
    var ageMonths = null;
    if (v('cd-birth').value) {
      var b = new Date(v('cd-birth').value + 'T00:00:00'), now = new Date();
      ageMonths = (now.getFullYear() - b.getFullYear()) * 12 + (now.getMonth() - b.getMonth());
      if (now.getDate() < b.getDate()) ageMonths -= 1;
    } else if (num('cd-age') != null) {
      ageMonths = num('cd-age') * 12;
    }
    if (ageMonths == null || ageMonths < 0) { alert('أدخل تاريخ الميلاد أو العمر الحالي.'); return false; }
    var r = retirementCountdown(v('cd-branch').value, ageMonths, +v('cd-months').value || 0,
      num('cd-statutory'), num('cd-early'));
    var h = '';
    r.paths.forEach(function (p) {
      if (p.pending) {
        h += '<p>' + p.label + ': <span class="flag">يلزم إدخال قيمة جدول التدرج الانتقالي لحساب هذا الطريق</span></p>';
        return;
      }
      h += '<p><strong>' + p.label + '</strong></p>' +
        '<div class="progress"><div style="width:' + p.pct + '%"></div></div>' +
        (p.remaining === 0
          ? '<p class="ok">مستوفٍ لشروط هذا الطريق الآن بهذه المدخلات</p>'
          : '<p>بقي <strong>' + p.remaining + ' شهراً</strong> على استيفاء هذا الطريق (تقدم الاشتراك: ' + p.pct + '%)</p>');
    });
    if (r.best && r.paths.length > 1) {
      h += '<p class="verdict">أقرب طريق لاستحقاقك: ' + (r.best.remaining === 0 ? 'متاح الآن' :
        'بعد ' + r.best.remaining + ' شهراً') + ' — ' + r.best.label + '</p>';
    }
    if (r.partial) h += '<p><span class="flag">شروط فرع النظام الجديد قيد التثبيت النهائي من نصوص النظام — العدّاد للاسترشاد</span></p>';
    if (r.pending) h += '<p><span class="flag">جدولا التدرج الانتقالي لم يُدخلا — أدخلهما من بيانات نظام م/273 لحسم الطريق الناقص</span></p>';
    h += '<p class="small">العدّاد يفترض استمرار اشتراكك دون انقطاع من اليوم؛ الانقطاعات تؤخر الاستحقاق. الاستحقاق النهائي تقرره المؤسسة العامة للتأمينات الاجتماعية.</p>';
    var box = v('cd-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت الشهور المتبقية لاستحقاق معاشي في موقع مستحقاتي — ' + location.href;
    box.innerHTML = h + resultActs();
  } catch (e) { alert('تحقق من المدخلات.'); }
  return false;
}
</script>"""

# ---- pages ----
EMITTED = []  # (rel, title, body, schema) of every Arabic page, for the i18n pass

# Arabic title overrides from Search Console queries with impressions but
# no clicks (checked 2026-12-08). Arabic only: EMITTED keeps the original
# title below, so English/Urdu/Bengali titles remain unchanged.
AR_TITLE_OVERRIDES = {
    "index.html": "الحاسبة العمالية — احسب مستحقاتك في السعودية",
    "calculators/service-length/index.html": "حساب سنوات الخدمة باليوم والشهر والسنة",
    "calculators/retirement/index.html": "طريقة حساب معاش التقاعد",
}

def write_page(rel, title, body, schema="", lang="ar"):
    out_rel = rel if lang == "ar" else os.path.join(lang, rel)
    path = os.path.join(OUT, out_rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    _title = AR_TITLE_OVERRIDES.get(rel, title) if lang == "ar" else title
    with open(path, "w", encoding="utf-8") as f:
        f.write(page(_title, body, schema, lang, rel))
    if lang == "ar":
        EMITTED.append((rel, title, body, schema))
    print("built:", out_rel)

def _ico(paths):
    return (f'<div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{paths}</svg></div>')

CALC_CARDS = f"""
<div class="cards">
<a class="card" href="/calculators/end-of-service/">{_ico('<path d="M6 2.5h8L19 7.5v14H6z"/><path d="M13.5 2.5V8H19"/><path d="M9 15.3l2.2 2.2 4.3-4.5"/>')}<h3>نهاية الخدمة</h3><p>الحساب الكامل بالمادة 84 ونسب الاستقالة 85 وحالات 87 وتعويض 77 ومهلة الإشعار ورصيد الإجازات.</p></a>
<a class="card" href="/calculators/retirement/">{_ico('<path d="M12 3a9 9 0 0 1 9 9H3a9 9 0 0 1 9-9z"/><path d="M12 12v6a2.5 2.5 0 0 0 5 0"/>')}<h3>التقاعد</h3><p>معاش التأمينات بالنظامين القديم والجديد والفئة الانتقالية، بحدوده الدنيا وشروطه.</p></a>
<a class="card" href="/calculators/iqama/">{_ico('<rect x="2.5" y="5" width="19" height="14" rx="2"/><circle cx="8.5" cy="11" r="2"/><path d="M5.8 16.5c.6-1.4 1.5-2 2.7-2s2.1.6 2.7 2"/><path d="M15 9.5h4M15 13h4"/>')}<h3>الإقامة والمرافقون</h3><p>الفاتورة كاملة ببنودها: رسوم ومرافقون ومقابل مالي وتأشيرات وغرامات.</p></a>
<a class="card" href="/calculators/settlement-review/">{_ico('<rect x="5" y="4.5" width="14" height="17" rx="2"/><path d="M9.5 4.5a2.5 2.5 0 0 1 5 0"/><path d="M9 14.8l2.2 2.2 4.3-4.5"/>')}<h3>راجع تسويتك</h3><p>أدخل أرقام تسوية صاحب العمل وقارنها بالحساب النظامي بنداً ببند مع تشخيص الفروق.</p></a>
<a class="card" href="/calculators/net-salary/">{_ico('<rect x="2.5" y="6" width="19" height="13" rx="2.5"/><path d="M2.5 10h19"/><circle cx="17" cy="14.5" r="1.2"/>')}<h3>صافي الراتب</h3><p>من الإجمالي إلى الصافي بعد استقطاعات التأمينات، وتكلفة صاحب العمل الكاملة.</p></a>
<a class="card" href="/calculators/overtime/">{_ico('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>')}<h3>العمل الإضافي</h3><p>أجر ساعات العمل الإضافي بالمادة 107: أجر الساعة وزيادة 50%، لأيام العمل وأيام الراحة.</p></a>
<a class="card" href="/calculators/date-converter/">{_ico('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8.5 16.5h7"/>')}<h3>محول التاريخ</h3><p>حوّل بين الهجري (أم القرى) والميلادي في الاتجاهين بدقة يوم واحد.</p></a>
<a class="card" href="/calculators/iqama/#reminder">{_ico('<path d="M18 9a6 6 0 1 0-12 0c0 5.5-2.5 7-2.5 7h17S18 14.5 18 9"/><path d="M10 20a2.2 2.2 0 0 0 4 0"/>')}<h3>منبّه الصلاحية</h3><p>نزّل تذكيراً لتقويمك قبل انتهاء إقامتك بـ30 يوماً وبـ7 أيام.</p></a>
<a class="card" href="/calculators/offer-compare/">{_ico('<path d="M4 8h12.5l-3-3"/><path d="M20 16H7.5l3 3"/>')}<h3>مقارنة عرضَي عمل</h3><p>قارن بين عرضين في الصافي الشهري واستحقاق نهاية الخدمة المتراكم وتكلفة صاحب العمل، وحكم واضح بالأرقام.</p></a>
<a class="card" href="/calculators/family-plan/">{_ico('<circle cx="9" cy="9" r="3"/><path d="M3.5 20c.7-3 2.8-4.5 5.5-4.5s4.8 1.5 5.5 4.5"/><circle cx="17" cy="10" r="2.4"/><path d="M15.6 15.7c2.2.3 3.9 1.7 4.5 4.3"/>')}<h3>مخطط تكلفة الأسرة</h3><p>إقامتك ومرافقوك سنة بسنة حتى عشر سنوات: إجمالي كل سنة والتراكمي، لتخطط ميزانية أسرتك من اليوم.</p></a>
<a class="card" href="/calculators/wage-check/">{_ico('<circle cx="11" cy="11" r="7"/><path d="M20.5 20.5L16.7 16.7"/><path d="M8.4 11.2l1.9 1.9 3.3-3.5"/>')}<h3>فاحص الأجر المسجل</h3><p>هل سجّلك صاحب العمل في التأمينات بأجر أقل من أجرك الفعلي؟ اعرف فرق الاشتراكات وأثره التقديري على معاشك.</p></a>
<a class="card" href="/calculators/final-settlement/">{_ico('<path d="M6 2.5h8L19 7.5v14H6z"/><path d="M13.5 2.5V8H19"/><path d="M9 12h6M9 15.5h6"/><path d="M9.5 19.5l1.8 1.8 3.4-3.6"/>')}<h3>المخالصة النهائية</h3><p>مخالصة واحدة شاملة: المكافأة ورصيد الإجازات وتعويض الإشعار وتعويض الإنهاء غير المشروع والمتأخرات — بإجمالي واحد مفصل.</p></a>
<a class="card" href="/calculators/leave-balance/">{_ico('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8.2 17.2l2.4 2.4 4.6-4.8"/>')}<h3>رصيد الإجازات</h3><p>رصيدك المستحق بالمادتين 109 و111: 21 يوماً سنوياً ثم 30 بعد خمس سنوات، ناقص المستعمل، وقيمته النقدية بأجرك الفعلي.</p></a>
<a class="card" href="/calculators/notice-period/">{_ico('<path d="M18 9a6 6 0 1 0-12 0c0 5.5-2.5 7-2.5 7h17S18 14.5 18 9"/><path d="M12 6.5v3l2 1.5"/>')}<h3>فترة الإشعار</h3><p>مهلة الإشعار بالمادة 75 المعدلة وآخر يوم عمل وتعويض الأيام غير المراعاة بالمادة 76 — لصاحب العمل والعامل.</p></a>
<a class="card" href="/calculators/daily-wage/">{_ico('<rect x="2.5" y="6" width="19" height="13" rx="2.5"/><path d="M2.5 10h19"/><path d="M6 15.2h4"/>')}<h3>أجر اليوم والساعة</h3><p>أجر يومك وساعتك من أجرك الفعلي، وخصم الغياب والتأخير محسوباً أمامك بنداً بنداً.</p></a>
<a class="card" href="/calculators/service-length/">{_ico('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/><path d="M12 2.8v2M12 19.2v2M2.8 12h2M19.2 12h2"/>')}<h3>مدة الخدمة</h3><p>مدة خدمتك بالسنوات والشهور والأيام ميلادياً وهجرياً (أم القرى) مع تاريخَي البداية والنهاية بالتقويمين.</p></a>
</div>"""

FAQ_ITEMS = [
    ("كيف أحسب مكافأة نهاية الخدمة في السعودية؟",
     "تُحسب على أساس أجرك الفعلي الأخير وفق المادة 84: نصف أجر شهر عن كل سنة من السنوات الخمس الأولى، وأجر شهر كامل عن كل سنة مما زاد، وتُستحق بنسبة أجزاء السنة. أدخل راتبك ومدة خدمتك وستحصل على الرقم بنداً ببند.",
     "/calculators/end-of-service/", "احسب مكافأتك الآن"),
    ("كم مكافأة نهاية الخدمة عند الاستقالة؟",
     "تُطبق على الاستقالة نسب المادة 85 أيّاً كان نوع العقد — محدد المدة أو غير محدد المدة — وهو المعيار الذي تتبعه حاسبة وزارة الموارد البشرية: لا مكافأة قبل إكمال سنتين، ثم الثلث من سنتين إلى خمس سنوات، والثلثان من خمس إلى عشر سنوات، والمكافأة كاملة عند عشر سنوات فأكثر. وتوجد حالات تُصرف فيها كاملة رغم الاستقالة بنص المادة 87.",
     "/calculators/end-of-service/", "جرّب الحاسبة بنسب الاستقالة"),
    ("كيف أحسب صافي راتبي بعد خصم التأمينات؟",
     "يُستقطع من الموظف السعودي 9.75% (معاشات 9% وساند 0.75%)، وترتفع نسبة المعاشات تدريجياً في النظام الجديد حتى 11% بحلول يوليو 2028، أما غير السعودي فلا استقطاع عليه. الصافي هو الإجمالي بعد خصم الاستقطاع وأي خصومات أخرى.",
     "/calculators/net-salary/", "احسب صافي راتبك"),
    ("كم رسوم تجديد الإقامة والمرافقين؟",
     "المقابل المالي على المرافقين والتابعين 400 ر.س شهرياً عن كل مرافق، يُستحصل مقدماً عن كامل مدة الإقامة، وتُضاف إليه رسوم الإقامة والمقابل المالي على العامل نفسه بحسب نسبة السعوديين في المنشأة. الفاتورة الكاملة ببنودها تظهر في الحاسبة.",
     "/calculators/iqama/", "احسب فاتورة إقامتك"),
    ("متى أستحق معاش التقاعد وكيف يُحسب؟",
     "يختلف الاستحقاق والحساب بين نظام التأمينات القديم والجديد والفئة الانتقالية: أركان الحساب هي سن التقاعد ومدة الاشتراك ومتوسط الأجر الخاضع، وللمعاش حدود دنيا وقصوى. حدّد نظامك ومدتك وراتبك وسترى التقدير بشروطه.",
     "/calculators/retirement/", "قدّر معاشك"),
    ("كيف يُحسب أجر العمل الإضافي؟",
     "وفق المادة 107 بصيغتها المعدلة بالمرسوم م/44: أجر ساعة العمل الإضافي يساوي أجر الساعة الفعلي (أجرك الفعلي كاملاً مقسوماً على 240) مضافاً إليه 50% من أجر ساعة الأجر الأساسي — فإذا لم تكن لديك بدلات، كان أجر الساعة الإضافية أجر ساعتك مرة ونصفاً تماماً.",
     "/calculators/overtime/", "احسب أجر إضافتك"),
    ("كيف أتأكد أن تسوية نهاية خدمتي من صاحب العمل صحيحة؟",
     "قارن كل بند في التسوية (المكافأة، رصيد الإجازات، مهلة الإشعار، أي تعويض) بالحساب النظامي على نفس الأجر والمدة؛ كل فرق إما له سبب نظامي موثق أو هو خطأ يستحق المراجعة. أداة «راجع تسويتك» تقارن لك بنداً ببند وتشخّص الفروق.",
     "/calculators/settlement-review/", "راجع تسويتك بنداً ببند"),
    ("ما الفرق بين نظام التأمينات القديم والجديد؟",
     "يختلف النظامان في سن التقاعد، ومدد الاشتراك اللازمة، ونسب الاشتراك المتدرجة، وطريقة حساب المعاش، وتوجد فئة انتقالية تجمع قواعد من النظامين بحسب تاريخ الالتحاق ومدة الاشتراك.",
     "/guides/gosi-two-systems/", "اقرأ شرح النظامين"),
]

def build():
    eos_src = read_engine("eos.js")
    net_src = read_engine("net-salary.js")
    iqama_src = read_engine("iqama.js")
    pension_src = read_engine("pension.js")
    review_src = read_engine("settlement-review.js")
    overtime_src = read_engine("overtime.js")
    leave_src = read_engine("leave.js")
    notice_src = read_engine("notice.js")
    dailywage_src = read_engine("daily-wage.js")

    # ---- Homepage: hero IS the EOS calculator ----
    faq_html = ('<section class="block"><div class="wrap"><h2>الأسئلة الشائعة</h2>'
                + ''.join(f'<details class="faq"><summary>{q}</summary><p>{a} <a href="{u}">{lt}</a></p></details>'
                          for q, a, u, lt in FAQ_ITEMS)
                + '</div></section>')
    home_body = f"""
<div class="hero"><div class="wrap">
<h1>احسب <span class="gold">مستحقاتك</span> في السعودية</h1>
<p>{SITE['descriptor']}. مكافأة نهاية الخدمة والتقاعد ورسوم الإقامة ورواتب المهن — محسوبة بنظام العمل السعودي وبمصادر رسمية موثقة، كل رقم بمادته.</p>
<div class="trust"><span>{CALC_COUNT} حاسبة وأداة موثقة بالمادة والمصدر</span><span>أكثر من 30 مهنة بمنهجية معلنة</span><span>آخر مراجعة نظامية: {SITE['last_statutory_review']}</span><span>الحساب في متصفحك — لا نحفظ راتبك</span></div>
</div></div>
<section class="block" style="padding-bottom:0"><div class="wrap"><div class="stats">
<div class="stat"><span class="stat-n">{CALC_COUNT}</span><span class="stat-l">حاسبة وأداة موثقة بالمادة والمصدر</span></div>
<div class="stat"><span class="stat-n">مصادر رسمية موثقة</span><span class="stat-l">كل رقم مرتبط بنص مادته الرسمي</span></div>
<div class="stat"><span class="stat-n">بدون أي بيانات شخصية</span><span class="stat-l">الحساب كله في متصفحك — لا نحفظ راتباً ولا نطلب هوية</span></div>
<div class="stat"><span class="stat-n">محدّث بتعديلات 2025</span><span class="stat-l">يشمل تعديلات المرسوم م/44 على نظام العمل</span></div>
</div></div></section>
<section class="block"><div class="wrap"><h2>الأدوات</h2>{CALC_CARDS}</div></section>
{faq_html}"""
    home_schema = json.dumps([
        {"@context": "https://schema.org", "@type": "WebSite",
         "name": "مستحقاتي", "url": "https://mustahqaty.com/",
         "description": SITE['descriptor'], "inLanguage": "ar"},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a, u, lt in FAQ_ITEMS]},
    ], ensure_ascii=False)
    write_page("index.html", SITE["headline"], home_body, home_schema)

    # ---- Calculators index ----
    write_page(os.path.join("calculators", "index.html"), "الحاسبات",
               f"<div class=\"wrap\"><section class=\"block\"><h1>حاسبات مستحقاتي</h1>"
               f"<p>كل حاسبة مبنية على النص النظامي المنشور، ومعها شرح الحساب وحالاته الخاصة.</p>"
               f"{CALC_CARDS}</section></div>")

    # ---- EOS page: fixed 7-part template ----
    calc_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة نهاية الخدمة</h1>
<div class="calc-card split" style="margin-top:0">{eos_form('c-')}</div>
<h2>كيف حُسبت؟</h2>
<p>تُحسب المكافأة على أساس الأجر الفعلي الأخير (الأساسي وجميع البدلات الثابتة) وفق المادة 84: نصف أجر شهر عن كل سنة من السنوات الخمس الأولى، وأجر شهر كامل عن كل سنة مما زاد، وتُستحق بنسبتها عن أجزاء السنة. وعند استقالة العامل تُطبق نسب المادة 85 أيّاً كان نوع العقد — محدد المدة أو غير محدد المدة — وهو المعيار المتبع في حاسبة وزارة الموارد البشرية والتنمية الاجتماعية (لا شيء قبل سنتين، الثلث من سنتين إلى خمس سنوات، الثلثان بعد خمس سنوات حتى عشر، والكاملة عند عشر سنوات فأكثر). وتُستثنى حالات المادة 87 الثلاث فتُصرف كاملة، ولا مكافأة عند الفسخ بالمادة 80 أو في فترة التجربة.</p>
<h2>القاعدة باختصار — ومثال محلول</h2>
<p>القاعدة في سطر: نصف أجر شهر عن كل سنة من السنوات الخمس الأولى، وأجر شهر كامل عن كل سنة بعدها — وكل ذلك على أجرك الفعلي الأخير كاملاً ببدلاته الثابتة.</p>
<p>مثال: أجرك الفعلي 8,000 ر.س، وخدمتك 7 سنوات، وانتهت العلاقة من طرف صاحب العمل. الخطوة الأولى — السنوات الخمس الأولى: 5 × نصف شهر = 2.5 شهر × 8,000 = 20,000 ر.س. الخطوة الثانية — السنتان التاليتان: 2 × شهر كامل = شهران × 8,000 = 16,000 ر.س. فالمكافأة المستحقة = 20,000 + 16,000 = <strong>36,000 ر.س</strong>، قبل أي بنود إضافية كرصيد الإجازات أو تعويض الإشعار.</p>
<h2>الحالات الخاصة</h2>
<p>ترك العمل لسبب من المادة 81 يحتفظ بالمكافأة كاملة. الإنهاء غير المشروع يعوَّض بالمادة 77 (بحد أدنى أجر شهرين). عدم التزام صاحب العمل بمهلة الإشعار يعوَّض بالمادتين 75 و76. ورصيد الإجازات غير المستعمل يُصرف بأجر فعلي بالمادتين 109 و111. وللعمالة المنزلية نظامها الخاص: أجر شهر عن كل أربع سنوات.</p>
<h2>أسئلة شائعة</h2>
<p><strong>هل يُحسب بدل السكن والنقل؟</strong> نعم، يدخلان في الأجر الفعلي الذي تُبنى عليه المكافأة.</p>
<p><strong>استقلت بعد ثلاث سنوات، كم أستحق؟</strong> ثلث المكافأة المحسوبة بالمادة 84 وفق نسب المادة 85، أيّاً كان نوع عقدك — فالنسب تُطبق على الاستقالة للعقدين محدد المدة وغير محدد المدة بمعيار حاسبة الوزارة.</p>
{trust_line('0.3.0')}
</section></div>
{eos_script(eos_src)}"""
    eos_schema = json.dumps({
        "@context": "https://schema.org", "@graph": [
            {"@type": "WebApplication", "name": "حاسبة نهاية الخدمة — مستحقاتي",
             "url": "https://mustahqaty.com/calculators/end-of-service/",
             "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
             "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"}},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": "هل يُحسب بدل السكن والنقل في مكافأة نهاية الخدمة؟",
                 "acceptedAnswer": {"@type": "Answer", "text": "نعم، يدخلان في الأجر الفعلي الذي تُبنى عليه المكافأة."}},
                {"@type": "Question", "name": "استقلت بعد ثلاث سنوات، كم أستحق من مكافأة نهاية الخدمة؟",
                 "acceptedAnswer": {"@type": "Answer", "text": "ثلث المكافأة المحسوبة بالمادة 84 وفق نسب المادة 85، أيّاً كان نوع العقد؛ فالنسب تُطبق على الاستقالة للعقدين محدد المدة وغير محدد المدة بمعيار حاسبة وزارة الموارد البشرية."}},
            ]},
        ]}, ensure_ascii=False)
    write_page(os.path.join("calculators", "end-of-service", "index.html"), "حاسبة نهاية الخدمة", calc_body, eos_schema)

    # ---- Net salary page ----
    net_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة صافي الراتب</h1>
<div class="calc-card" style="margin-top:0">{net_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>الأجر الخاضع لاشتراك التأمينات هو الأجر الأساسي + بدل السكن، بسقف 45,000 ر.س شهرياً. المشترك السعودي في النظام السابق يتحمل 9.75% (معاشات 9% + ساند 0.75%)، وصاحب العمل 11.75% (معاشات 9% + أخطار مهنية 2% + ساند 0.75%). وفي النظام الجديد ترتفع نسبة المعاشات تدريجياً على الطرفين من 9% حتى 11% بحلول يوليو 2028 — والنسبة الجارية تُحسب بتاريخ السنة والشهر اللذين تدخلهما. غير السعودي لا يتحمل استقطاعاً، ويتحمل صاحب عمله 2% أخطاراً مهنية.</p>
{trust_line('0.2.0')}
</section></div>
{net_script(net_src)}"""
    write_page(os.path.join("calculators", "net-salary", "index.html"), "حاسبة صافي الراتب", net_body)

    # ---- Iqama page ----
    iqama_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة رسوم الإقامة والمرافقين</h1>
<div class="calc-card" style="margin-top:0">{iqama_forms()}</div>
<h2>كيف حُسبت؟</h2>
<p>رخصة العمل 100 ر.س سنوياً. المقابل المالي على العامل الوافد 700 ر.س شهرياً إن كان الوافدون لا يتجاوزون عدد السعوديين في المنشأة، و800 ر.س إن تجاوزوهم، وتُعفى المنشآت الصغيرة بشروطها. المقابل المالي على كل مرافق أو تابع 400 ر.س شهرياً منذ يوليو 2020 ويُستحصل مقدماً عن السنة كاملة عند إصدار الإقامة أو تجديدها، وهو غير مسترد.</p>
<h2 id="reminder">منبّه انتهاء الإقامة</h2>
<p>أدخل تاريخ انتهاء إقامتك ونزّل ملف تذكير تضيفه إلى تقويم هاتفك — سيذكّرك قبل الانتهاء بـ30 يوماً وبـ7 أيام حتى تجدد في وقتك وتتجنب الغرامة.</p>
<div class="grid">
<div><label>تاريخ انتهاء الإقامة</label><input type="date" id="r-expiry"></div>
</div>
<button class="calc" type="button" onclick="downloadReminder()">نزّل ملف التذكير للتقويم</button>
<p class="small">ملف تقويم قياسي يعمل مع تقويم جوجل وآبل وأوتلوك. لا يُحفظ التاريخ في أي مكان — يُبنى الملف في متصفحك.</p>
{trust_line('0.1.0')}
</section></div>
{iqama_script(iqama_src)}"""
    write_page(os.path.join("calculators", "iqama", "index.html"), "حاسبة رسوم الإقامة والمرافقين", iqama_body)

    # ---- Retirement page ----
    pension_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة معاش التقاعد</h1>
<div class="calc-card" style="margin-top:0">{pension_form()}</div>
{countdown_card()}
<h2>كيف حُسبت؟</h2>
<p>النظام السابق: المعاش من متوسط أجر آخر سنتين، وتنشطر المدة عند 1/1/1422هـ — ما قبلها بنسبة 2% سنوياً مع نسب إعالة (10% و15% و20%)، وما بعدها بنسبة 2.5% سنوياً — وبحد أدنى 1,983.75 ر.س. الفئة الانتقالية المعدَّلة من المشتركين القدامى تخضع لجدولي تدرج في السن النظامية (58–65) ومدة المبكر (300–360 شهراً) بحسب السن والمدة عند سريان النظام الجديد. النظام الجديد (م/273): المعاش 2.25% × متوسط أعلى 180 شهراً × سنوات الاشتراك، بحد أدنى متدرج من 2,000 ر.س (عند 180 شهراً) إلى 4,000 ر.س (عند 480 شهراً)، وسن نظامية 65، وتقاعد مبكر من 360 شهراً وبما لا يزيد عن 10 سنوات قبل السن النظامية مع خصم 3% عن كل سنة على الأقل من نقصَي السن والمدة.</p>
<h2>تنبيه صادق</h2>
<p>هذه حاسبة تقديرية لبناء صورة أولية، لا وعداً بمبلغ المعاش النهائي — حساب المؤسسة العامة للتأمينات الاجتماعية هو الملزم، وبعض أرقام النظام الجديد ما زالت قيد التثبيت النهائي من نصوص النظام كما هو موسوم في النتائج.</p>
{trust_line('0.1.0')}
</section></div>
{pension_script(pension_src)}
{countdown_script()}"""
    write_page(os.path.join("calculators", "retirement", "index.html"), "حاسبة معاش التقاعد", pension_body)

    # ---- Settlement review page ----
    review_body = f"""
<div class="wrap"><section class="block">
<h1>راجع تسويتك</h1>
<div class="calc-card" style="margin-top:0">{settlement_form()}</div>
<h2>كيف تعمل المراجعة؟</h2>
<p>نحسب مستحقك النظامي بمحرك نهاية الخدمة نفسه، ثم نقارن كل بند معروض عليك به. أشهر سبب للنقص أن تُحسب المكافأة على الأجر الأساسي وحده بدل الأجر الفعلي، ويليه إسقاط رصيد الإجازات أو تطبيق نسبة استقالة غير صحيحة.</p>
{trust_line('0.1.0')}
</section></div>
{settlement_script(eos_src, review_src)}"""
    write_page(os.path.join("calculators", "settlement-review", "index.html"), "راجع تسويتك", review_body)

    # ---- Offer comparison page ----
    offer_body = f"""
<div class="wrap"><section class="block">
<h1>مقارنة عرضَي عمل</h1>
<p>الراتب الإجمالي الأعلى ليس دائماً العرض الأفضل: بدلات السكن والنقل تدخل في أجر الاشتراك ونهاية الخدمة بنسب مختلفة. أدخل مكونات العرضين وستقارن الحاسبة بين صافي كل عرض واستحقاق نهاية خدمته المتراكم، وتحكم بالأرقام.</p>
<div class="calc-card" style="margin-top:0">{offer_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>صافي كل عرض بمحرك صافي الراتب نفسه (اشتراكات التأمينات على الأجر الخاضع: الأساسي + السكن بسقف 45,000 ر.س). واستحقاق نهاية الخدمة بمحرك نهاية الخدمة نفسه عن سنة عمل كاملة واحدة بالمادة 84 على الأجر الفعلي كاملاً، ثم قُسّم على 12 ليظهر ما يعادله شهرياً — فتُقارن القيمة الشهرية الكلية للعرضين لا الراتب وحده.</p>
{trust_line('0.2.0 + 0.3.0')}
</section></div>
{offer_script(net_src, eos_src)}"""
    offer_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "مقارنة عرضَي عمل — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/offer-compare/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "offer-compare", "index.html"), "مقارنة عرضَي عمل", offer_body, offer_schema)

    # ---- Family multi-year plan page ----
    family_body = f"""
<div class="wrap"><section class="block">
<h1>مخطط تكلفة الأسرة لسنوات</h1>
<p>إقامتك ومرافقوك ليست فاتورة سنة واحدة — هي التزام يتكرر كل سنة ما دمت مقيماً. ابنِ خطتك حتى عشر سنوات قادمة: بنود كل سنة مفصلة، وإجماليها، والمجموع التراكمي الذي ينبغي أن تستعد له.</p>
<div class="calc-card" style="margin-top:0">{family_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>بنود كل سنة هي بنود فاتورة التجديد نفسها في حاسبة الإقامة: رسم إصدار/تجديد هوية مقيم، ورخصة العمل 100 ر.س، والمقابل المالي على العامل بحسب فئة منشأته (700 أو 800 ر.س شهرياً أو الإعفاء)، والمقابل المالي على كل مرافق 400 ر.س شهرياً يُستحصل مقدماً عن السنة. الخطة تفترض ثبات الرسوم والفئات وعدد المرافقين طوال المدة — وهي أداة تخطيط لا تنبؤ؛ أي تعديل نظامي يغيّر الأرقام من سنة سريانه.</p>
{trust_line('0.1.0')}
</section></div>
{family_script(iqama_src)}"""
    family_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "مخطط تكلفة الأسرة لسنوات — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/family-plan/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "family-plan", "index.html"), "مخطط تكلفة الأسرة لسنوات", family_body, family_schema)

    # ---- GOSI registered-wage checker page ----
    wage_body = f"""
<div class="wrap"><section class="block">
<h1>فاحص الأجر المسجل في التأمينات</h1>
<p>بعض أصحاب العمل يسجلون العامل في التأمينات بأجر أقل من أجره الفعلي توفيراً للاشتراكات — والخسارة الأكبر تقع على العامل عند التقاعد. قارن أجرك الفعلي بالأجر المسجل واعرف فرق الاشتراكات شهرياً وسنوياً وأثره التقديري على معاشك.</p>
<div class="calc-card" style="margin-top:0">{wage_form()}</div>
<h2>كيف تعرف أجرك المسجل؟</h2>
<p>من حسابك في موقع المؤسسة العامة للتأمينات الاجتماعية أو تطبيقها: بيانات الاشتراك تعرض الأجر الخاضع المسجل لدى كل صاحب عمل. قارنه بأجرك في عقدك وقسيمة راتبك (الأساسي + بدل السكن)، فإن وجدت فرقاً فهذا الفاحص يقدّر حجمه وأثره.</p>
<h2>حدود التقدير</h2>
<p>فرق الاشتراكات حساب مباشر بنسب نظامك. أما أثر المعاش فتقدير توضيحي مبسّط: يفترض بقاء الأجرين ثابتين طوال مدة الاشتراك التي تدخلها، وأن متوسط أجر حساب المعاش يساوي الأجر الخاضع الحالي — المعاش الحقيقي يتأثر بتدرج أجرك الفعلي عبر السنوات وبنصوص النظام، وحساب المؤسسة هو الملزم.</p>
{trust_line('0.2.0 + 0.1.0')}
</section></div>
{wage_script(net_src, pension_src)}"""
    wage_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "فاحص الأجر المسجل في التأمينات — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/wage-check/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "wage-check", "index.html"), "فاحص الأجر المسجل في التأمينات", wage_body, wage_schema)

    # ---- Leave balance page ----
    leave_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة رصيد الإجازات</h1>
<p>كم يوم إجازة بقي لك، وكم يساوي نقداً إن تركت العمل قبل استعماله؟ تُبنى الإجابة على المادتين 109 و111: استحقاقك 21 يوماً عن كل سنة، يرتفع إلى 30 يوماً بعد إكمال خمس سنوات متصلة، ويُستحق عن أجزاء السنة بنسبتها.</p>
<div class="calc-card" style="margin-top:0">{leave_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>الاستحقاق التراكمي = 21 يوماً عن كل سنة من سنوات الخدمة الخمس الأولى + 30 يوماً عن كل سنة بعدها، بنسبته عن أجزاء السنة. يُطرح منه ما استعملته فعلاً، والباقي يُدفع لك عند ترك العمل بأجرة اليوم على أساس أجرك الفعلي الأخير (اليوم = الأجر الفعلي الشهري ÷ 30) وفق المادة 111. مصدرا الرقمين: نص المادة 109 في نظام العمل (21 يوماً تُزاد إلى 30 بعد خمس سنوات متصلة) ونص المادة 111 (أجرة أيام الإجازة المستحقة غير المستعملة عند ترك العمل).</p>
{trust_line('1.0.0')}
</section></div>
{leave_script(eos_src, leave_src)}"""
    leave_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "حاسبة رصيد الإجازات — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/leave-balance/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "leave-balance", "index.html"), "حاسبة رصيد الإجازات", leave_body, leave_schema)

    # ---- Notice period page ----
    notice_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة فترة الإشعار وآخر يوم عمل</h1>
<p>قبل أن ينتهي عقدك غير محدد المدة، كم يوماً يجب أن تُشعر (أو تُشعَر) قبل آخر يوم عمل؟ وما تعويض الأيام التي لا تُراعى؟ تجيب الحاسبة بالمادتين 75 و76 بصيغتهما المعدلة بالمرسوم م/44 السارية من 19 فبراير 2025.</p>
<div class="calc-card" style="margin-top:0">{notice_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>المادة 75 بعد التعديل: إذا كان العقد غير محدد المدة وكان الأجر يُدفع شهرياً، فإشعار صاحب العمل للعامل قبل الإنهاء بستين يوماً على الأقل، وإشعار العامل لصاحب العمل قبل ثلاثين يوماً على الأقل؛ وإن كان الأجر لا يُدفع شهرياً فالإشعار ثلاثون يوماً على أيٍّ من الطرفين. والمادة 76: من أنهى العقد دون مراعاة المهلة التزم بأن يدفع للطرف الآخر مبلغاً مساوياً لأجر العامل عن المهلة أو الجزء غير المراعى منها (أجر اليوم = الأجر الفعلي ÷ 30). مصدر النصين: صفحة علاقات العمل بوزارة الموارد البشرية والتنمية الاجتماعية (النص الموحّد الحالي).</p>
{trust_line('1.0.0')}
</section></div>
{notice_script(notice_src)}"""
    notice_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "حاسبة فترة الإشعار وآخر يوم عمل — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/notice-period/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "notice-period", "index.html"), "حاسبة فترة الإشعار وآخر يوم عمل", notice_body, notice_schema)

    # ---- Daily wage page ----
    dailywage_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة أجر اليوم وخصم الغياب</h1>
<p>كم يساوي يوم عملك؟ وكم يُخصم عن يوم غياب أو ساعة تأخير؟ أجر اليوم والساعة مشتقان من أجرك الفعلي كاملاً، والخصم مقابل زمن لم يُعمل — بالأرقام أمامك.</p>
<div class="calc-card" style="margin-top:0">{dailywage_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>أجر اليوم = الأجر الفعلي الشهري ÷ 30، وأجر الساعة = الأجر الفعلي ÷ 240 (30 يوماً × 8 ساعات) — وهو الاشتقاق المعتمد في حاسبات هذا الموقع كلها ومعلن فيها. خصم الغياب = أيام الغياب × أجر اليوم، وخصم التأخير = ساعات التأخير × أجر الساعة. هذه خصومات مقابل أجر لم يُستحق لعدم العمل، وهي غير الجزاءات التأديبية التي تنظمها لائحة تنظيم العمل المعتمدة ومواد الباب السادس من النظام.</p>
{trust_line('1.0.0')}
</section></div>
{dailywage_script(dailywage_src)}"""
    dailywage_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "حاسبة أجر اليوم وخصم الغياب — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/daily-wage/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "daily-wage", "index.html"), "حاسبة أجر اليوم وخصم الغياب", dailywage_body, dailywage_schema)

    # ---- Service length page ----
    service_body = f"""
<div class="wrap"><section class="block">
<h1>حاسبة مدة الخدمة</h1>
<p>مدة خدمتك الدقيقة بالسنوات والشهور والأيام — ميلادياً كما تعتمدها حسابات المستحقات، وهجرياً بتقويم أم القرى لتوثيق تاريخَي بداية خدمتك ونهايتها.</p>
<div class="calc-card" style="margin-top:0">{service_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>المدة الميلادية تُحسب تقويمياً (سنوات وشهور وأيام بين التاريخين) بمحرك مدد الخدمة نفسه المستعمل في حاسبة نهاية الخدمة، وعند تحويل أجزاء السنة في حساباتنا: الشهور ÷ 12 والأيام ÷ 360. التاريخان الهجريان من تقويم أم القرى الرسمي المدمج في متصفحك، والمدة الهجرية فرق تقويمي بينهما بنفس الطريقة.</p>
{trust_line('0.3.0')}
</section></div>
{service_script(eos_src)}"""
    service_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "حاسبة مدة الخدمة — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/service-length/",
        "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "service-length", "index.html"), "حاسبة مدة الخدمة", service_body, service_schema)

    # ---- Final settlement page ----
    final_body = f"""
<div class="wrap"><section class="block">
<h1>المخالصة النهائية الشاملة</h1>
<p>عند انتهاء العلاقة العمالية لا تستلم رقماً واحداً مبهماً — تستلم مخالصة ببنود: مكافأة نهاية الخدمة بمادتها، وأجر رصيد إجازاتك، وتعويض مهلة الإشعار إن لم تُراعَ، وتعويض الإنهاء غير المشروع إن وقع، ورواتبك المتأخرة. هذه الحاسبة تجمعها كلها من محركاتها المختصة في مخالصة واحدة بإجمالي واحد.</p>
<div class="calc-card split split-tall" style="margin-top:0">{final_form()}</div>
<h2>كيف حُسبت؟</h2>
<p>مكافأة نهاية الخدمة وبنودها (رصيد الإجازات بالمادتين 109 و111، وتعويض المادة 77 عند الإنهاء غير المشروع، وتعويض المهلة الكاملة عند عدم الالتزام بها) من محرك نهاية الخدمة نفسه. وتعويض أيام الإشعار الجزئية من محرك فترة الإشعار بالمادتين 75 و76 (أجر اليوم = الأجر الفعلي ÷ 30، وبسقف أيام المهلة النظامية). والمتأخرات تُدخل كما هي لأنها دين ثابت لا يُشتق من صيغة. قبل التوقيع على أي مخالصة ورقية قارن بنودها بهذه البنود بنداً بنداً — فالمخالصة الموقعة تبرئ ذمة صاحب العمل.</p>
{trust_line('0.3.0 + 1.0.0')}
</section></div>
{final_script(eos_src, notice_src)}"""
    final_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "المخالصة النهائية الشاملة — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/final-settlement/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "final-settlement", "index.html"), "المخالصة النهائية الشاملة", final_body, final_schema)

    # ---- Questions & answers page ----
    q_faq_html = ''.join(
        f'<details class="faq"><summary>{q}</summary><p>{a} <a href="{u}">{lt}</a></p></details>'
        for q, a, u, lt in FAQ_ITEMS)
    questions_body = f"""
<div class="wrap"><section class="block">
<h1>أسئلة وأجوبة</h1>
<p>هذه أكثر الأسئلة تكراراً حول مستحقات العمل في السعودية — نهاية الخدمة والاستقالة والتأمينات والإقامة والتقاعد — بإجابات موثقة بالمادة والمصدر وأداة الحساب المناسبة لكل سؤال. لم تجد سؤالك؟ اسألنا من نموذج «اسأل مستحقاتي» أسفل الصفحة، والأسئلة المناسبة تُجاب وتُضاف إلى هذه الصفحة تباعاً.</p>
<h2>الأسئلة الشائعة وإجاباتها</h2>
{q_faq_html}
<h2>اسأل مستحقاتي</h2>
<p>اكتب سؤالك وسنراجعه بالمصادر الرسمية. الأسئلة العامة المفيدة لغيرك تُنشر إجابتها هنا دون أي بيانات شخصية؛ والرد الشخصي يكون على بريدك إن تركته. لحالتك الخاصة المعقدة، المرجع الملزم هو الجهات الرسمية والمحكمة العمالية.</p>
<!-- يُفعَّل الإرسال فور إعداد بريد الدومين contact@mustahqaty.com -->
<form method="POST" action="https://formsubmit.co/contact@mustahqaty.com">
<div class="grid">
<div><label>موضوع السؤال</label><select name="type">
<option>سؤال عن نهاية الخدمة</option><option>سؤال عن التقاعد والتأمينات</option><option>سؤال عن الإقامة والمرافقين</option><option>سؤال عن الرواتب والأجور</option><option>سؤال آخر</option></select></div>
<div><label>الصفحة أو الحاسبة المعنية (إن وجدت)</label><input type="text" name="page"></div>
<div><label>بريدك (اختياري — للرد عليك)</label><input type="email" name="email"></div>
</div>
<div><label>سؤالك</label><textarea name="details" rows="6" required></textarea></div>
<button class="calc" type="submit">أرسل سؤالك</button>
</form>
</section></div>"""
    questions_schema = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a, u, lt in FAQ_ITEMS],
    }, ensure_ascii=False)
    write_page(os.path.join("questions", "index.html"), "أسئلة وأجوبة — اسأل مستحقاتي", questions_body, questions_schema)

    # ---- Guides index (all 20 guides published) ----
    guides = [
        ("حساب مكافأة نهاية الخدمة خطوة بخطوة: الأجر الفعلي والمادة 84", "/guides/end-of-service-calculation/"),
        ("الاستقالة ونسب الاستحقاق: جدول المادة 85 كاملاً", "/guides/resignation-end-of-service/"),
        ("الفصل بالمادة 80: الحالات ومتى تسقط المكافأة", "/guides/article-80-dismissal/"),
        ("إنهاء العقد لسبب غير مشروع: تعويض المادة 77 ومهلة إشعار المادة 75", "/guides/unlawful-termination-compensation/"),
        ("رصيد الإجازات عند نهاية الخدمة: المادتان 109 و111", "/guides/leave-balance-entitlement/"),
        ("الخروج النهائي: تصفية مستحقاتك قبل المغادرة خطوة بخطوة", "/guides/final-exit-settlement/"),
        ("نهاية خدمة العمالة المنزلية: نظامها المختلف", "/guides/domestic-worker-end-of-service/"),
        ("رفض صاحب العمل صرف مستحقاتك؟ مسار المطالبة", "/guides/employer-refuses-to-pay/"),
        ("نظام التقاعد الجديد: على من ينطبق (المرسوم م/273)", "/guides/new-pension-system-m273/"),
        ("التقاعد المبكر: شروط ومدد الاشتراك في النظامين", "/guides/early-retirement-conditions/"),
        ("حساب المعاش التقديري: النسب والحدود بلا وعود زائفة", "/guides/estimated-pension-calculation/"),
        ("ضم مدد الاشتراك والمنافع المتبادلة بين القطاعين", "/guides/combining-contribution-periods/"),
        ("رسوم تجديد الإقامة والمقابل المالي: جدول الفئات الكامل", "/guides/iqama-fees/"),
        ("غرامات تأخير التجديد ومواعيد السماح الموثقة", "/guides/iqama-renewal-delay-fines/"),
        ("نقل الخدمات: الشروط والرسوم والخطوات في قوى وأبشر", "/guides/transfer-of-services/"),
        ("الاستعلام عن صلاحية الإقامة: الطرق الرسمية فقط", "/guides/check-iqama-validity/"),
        ("الخروج والعودة والخروج النهائي: الرسوم والشروط والفرق بينهما", "/guides/exit-reentry-final-exit/"),
        ("نسب اشتراك التأمينات: ما يتحمله العامل وما يتحمله صاحب العمل", "/guides/gosi-two-systems/"),
        ("الأجر الأساسي والفعلي والشامل: الفرق ولماذا يقرر حجم مستحقاتك", "/guides/basic-actual-total-wage/"),
        ("كيف تقرأ قسيمة راتبك وتتحقق من كل بند", "/guides/read-payslip/"),
    ]
    items = "".join(
        (f"<a class=\"card\" href=\"{u}\"><h3>{html.escape(t)}</h3></a>" if u else
         f"<div class=\"card\"><h3>{html.escape(t)}</h3><p class=\"small\">يُنشر تباعاً ضمن خطة المحتوى</p></div>")
        for t, u in guides)
    write_page(os.path.join("guides", "index.html"), "شروحات الخدمات",
               f"<div class=\"wrap\"><section class=\"block\"><h1>شروحات الخدمات</h1>"
               f"<p>أدلة إجرائية بمصادر رسمية موثقة، تُنشر تباعاً وتُحدَّث مع كل تغيير نظامي.</p>"
               f"<div class=\"cards\">{items}</div></section></div>")

    guide_shell = "<div class=\"wrap\"><section class=\"block\">{body}</section></div>"

    g1 = """<h1>حساب مكافأة نهاية الخدمة خطوة بخطوة</h1>
<p>مكافأة نهاية الخدمة حق مالي يقرره نظام العمل السعودي في المادة 84، وتُبنى على ركيزتين يخطئ فيهما كثيرون: الأجر الفعلي، ومدة الخدمة.</p>
<h2>أولاً: حدد أجرك الفعلي</h2>
<p>الأجر الفعلي هو الأساسي مضافاً إليه جميع البدلات الثابتة (السكن والنقل وغيرهما). الحساب على الأساسي وحده هو أشهر خطأ يقلل المكافأة، وهو ما ترصده أداة «راجع تسويتك» تلقائياً.</p>
<h2>ثانياً: طبّق قاعدة المادة 84</h2>
<p>نصف أجر شهر عن كل سنة من السنوات الخمس الأولى، وأجر شهر كامل عن كل سنة مما زاد، وتُستحق المكافأة بنسبتها عن أجزاء السنة. مثال: أجر فعلي 6,000 ر.س وخدمة 7 سنوات = 4.5 شهر × 6,000 = 27,000 ر.س قبل أي نسبة.</p>
<h2>ثالثاً: طبّق نسبة سبب الانتهاء</h2>
<p>الاستقالة تخضع لنسب المادة 85؛ وحالات المادة 87 وترك العمل بالمادة 81 يستحقان الكاملة؛ والفسخ بالمادة 80 وفترة التجربة لا مكافأة فيهما. ثم تضاف بنود مستقلة عند وجودها: تعويض المادة 77، وتعويض الإشعار، وأجر رصيد الإجازات.</p>
<p><a href="/calculators/end-of-service/">جرّب الحاسبة بحالتك</a></p>"""
    write_page(os.path.join("guides", "end-of-service-calculation", "index.html"),
               "حساب مكافأة نهاية الخدمة خطوة بخطوة", guide_shell.format(body=g1))

    g2 = """<h1>رسوم تجديد الإقامة والمقابل المالي: جدول الفئات الكامل</h1>
<p>فاتورة إقامة العامل الوافد في القطاع الخاص ليست رقماً واحداً بل بنوداً من جهات مختلفة، وهذا تفصيلها الموثق:</p>
<h2>بنود الفاتورة</h2>
<p>رخصة العمل: 100 ر.س سنوياً. المقابل المالي على العامل: 700 ر.س شهرياً إن كان الوافدون في المنشأة لا يتجاوزون عدد السعوديين، و800 ر.س إن تجاوزوهم — والمنشآت الصغيرة (9 عمال فأقل بمن فيهم المالك) معفاة بشروط. المقابل المالي على كل مرافق أو تابع: 400 ر.س شهرياً منذ يوليو 2020، يُستحصل مقدماً عن السنة عند الإصدار أو التجديد ولا يُسترد.</p>
<h2>الغرامات</h2>
<p>تأخير تجديد الإقامة: 500 ر.س في المرة الأولى و1,000 في الثانية والإبعاد في الثالثة. ولا أصل رسمياً لما يشاع عن «سماح 3 أشهر».</p>
<p><a href="/calculators/iqama/">احسب فاتورتك ببنودها</a></p>"""
    write_page(os.path.join("guides", "iqama-fees", "index.html"),
               "رسوم تجديد الإقامة والمقابل المالي", guide_shell.format(body=g2))

    g3 = """<h1>نظاما التأمينات الاجتماعية: ما يتحمله العامل وما يتحمله صاحب العمل</h1>
<p>منذ 3 يوليو 2024 يسير في السعودية نظامان متوازيان للتأمينات الاجتماعية، والخلط بين نسبهما أشهر أخطاء حساب صافي الراتب.</p>
<h2>المشتركون قبل 3 يوليو 2024</h2>
<p>معاشات 9% على العامل و9% على صاحب العمل، أخطار مهنية 2% على صاحب العمل، وساند 1.5% مناصفة — الإجمالي 21.5% من الأجر الخاضع (الأساسي + السكن بسقف 45,000 ر.س).</p>
<h2>المشمولون بالنظام الجديد (م/273)</h2>
<p>نسبة المعاشات ترتفع تدريجياً على الطرفين معاً: 9% عند السريان، ثم 9.5% من يوليو 2025، و10% من يوليو 2026، و10.5% من يوليو 2027، و11% من يوليو 2028. الأخطار وساند كما هما. وبعض القدامى ممن كانت مددتهم وسنهم دون حدود معينة عند السريان دخلوا فئة انتقالية معدَّلة بسن تقاعد متدرجة بين 58 و65.</p>
<p><a href="/calculators/net-salary/">احسب صافي راتبك بنظامك</a></p>"""
    write_page(os.path.join("guides", "gosi-two-systems", "index.html"),
               "نسب اشتراك التأمينات الاجتماعية", guide_shell.format(body=g3))

    # ---- New guides (batch 1 + remaining 13, 2026-12-08) ----
    for _guide in ALL_NEW_GUIDES:
        _schema = json.dumps({
            "@context": "https://schema.org", "@type": "Article",
            "headline": _guide["title"],
            "description": _guide["description"],
            "inLanguage": "ar",
            "dateModified": "2026-12-08",
            "author": {"@type": "Organization", "name": SITE["name"]},
            "publisher": {"@type": "Organization", "name": SITE["name"]},
            "mainEntityOfPage": (
                "https://mustahqaty.com/guides/" + _guide["slug"] + "/"),
        }, ensure_ascii=False)
        write_page(os.path.join("guides", _guide["slug"], "index.html"),
                   _guide["title"], guide_shell.format(body=_guide["body"]),
                   _schema)

    # ---- Salaries methodology page ----
    salaries_body = f"""
<div class="wrap"><section class="block">
<h1>رواتب المهن في السعودية</h1>
<p>قاعدة بيانات رواتب مبنية على منهجية معلنة لا على أرقام مبهمة المصدر:</p>
<div class="cards">
<div class="card"><h3>مصادر مرتبة</h3><p>أولاً السلالم الرسمية وتُوسم «سلم رسمي»، ثم متوسطات الهيئة العامة للإحصاء، ثم بيانات منصات التوظيف المسماة وتُوسم «بيانات سوق» مع تاريخ الجمع وحجم العينة. حدود التوطين تُوسم «حد توطين» ولا تُعرض كراتب سوق أبداً.</p></div>
<div class="card"><h3>عرض صادق</h3><p>الأرقام التالية بيانات سوق: متوسط تعويض شهري وأدنى–أعلى كما أعلنهما المصدر، من مرشحين مسجلين على منصة التوظيف المسماة في كل صف. ليست راتباً رسمياً ولا وسيطاً، والأدنى–الأعلى ليس النطاق بين الربعين.</p></div>
<div class="card"><h3>تحديث معلن</h3><p>تُحدَّث البيانات كل ربع سنة، ويُنشر كل تحديث في سجل التغييرات بتاريخه.</p></div>
</div>
</section>
<section class="block">
{open(os.path.join(HERE, "salary-section.html"), encoding="utf-8").read()}
</section></div>"""
    write_page(os.path.join("salaries", "index.html"), "رواتب المهن", salaries_body)

    # ---- Updates log ----
    updates = [
        ("ديسمبر 2026", "توحيد معاملة الاستقالة في حاسبة نهاية الخدمة وفق معيار حاسبة وزارة الموارد البشرية والتنمية الاجتماعية: نسب المادة 85 تُطبق على الاستقالة أيّاً كان نوع العقد (محدد المدة أو غير محدد المدة)، ورفع إصدار محرك نهاية الخدمة إلى 0.3.0."),
        ("ديسمبر 2026", "تصحيح صيغة أجر العمل الإضافي بالمادة 107 إلى صيغتها المعدلة بالمرسوم م/44 (أجر الساعة الفعلي + 50% من أجر ساعة الأساسي)، وإطلاق خمس أدوات جديدة: المخالصة النهائية ورصيد الإجازات وفترة الإشعار وأجر اليوم ومدة الخدمة."),
        ("ديسمبر 2026", "مراجعة نظامية شاملة بمجلدَي تحقق من المصادر الرسمية (الموارد البشرية وهيئة الخبراء والتأمينات والجوازات)، وتصحيح 3 نقاط في محرك نهاية الخدمة ونسب النظام الجديد بتواريخ سريانها الفعلية."),
        ("يوليو 2026", "اشتراك فرع المعاشات للمشمولين بالنظام الجديد أصبح 10% على كل طرف (الخطوة الثالثة من التدرج)."),
        ("يوليو 2025", "اشتراك فرع المعاشات للنظام الجديد أصبح 9.5% على كل طرف (الخطوة الثانية)."),
        ("فبراير 2025", "سريان تعديلات نظام العمل (المرسوم م/44): مهلة إشعار صاحب العمل عند الإنهاء 60 يوماً للعامل المدفوع شهرياً، وإشعار العامل 30 يوماً دائماً."),
        ("يوليو 2024", "سريان نظام التأمينات الاجتماعية الجديد (المرسوم م/273) على المشتركين الجدد، بسن تقاعد 65 ونسبة معاشات متدرجة من 9% إلى 11%."),
        ("يوليو 2020", "المقابل المالي على المرافقين والتابعين بلغ مرحلته الأخيرة: 400 ر.س شهرياً عن كل مرافق."),
    ]
    upd_items = "".join(f"<div class=\"card\"><h3>{html.escape(d)}</h3><p>{html.escape(t)}</p></div>" for d, t in updates)
    write_page(os.path.join("updates", "index.html"), "تحديثات النظام وسجل التغييرات",
               f"<div class=\"wrap\"><section class=\"block\"><h1>تحديثات النظام وسجل التغييرات</h1>"
               f"<p>كل تغيير نظامي يمس أرقام الموقع يُسجل هنا بتاريخه ومصدره، وتُحدَّث الحاسبات المتأثرة به في النسخة نفسها.</p>"
               f"<div class=\"cards\">{upd_items}</div></section></div>")

    # ---- Suggestions ----
    suggest_body = """
<div class="wrap"><section class="block">
<h1>اقترح تطويراً أو أكمل معلومة ناقصة</h1>
<p>كل اقتراح مقبول يُنفَّذ ويُسجَّل في سجل التغييرات العلني. أخبرنا بما ينقص أو بما تراه خطأً وسنراجعه بالمصادر الرسمية.</p>
<!-- يُفعَّل الإرسال فور إعداد بريد الدومين contact@mustahqaty.com -->
<form method="POST" action="https://formsubmit.co/contact@mustahqaty.com">
<div class="grid">
<div><label>نوع الاقتراح</label><select name="type">
<option>تطوير أداة</option><option>معلومة ناقصة</option><option>تصحيح رقم أو مادة</option><option>مهنة لبيانات الرواتب</option><option>أخرى</option></select></div>
<div><label>الصفحة المعنية (إن وجدت)</label><input type="text" name="page"></div>
<div><label>بريدك (اختياري — للرد عليك)</label><input type="email" name="email"></div>
</div>
<div><label>التفاصيل</label><textarea name="details" rows="6" required></textarea></div>
<button class="calc" type="submit">أرسل الاقتراح</button>
</form>
</section></div>"""
    write_page(os.path.join("suggest", "index.html"), "اقترح تطويراً", suggest_body)

    # ---- Conformance ----
    vectors = [
        ("نهاية الخدمة", "أجر فعلي 6,000 · استقالة بعد 3 سنوات", "3,000 ر.س (ثلث المكافأة)"),
        ("نهاية الخدمة", "أجر فعلي 6,000 · استقالة بعد 7 سنوات", "18,000 ر.س (ثلثا المكافأة)"),
        ("نهاية الخدمة", "أجر فعلي 6,000 · إنهاء مشروع بعد 7 سنوات", "27,000 ر.س (كاملة)"),
        ("نهاية الخدمة", "فسخ بالمادة 80", "0 ر.س"),
        ("نهاية الخدمة", "استقالة عند تمام 5 سنوات بالضبط", "الثلث لا الثلثان"),
        ("صافي الراتب", "سعودي نظام سابق · أجر خاضع 10,000 · إجمالي 11,000", "استقطاع 975 · صافي 10,025 ر.س"),
        ("صافي الراتب", "سعودي نظام جديد · ديسمبر 2026", "استقطاع 1,075 ر.س (معاشات 10%)"),
        ("الإقامة", "عامل + مرافقان · فئة مقابل 700", "فاتورة سنوية 18,750 ر.س"),
        ("الإقامة", "خروج وعودة مفردة 5 أشهر مع تمديد خارج المملكة", "800 ر.س (تضاعف الشهر الإضافي)"),
        ("التقاعد", "قديم · متوسط 10,000 · 240 شهراً بعد 1422هـ", "5,000 ر.س شهرياً"),
        ("التقاعد", "جديد · متوسط 10,000 · 480 شهراً", "9,000 ر.س شهرياً"),
        ("التقاعد", "جديد مبكر · 360 شهراً · عمر 60", "5,737.50 ر.س (خصم 15%)"),
        ("نهاية الخدمة", "استقالة عقد غير محدد المدة · 6 سنوات · أجر 10,000", "23,333.33 ر.س (ثلثا المكافأة بالمادة 85 — بمعيار حاسبة الوزارة)"),
        ("نهاية الخدمة", "استقالة عقد محدد المدة · 6 سنوات · أجر 10,000", "23,333.33 ر.س (ثلثا المكافأة بالمادة 85)"),
        ("العمل الإضافي", "أساسي 4,000 + بدلات 2,000 · ساعة إضافية واحدة", "33.33 ر.س (الفعلي + 50% من الأساسي)"),
        ("رصيد الإجازات", "أجر فعلي 6,000 · خدمة 3 سنوات · استعمل 10 أيام", "رصيد 53 يوماً بقيمة 10,600 ر.س"),
        ("فترة الإشعار", "إشعار صاحب عمل لأجر شهري · عقد غير محدد المدة", "مهلة 60 يوماً"),
        ("المخالصة النهائية", "أجر 8,000 · 6 سنوات · إنهاء غير مشروع + 12 يوم إجازة + 30 يوم إشعار", "63,200 ر.س"),
    ]
    rows = "".join(f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>" for a, b, c in vectors)
    conf_body = f"""
<div class="wrap"><section class="block">
<h1>اختبار المطابقة</h1>
<p>تُختبر محركات الحساب آلياً عند كل إصدار بحالات حدّية محسوبة يدوياً من النصوص النظامية. هذه عينة من حالات الاختبار ونتائجها المتوقعة — والمحركات الحالية تجتازها كلها (154 اختباراً آلياً في آخر تشغيل).</p>
<table class="conf"><tr><th>الحاسبة</th><th>الحالة</th><th>النتيجة المتوقعة</th></tr>{rows}</table>
<p class="small">أي اختلاف تلاحظه بين نتيجة حاسبة وحالة منشورة هنا أو في حاسبة رسمية (الموارد البشرية أو التأمينات) أبلغنا عنه من صفحة الاقتراحات وسنصححه علناً في سجل التغييرات.</p>
</section></div>"""
    write_page(os.path.join("conformance", "index.html"), "اختبار المطابقة", conf_body)

    # ---- About ----
    about_body = f"""
<div class="wrap"><section class="block">
<h1>من نحن</h1>
<p><strong>{SITE['name']}</strong> — {SITE['descriptor']}. مشروع مستقل أسسه ويديره حسام يحيى، باحث في الشريعة بكلية دار العلوم، انطلاقاً من ملاحظة بسيطة: أرقام مستحقات العمل في السعودية متناثرة بين نصوص نظامية وحاسبات غير موثقة، والعامل وصاحب العمل الصغير يستحقان مرجعاً واحداً يحسب بالمادة والمصدر.</p>
<h2>معاييرنا</h2>
<p>كل رقم نظامي مرتبط بنصه الرسمي ومادته. كل حاسبة تحمل تاريخ آخر مراجعة نظامية ورقم إصدار خوارزميتها وسجل تغييرات علنياً. الحساب كله يجري في متصفح الزائر — لا نطلب رقم إقامة ولا نحفظ راتباً. والأرقام التي لم تثبت من مصدر رسمي تُوسم بذلك صراحة ولا تُعرض كمؤكدة.</p>
<p>{SITE['independence']}</p>
<p>للتصحيح أو الاقتراح: <a href="/suggest/">صفحة الاقتراحات</a></p>
</section></div>"""
    write_page(os.path.join("about", "index.html"), "من نحن", about_body)

    # ---- Privacy policy (added 2026-12-06 for the AdSense application) ----
    privacy_body = """
<div class="wrap"><section class="block">
<h1>سياسة الخصوصية</h1>
<p>تصف هذه السياسة ما يجمعه موقع <strong>مستحقاتي</strong> (mustahqaty.com) من بيانات عند زيارتك واستخدامك حاسباته ونماذجه، وكيف تُستخدم. باختصار: الحسابات كلها تجري داخل متصفحك، ولا نطلب رقم إقامة ولا نحفظ راتباً، ولا نبيع بيانات الزوار لأي طرف.</p>
<h2>بيانات الاستخدام وتحليلات جوجل</h2>
<p>نستخدم خدمة Google Analytics لقياس زيارات الموقع وتحسينه. تجمع هذه الخدمة عبر ملفات تعريف الارتباط (الكوكيز) بيانات استخدام عامة: الصفحات التي زرتها، ومدة الزيارة، ونوع جهازك ومتصفحك، وبلد الزيارة بصورة تقريبية. هذه البيانات إحصائية مجمعة لا تُعرّف بك شخصياً، ولا نطّلع منها على اسمك أو بريدك أو أي رقم يخصك. ويمكنك منع ملفات تعريف الارتباط أو حذفها من إعدادات متصفحك في أي وقت.</p>
<h2>حاسبات الموقع وبيانات راتبك</h2>
<p>كل حاسبات الموقع — نهاية الخدمة والتقاعد والإقامة وصافي الراتب وغيرها — تعمل بالكامل داخل متصفحك على جهازك. الأرقام التي تُدخلها (راتبك، مدة خدمتك، عدد مرافقينك…) لا تُرسَل إلى أي خادم ولا تُحفَظ لدينا إطلاقاً، وتختفي بإغلاق الصفحة. والموقع لا يطلب في أي صفحة رقم إقامة أو رقم هوية أو أي مستند شخصي.</p>
<h2>ملفات تعريف الارتباط الإعلانية — Google AdSense</h2>
<p>نعرض في هذا الموقع إعلانات عبر خدمة Google AdSense. يستخدم Google ومورّدون خارجيون آخرون ملفات تعريف ارتباط لعرض إعلانات بناءً على زياراتك السابقة لهذا الموقع ولمواقع أخرى على الإنترنت؛ واستخدام Google لملفات تعريف الارتباط الإعلانية يمكّنه وشركاءه من عرض إعلانات لك بناءً على زيارتك لهذا الموقع و/أو مواقع أخرى. يمكنك إيقاف الإعلانات المخصصة بزيارة «إعدادات الإعلانات» في Google على العنوان التالي: https://www.google.com/settings/ads — ويمكنك أيضاً إيقاف استخدام بعض المورّدين الخارجيين لملفات تعريف الارتباط للإعلانات المخصصة عبر الموقع www.aboutads.info. إيقاف الإعلانات المخصصة لا يوقف الإعلانات نفسها، بل يجعلها أقل ارتباطاً باهتماماتك.</p>
<h2>نموذجا الاقتراحات والأسئلة</h2>
<p>عند إرسالك نموذج «اقترح تطويراً» أو نموذج «اسأل مستحقاتي» تمرّ البيانات التي كتبتها عبر خدمة FormSubmit وتصل إلى بريد الموقع contact@mustahqaty.com. البيانات المرسلة هي: نوع الطلب أو موضوع السؤال، والصفحة المعنية إن ذكرتها، ونص رسالتك، وبريدك الإلكتروني إن كتبته — وهو اختياري ولا يُستخدم إلا للرد عليك. نستخدم هذه البيانات لمراجعة الاقتراح أو الإجابة عن السؤال وتحسين الموقع فقط، ولا ننشر أي بيانات شخصية؛ والأسئلة العامة المناسبة للنشر تُنشر إجابتها دون أي بيانات تعرّف بمرسلها.</p>
<h2>إعدادات تُحفظ في متصفحك فقط</h2>
<p>يحفظ الموقع تفضيلاً واحداً في متصفحك هو اختيارك للوضع الليلي أو النهاري، عبر وحدة التخزين المحلية في المتصفح نفسه، ولا يصلنا ولا يغادر جهازك.</p>
<h2>عدم بيع البيانات ومشاركتها</h2>
<p>لا نبيع بيانات الزوار ولا نؤجرها ولا نتاجر بها بأي صورة. ولا تُشارك أي بيانات إلا بقدر ما يلزم لتشغيل الخدمات التقنية المذكورة في هذه السياسة (Google Analytics للتحليلات، وFormSubmit لتمرير النماذج إلى بريدنا).</p>
<h2>خصوصية الأطفال</h2>
<p>الموقع موجّه للعاملين وأصحاب العمل البالغين، ولا نجمع عمداً بيانات شخصية من الأطفال دون سن الثالثة عشرة. إن تبيّن لنا وصول بيانات تخص طفلاً دون هذا السن حذفناها فور علمنا بها.</p>
<h2>تواصل معنا بشأن الخصوصية</h2>
<p>لأي سؤال عن هذه السياسة، أو لطلب حذف بيانات سبق أن أرسلتها إلينا عبر النماذج، راسلنا على: <a href="mailto:contact@mustahqaty.com">contact@mustahqaty.com</a></p>
<p class="small">آخر تحديث لهذه السياسة: 6 ديسمبر 2026. وأي تعديل لاحق يُنشر في هذه الصفحة مع تاريخه.</p>
</section></div>"""
    write_page(os.path.join("privacy", "index.html"), "سياسة الخصوصية", privacy_body)

    # ---- Sitemap + robots (domain: https://mustahqaty.com) ----
    base = "https://mustahqaty.com"
    # --- أداة: أجر العمل الإضافي (المادة 107) ---
    ot_body = f"""
<div class="wrap"><section class="block">
<p class="crumb"><a href="/calculators/">الحاسبات</a> / أجر العمل الإضافي</p>
<h1>حاسبة أجر العمل الإضافي</h1>
<p>تحسب أجر ساعات عملك الإضافي بالمادة 107 من نظام العمل بصيغتها المعدلة بالمرسوم م/44 (السارية من 19 فبراير 2025): أجر الساعة الإضافية = أجر الساعة الفعلي مضافاً إليه 50% من أجر ساعة الأساسي. أدخل أساسيك وبدلاتك منفصلة كما هي في قسيمة راتبك.</p>
<div class="calc-card"><h2>احسب أجر إضافيك</h2>
<form onsubmit="return runOT(event);">
<div class="grid">
<div><label>الأجر الأساسي (ر.س)</label><input type="number" id="t-basic" min="0" step="any" required></div>
<div><label>بدل السكن (ر.س)</label><input type="number" id="t-housing" min="0" step="any" value="0"></div>
<div><label>بدل النقل (ر.س)</label><input type="number" id="t-transport" min="0" step="any" value="0"></div>
<div><label>بدلات أخرى (ر.س)</label><input type="number" id="t-other" min="0" step="any" value="0"></div>
<div><label>ساعات إضافية في أيام العمل</label><input type="number" id="t-h1" min="0" step="0.5" value="0"></div>
<div><label>ساعات إضافية في يوم الراحة الأسبوعية أو الإجازة</label><input type="number" id="t-h2" min="0" step="0.5" value="0"></div>
</div>
<button class="calc" type="submit">احسب الأجر الإضافي</button>
<div class="result" id="t-result"></div>
</form>{review_note()}</div>
<h2>كيف حُسبت؟</h2>
<p>الصيغة بالمادة 107 بعد التعديل: أجر الساعة الإضافية = أجر الساعة الفعلي (أجرك الفعلي كاملاً ÷ 240) + 50% من أجر ساعة الأساسي (الأساسي ÷ 240). والمقسوم 240 هو 30 يوماً × 8 ساعات — الاشتقاق الشائع عملياً. فإذا لم تكن لديك أي بدلات (أجرك كله أساسي)، صار أجر الساعة الإضافية = أجر ساعتك × 1.5 تماماً كما في الصيغة المشهورة. وتُعد ساعات العمل في أيام الراحة الأسبوعية والأعياد عملاً إضافياً بنفس الصيغة. الرقم الملزم هو كشف أجرك الموثق وسياسة منشأتك الموافقة للنظام.</p>
{trust_line('1.0.0')}
</section></div>
<script>
{overtime_src}
function runOT(ev) {{
  ev.preventDefault();
  function v(id) {{ return document.getElementById(id); }}
  try {{
    var r = calculateOvertime({{
      wage: {{ basic: +v('t-basic').value || 0, housing: +v('t-housing').value || 0,
              transport: +v('t-transport').value || 0, other: +v('t-other').value || 0 }},
      hoursWorkday: +v('t-h1').value || 0, hoursRestDay: +v('t-h2').value || 0
    }});
    var box = v('t-result');
    box.style.display = 'block';
    box.classList.add('show');
    window._shareText = 'حسبت أجر عملي الإضافي في موقع مستحقاتي: ' + r.total.toLocaleString('en-US') + ' ر.س — ' + location.href;
    box.innerHTML = '<p>أجر الساعة الفعلي: ' + r.actualHourly.toLocaleString('en-US') + ' ر.س · 50% من أجر ساعة الأساسي: ' + (Math.round((r.overtimeHourly - r.actualHourly) * 100) / 100).toLocaleString('en-US') + ' ر.س · أجر الساعة الإضافية: ' + r.overtimeHourly.toLocaleString('en-US') + ' ر.س</p>' +
      '<table><tr><th>البند</th><th>الساعات</th><th>الأجر (ر.س)</th></tr>' +
      '<tr><td>إضافي أيام العمل</td><td>' + r.lines[0].hours + '</td><td>' + r.lines[0].amount.toLocaleString('en-US') + '</td></tr>' +
      '<tr><td>إضافي يوم الراحة/الإجازة</td><td>' + r.lines[1].hours + '</td><td>' + r.lines[1].amount.toLocaleString('en-US') + '</td></tr></table>' +
      '<p class="total">إجمالي أجر الإضافي: ' + r.total.toLocaleString('en-US') + ' ر.س</p>' + resultActs();
  }} catch (e) {{ alert('تحقق من المدخلات.'); }}
  return false;
}}
</script>"""
    ot_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "حاسبة أجر العمل الإضافي — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/overtime/",
        "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "overtime", "index.html"), "حاسبة أجر العمل الإضافي", ot_body, ot_schema)

    # --- أداة: محول التاريخ الهجري والميلادي ---
    dc_body = f"""
<div class="wrap"><section class="block">
<p class="crumb"><a href="/calculators/">الحاسبات</a> / محول التاريخ</p>
<h1>محول التاريخ الهجري والميلادي</h1>
<p>حوّل أي تاريخ بين التقويم الهجري (تقويم أم القرى الرسمي في السعودية) والتقويم الميلادي، في الاتجاهين.</p>
<div class="calc-card"><h2>من ميلادي إلى هجري</h2>
<div class="grid">
<div><label>التاريخ الميلادي</label><input type="date" id="dc-g"></div>
</div>
<button class="calc" type="button" onclick="gToH()">حوّل إلى هجري</button>
<div class="result" id="dc-gres"></div>
</div>
<div class="calc-card"><h2>من هجري إلى ميلادي</h2>
<div class="grid">
<div><label>اليوم</label><input type="number" id="dc-hd" min="1" max="30"></div>
<div><label>الشهر (1 = محرم)</label><input type="number" id="dc-hm" min="1" max="12"></div>
<div><label>السنة الهجرية</label><input type="number" id="dc-hy" min="1300" max="1600"></div>
</div>
<button class="calc" type="button" onclick="hToG()">حوّل إلى ميلادي</button>
<div class="result" id="dc-hres"></div>
</div>
<h2>كيف يعمل المحول؟</h2>
<p>يعتمد المحول على تقويم أم القرى المدمج في متصفحك، وهو التقويم الرسمي المعتمد في المملكة للمعاملات. التحويل من الهجري إلى الميلادي بحث دقيق يوماً بيوم حول التاريخ التقديري، فتكون النتيجة مطابقة للتقويم الرسمي.</p>
{trust_line('1.0.0')}
</section></div>
<script>
var DC_FMT = new Intl.DateTimeFormat('en-SA-u-ca-islamic', {{ timeZone: 'UTC', day: 'numeric', month: 'numeric', year: 'numeric' }});
var DC_FMT_AR = new Intl.DateTimeFormat('ar-SA-u-ca-islamic', {{ timeZone: 'UTC', day: 'numeric', month: 'long', year: 'numeric' }});
var DC_FMT_G = new Intl.DateTimeFormat('ar-EG-u-ca-gregory', {{ timeZone: 'UTC', day: 'numeric', month: 'long', year: 'numeric' }});
function dcParts(d) {{
  var p = {{}};
  DC_FMT.formatToParts(d).forEach(function (x) {{ p[x.type] = parseInt(x.value, 10); }});
  return p;
}}
function gToH() {{
  var v = document.getElementById('dc-g').value;
  var box = document.getElementById('dc-gres');
  if (!v) {{ alert('اختر التاريخ الميلادي أولاً.'); return; }}
  var d = new Date(v + 'T12:00:00Z');
  box.style.display = 'block';
  box.classList.add('show');
  box.innerHTML = '<p class="total">يقابله هجرياً: ' + DC_FMT_AR.format(d) + '</p>';
}}
function hToG() {{
  var hd = parseInt(document.getElementById('dc-hd').value, 10);
  var hm = parseInt(document.getElementById('dc-hm').value, 10);
  var hy = parseInt(document.getElementById('dc-hy').value, 10);
  var box = document.getElementById('dc-hres');
  if (!hd || !hm || !hy) {{ alert('أدخل اليوم والشهر والسنة الهجرية.'); return; }}
  var base = Date.UTC(2025, 5, 26);
  var est = base + Math.round(((hy - 1447) * 354.367 + (hm - 1) * 29.53 + (hd - 1)) * 86400000);
  var found = null;
  for (var off = -45; off <= 45; off++) {{
    var d = new Date(est + off * 86400000);
    var p = dcParts(d);
    if (p.day === hd && p.month === hm && p.year === hy) {{ found = d; break; }}
  }}
  box.style.display = 'block';
  box.classList.add('show');
  if (!found) {{ box.innerHTML = '<p>لم يُعثر على مقابل — تأكد من صحة اليوم والشهر (بعض الشهور 29 يوماً).</p>'; return; }}
  box.innerHTML = '<p class="total">يقابله ميلادياً: ' + DC_FMT_G.format(found) + '</p>';
}}
</script>"""
    dc_schema = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "محول التاريخ الهجري والميلادي — مستحقاتي",
        "url": "https://mustahqaty.com/calculators/date-converter/",
        "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web",
        "inLanguage": "ar", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
    }, ensure_ascii=False)
    write_page(os.path.join("calculators", "date-converter", "index.html"), "محول التاريخ الهجري والميلادي", dc_body, dc_schema)

    # --- صفحة 404 عربية ---
    nf_body = """
<div class="wrap"><section class="block">
<h1>الصفحة غير موجودة</h1>
<p>الرابط الذي طلبته غير متاح — ربما نُقلت الصفحة أو تغيّر عنوانها. جرّب من هنا:</p>
<div class="cards">
<a class="card" href="/calculators/"><h3>الحاسبات</h3><p>نهاية الخدمة، التقاعد، الإقامة، صافي الراتب، والمزيد.</p></a>
<a class="card" href="/"><h3>الرئيسية</h3><p>ابدأ من الصفحة الرئيسية لمستحقاتي.</p></a>
</div>
<h2>أشهر الحاسبات</h2>
<div class="cards">
<a class="card" href="/calculators/end-of-service/"><h3>حاسبة نهاية الخدمة</h3></a>
<a class="card" href="/calculators/net-salary/"><h3>حاسبة صافي الراتب</h3></a>
<a class="card" href="/calculators/iqama/"><h3>حاسبة رسوم الإقامة والمرافقين</h3></a>
<a class="card" href="/calculators/retirement/"><h3>حاسبة معاش التقاعد</h3></a>
<a class="card" href="/calculators/leave-balance/"><h3>حاسبة رصيد الإجازات</h3></a>
<a class="card" href="/calculators/final-settlement/"><h3>المخالصة النهائية الشاملة</h3></a>
</div>
</section></div>"""
    write_page("404.html", "الصفحة غير موجودة", nf_body)

    # ---- Localized variants (Phase 2: English + Urdu for the whole site;
    # Phase 3 adds Bengali) ----
    # The root 404.html stays Arabic (GitHub Pages serves one 404 for the
    # whole site); its en/ur/bn copies are built too so the language menu
    # on it lands on a translated page. The long legal-methodology sections
    # under the calculators stay Arabic by design (OUT-phase2 shield).
    _localized = {"index.html", "calculators/index.html", "404.html",
                  "guides/index.html", "questions/index.html",
                  "privacy/index.html", "about/index.html",
                  "conformance/index.html", "salaries/index.html",
                  "suggest/index.html", "updates/index.html"} | {
        f"calculators/{c}/index.html" for c in (
            "end-of-service", "net-salary", "iqama", "retirement",
            "settlement-review", "overtime", "date-converter", "offer-compare",
            "family-plan", "wage-check", "final-settlement", "leave-balance",
            "notice-period", "daily-wage", "service-length")} | {
        f"guides/{g}/index.html" for g in (
            "end-of-service-calculation", "iqama-fees", "gosi-two-systems",
            *(g["slug"] for g in ALL_NEW_GUIDES))}
    for _rel, _title, _body, _schema in list(EMITTED):
        if _rel in _localized:
            for _lang in ("en", "ur", "bn"):
                write_page(_rel, _title, _body, _schema, _lang)

    with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON_SVG)
    print("built: favicon.svg")
    import shutil as _sh
    for _ic in ("favicon.ico", "apple-touch-icon.png", "favicon-192.png"):
        _src = os.path.join(HERE, _ic)
        if os.path.exists(_src):
            _sh.copy(_src, os.path.join(OUT, _ic))
            print("built:", _ic)

    paths = ["", "calculators/", "calculators/end-of-service/", "calculators/net-salary/",
             "calculators/iqama/", "calculators/retirement/", "calculators/settlement-review/",
             "calculators/overtime/", "calculators/date-converter/",
             "calculators/offer-compare/", "calculators/family-plan/",
             "calculators/wage-check/", "calculators/final-settlement/",
             "calculators/leave-balance/", "calculators/notice-period/",
             "calculators/daily-wage/", "calculators/service-length/", "questions/",
             "guides/", "guides/end-of-service-calculation/", "guides/iqama-fees/",
             "guides/gosi-two-systems/",
             *(f"guides/{g['slug']}/" for g in ALL_NEW_GUIDES),
             "salaries/", "updates/", "suggest/",
             "conformance/", "about/", "privacy/"]
    # Same set as I18N_PATHS (single source of truth); 404.html is not a
    # sitemap path, so it is excluded here.
    _in_scope_paths = I18N_PATHS - {"404.html"}
    _entries = []
    for p in paths:
        _rel = (p + "index.html") if p else "index.html"
        if p in _in_scope_paths:
            _alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{base}{_i18n.url_for(_rel, l)}"/>'
                for l in ("ar", "en", "ur", "bn"))
            for l in ("ar", "en", "ur", "bn"):
                _entries.append(f"  <url><loc>{base}{_i18n.url_for(_rel, l)}</loc>{_alts}</url>")
        else:
            _entries.append(f"  <url><loc>{base}/{p}</loc></url>")
    urls = "\n".join(_entries)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                + urls + "\n</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n")
    print("built: sitemap.xml + robots.txt")

if __name__ == "__main__":
    build()
