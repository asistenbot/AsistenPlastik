"""Halaman dashboard owner (HTML satu file, tanpa library luar)."""

DASH_HTML = r"""<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#ffffff"><meta name="color-scheme" content="light"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet"><title>Dashboard Owner</title><style>
:root{--bg:#F3F5F9;--sf:#fff;--sf2:#F3F5FA;--ln:#E6E9F0;--ln2:#D8DDE7;--tx:#1A2233;--ink:#1A2233;--mu:#6B7488;
--blu:#4361EE;--blu2:#EEF1FE;--g:#4361EE;--cy:#4361EE;--ok:#16A34A;--okbg:#E7F7EC;--amb:#D97706;--ambbg:#FEF3C7;--red:#E11D48;--redbg:#FDE8EC;--tape:#FFD23F;--r:16px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;background:var(--bg)}input,select,button{font-size:16px}
body{margin:0;min-height:100vh;background:var(--bg);color:var(--tx);font:15px/1.5 'Plus Jakarta Sans',system-ui,sans-serif;font-variant-numeric:tabular-nums}
button,input,select{font-family:inherit}:focus-visible{outline:2px solid var(--blu);outline-offset:2px}
header{background:var(--sf);border-bottom:1px solid var(--ln);padding:14px max(16px,env(safe-area-inset-right)) 14px max(16px,env(safe-area-inset-left));display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:11px;flex:1;min-width:200px}
.logo{width:38px;height:38px;border-radius:11px;background:var(--blu);color:#fff;display:grid;place-items:center;font-weight:800;font-size:14px;flex:0 0 auto}
header h1{margin:0;font-size:16.5px;font-weight:800;letter-spacing:-.3px;line-height:1.2}header small{display:block;color:var(--mu);font-size:12.5px;font-weight:500}
.hctl{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
header input,.chip,.ib{-webkit-appearance:none;border:1px solid var(--ln2);background:var(--sf);color:var(--tx);border-radius:10px;padding:8px 12px;font:inherit;font-size:13.5px;font-weight:600;cursor:pointer}
.chip:hover,.ib:hover{background:var(--sf2)}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:10px max(12px,env(safe-area-inset-left));position:sticky;top:0;z-index:20;-webkit-overflow-scrolling:touch;scrollbar-width:none;background:var(--bg);border-bottom:1px solid var(--ln)}
.tabs::-webkit-scrollbar{display:none}
.tabs button{-webkit-appearance:none;flex:0 0 auto;padding:9px 14px;border:1px solid var(--ln);background:var(--sf);font:inherit;font-size:13.5px;font-weight:600;color:var(--mu);border-radius:999px;white-space:nowrap;cursor:pointer}
.tabs button:hover{color:var(--tx)}
.tabs button.on{background:var(--blu);border-color:var(--blu);color:#fff}
.tabs button .pill{background:var(--red);color:#fff;margin-left:3px}
main{max-width:1120px;margin:0 auto;padding:16px 14px 48px}.pane{display:none}.pane.on{display:block;animation:in .18s ease-out}
@keyframes in{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:0 0 12px}
.card{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:14px 16px;text-align:left;min-width:0}
.card span{display:flex;align-items:center;gap:7px;font-size:12.5px;color:var(--mu);font-weight:600}
.card span::before{content:"";width:8px;height:8px;border-radius:50%;background:#C3C9D6;flex:0 0 auto}
.card b{display:block;font-size:21px;font-weight:800;letter-spacing:-.5px;margin-top:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card small{display:block;font-size:12px;color:var(--mu);margin-top:2px}
.grn span::before{background:var(--ok)}.amb span::before{background:#F59E0B}.red span::before{background:var(--red)}.blu span::before{background:var(--blu)}
.red b{color:var(--red)}
.cards>.card.blu:first-child{background:var(--blu);border-color:var(--blu);color:#fff;box-shadow:0 10px 24px -12px rgba(67,97,238,.7)}
.cards>.card.blu:first-child span,.cards>.card.blu:first-child small{color:rgba(255,255,255,.82)}.cards>.card.blu:first-child span::before{background:#fff}
.card.stok{cursor:pointer}.card.stok:hover{border-color:var(--ln2)}
h2{font-size:16px;font-weight:800;letter-spacing:-.2px;margin:26px 2px 10px}
.pane>h2:first-child{margin-top:6px}
.box{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:14px 16px;margin:8px 0}
.mut{font-size:13.5px;color:var(--mu)}.mut div{padding:7px 0;border-bottom:1px solid var(--ln)}.mut div:last-child{border-bottom:0}.mut b{color:var(--tx)}
.hb{display:flex;align-items:center;gap:10px;margin:9px 0;font-size:13.5px}.hb .l{flex:0 0 38%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600}
.hb .t{flex:1;background:var(--sf2);border-radius:999px;height:9px;position:relative}.hb .t i{display:block;height:100%;border-radius:999px;background:var(--blu)}
.hb .v{flex:0 0 auto;min-width:86px;text-align:right;font-weight:700}
.vc{display:flex;align-items:flex-end;gap:6px;height:160px;margin-top:6px}.vc div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%}
.vc i{display:block;width:100%;max-width:30px;background:#D5DAE4;border-radius:999px;min-height:3px}.vc div.hi i{background:var(--blu)}
.vc small{font-size:11px;color:var(--mu);margin-top:6px;white-space:nowrap}
.vc2 i{width:42%;max-width:16px;background:var(--blu)!important}.vc2 i+i{background:#D5DAE4!important}.vc2 div{flex-direction:row;align-items:flex-end;justify-content:center;gap:4px;position:relative;padding-bottom:20px}.vc2 small{position:absolute;bottom:0}
.lg{font-size:12.5px;color:var(--mu);margin-top:8px}.lg b{display:inline-block;width:10px;height:10px;border-radius:50%;margin:0 5px 0 10px;vertical-align:-1px}
.lg b:first-child{background:var(--blu)!important}.lg b+b{background:#D5DAE4!important}
table{width:100%;border-collapse:separate;border-spacing:0;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden}
th,td{padding:12px 13px;border-bottom:1px solid var(--ln);text-align:left;vertical-align:middle}tr:last-child td{border-bottom:0}
th{font-size:12.5px;font-weight:700;color:var(--mu);background:#F8F9FC}
tbody tr:hover td{background:#FAFBFE}
td .btn.s{margin:2px 0}td.n{text-align:right;white-space:nowrap;font-weight:700}
tr.menipis td:first-child{box-shadow:inset 3px 0 #F59E0B}tr.habis td:first-child{box-shadow:inset 3px 0 var(--red)}tr.belum td:first-child{box-shadow:inset 3px 0 #C3C9D6}tr.aman td:first-child{box-shadow:inset 3px 0 var(--ok)}
main input:not([type=checkbox]),main select{border-radius:10px}
td input[type=text],td input:not([type]){width:72px;padding:7px;border:1px solid var(--ln2);text-align:right;font:inherit;background:#fff}
input[type=search]{width:100%;padding:12px 14px;border:1px solid var(--ln2);background:var(--sf);font:inherit;margin:12px 0 10px}
input[type=checkbox]{width:18px;height:18px;accent-color:var(--blu)}
.btn{-webkit-appearance:none;background:var(--blu);color:#fff;border:0;border-radius:10px;padding:10px 15px;font:inherit;font-size:14px;font-weight:700;cursor:pointer;line-height:1.2}
.btn:hover{background:#3651D9}.btn:disabled{opacity:.45}
.btn.s{padding:7px 11px;font-size:12.5px;border-radius:9px}
.btn.k{background:var(--sf);color:var(--tx);box-shadow:inset 0 0 0 1px var(--ln2)}.btn.k:hover{background:var(--sf2)}
.btn.r{background:var(--red)}
a.btn{text-decoration:none}
.pill{display:inline-block;font-size:11.5px;padding:3px 9px;border-radius:999px;font-weight:700;white-space:nowrap}
.p-belum{background:var(--redbg);color:#BE123C}.p-sudah{background:var(--okbg);color:#15803D}.p-x{background:var(--sf2);color:var(--mu)}.p-telat{background:var(--red);color:#fff}
.act{background:#FFF8E1;border:1px solid #F7DD8A;border-radius:var(--r);padding:6px 14px;margin:8px 0;font-size:14px}.act div{padding:8px 0;border-bottom:1px solid #F3E3A6}.act div:last-child{border-bottom:0}
.empty{color:var(--mu);padding:14px 16px;font-size:13.5px;background:var(--sf);border:1px dashed var(--ln2);border-radius:var(--r)}
/* panel kuning: yang perlu diurus */
.todo{background:var(--tape);border-radius:20px;padding:16px 16px 8px;margin:4px 0 18px;color:#1A2233}
.todo h3{margin:0 0 10px;font-size:18px;font-weight:800;letter-spacing:-.3px}
.todo button{-webkit-appearance:none;display:flex;align-items:center;gap:12px;width:100%;text-align:left;background:rgba(255,255,255,.6);border:0;border-radius:13px;padding:11px 12px;margin:0 0 8px;font:inherit;font-size:14.5px;font-weight:600;color:#1A2233;cursor:pointer}
.todo button:hover{background:rgba(255,255,255,.9)}
.todo button .ic{font-size:18px;flex:0 0 auto}.todo button .tx{flex:1}.todo button .go{flex:0 0 auto;font-size:12.5px;font-weight:700;background:#1A2233;color:#fff;border-radius:999px;padding:5px 11px}
.todo.clear{background:var(--okbg)}.todo.clear p{margin:0 0 8px;font-weight:600}
.sec{display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin:22px 2px 10px}.sec h2{margin:0}.sec span{font-size:12.5px;color:var(--mu);font-weight:600}
.grid2{display:grid;grid-template-columns:1fr;gap:0 14px}
@media(prefers-reduced-motion:reduce){.pane.on{animation:none}}
@media(min-width:900px){.card b{font-size:24px}.grid2{grid-template-columns:1fr 1fr}}
@media(max-width:700px){.cards{grid-template-columns:repeat(2,1fr);gap:8px}.card{padding:12px 13px}header{padding-top:12px;padding-bottom:12px}#prAll{display:none}.chip,.ib{padding:7px 10px;font-size:13px}th,td{padding:10px 8px;font-size:13.5px}td:first-child{width:auto}td.n{font-size:13px}.pill{white-space:normal;text-align:center}td .btn.s,td a.btn{font-size:11.5px!important;padding:5px 7px!important}td .btn.s{padding:6px 9px;font-size:12px}.hb .l{flex-basis:44%}.hide-s{display:none}header .hctl{width:100%;flex-wrap:nowrap}header input{flex:1;width:0;min-width:110px}}

.ch{display:flex;gap:8px;height:200px;margin-top:4px}.ya{display:flex;flex-direction:column;justify-content:space-between;font-size:10.5px;color:var(--mu);text-align:right;min-width:34px;padding-bottom:20px}.ya span{line-height:0}
.pl{flex:1;position:relative;min-width:0}.gl{position:absolute;inset:0 0 20px 0;display:flex;flex-direction:column;justify-content:space-between}.gl i{display:block;border-top:1px dashed var(--ln)}
.cols{position:absolute;inset:0;display:flex;gap:4px}.col{flex:1;display:flex;flex-direction:column;align-items:center;position:relative;min-width:0;outline:none;cursor:pointer}
.bs{flex:1;width:100%;display:flex;align-items:flex-end;justify-content:center;gap:3px}.bs i{display:block;width:100%;max-width:18px;border-radius:999px;min-height:3px;background:#D5DAE4}
.cols:not(.many) .bs i{max-width:22px}.bs i.s1{background:#D5DAE4}.ch .bs i.s0{background:#D5DAE4}.col.hi .bs i.s0{background:var(--blu)}
.cols .bs i.s0:not(:only-child){background:var(--blu)}
.col small{height:20px;line-height:20px;font-size:10.5px;color:var(--mu);white-space:nowrap}
.col .tip{display:none;position:absolute;bottom:calc(100% - 10px);left:50%;transform:translateX(-50%);background:#1A2233;color:#fff;border-radius:10px;padding:7px 10px;font-size:12px;white-space:nowrap;z-index:3;box-shadow:0 8px 20px -8px rgba(0,0,0,.4);pointer-events:none}
.col .tip b{display:block;font-size:12px;margin-bottom:2px}.col:hover .tip,.col:focus .tip{display:block}.col:first-child .tip{left:0;transform:none}.col:last-child .tip{left:auto;right:0;transform:none}
.col:hover .bs i,.col:focus .bs i{filter:brightness(.92)}
em.d{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:0;font-style:normal}em.d.s0{background:var(--blu)}em.d.s1{background:#D5DAE4}
.tip em.d.s1{background:#8C96AB}
.lg2{display:flex;gap:16px;font-size:12.5px;color:var(--mu);margin-top:8px;font-weight:600}
.rgw{display:flex;align-items:center;gap:18px;flex-wrap:wrap}.rg,.bb{width:190px;max-width:100%;flex:0 0 auto;margin:0 auto}.bb{width:230px}
.rg .rv{font-size:22px;font-weight:800;fill:var(--tx)}.rg .rl{font-size:11px;fill:var(--mu)}
.rleg{flex:1;min-width:200px}.rleg div{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--ln);font-size:13.5px}.rleg div:last-child{border-bottom:0}
.rleg span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600}.rleg b{font-weight:700}
em.pc{font-style:normal;font-size:11.5px;font-weight:700;background:var(--blu2);color:var(--blu);border-radius:999px;padding:2px 8px;min-width:40px;text-align:center}
em.bdg{font-style:normal;font-size:11px;font-weight:700;border-radius:999px;padding:2px 7px;margin-right:2px}em.bdg.up{background:var(--okbg);color:#15803D}em.bdg.dn{background:var(--redbg);color:#BE123C}
.cards>.card.blu:first-child em.bdg{background:rgba(255,255,255,.2);color:#fff}
@media(max-width:700px){.ch{height:180px}.cols.many small{font-size:9.5px}}
.tpr{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--ln)}.tpn{flex:1;min-width:0;font-weight:600;font-size:14px}.tpn select{display:block;width:100%;margin-top:4px;padding:8px;border:1px solid var(--ln2);border-radius:10px;font:inherit;font-size:13px;background:#fff}.tpr input{width:96px;padding:9px;text-align:right;border:1px solid var(--ln2);font:inherit;font-weight:700}.tps{min-width:34px;font-size:13px;color:var(--mu)}
.fi label,.fir label{display:block;font-size:12.5px;color:var(--mu);font-weight:600;margin:10px 0 4px}.fi label small,.fir label small{font-weight:500}
.fi input,.fi select,.fi textarea,.fir input{width:100%;padding:11px 12px;border:1px solid var(--ln2);border-radius:10px;font:inherit;font-size:15px;background:#fff;color:var(--tx)}
.fi input:focus,.fir input:focus,.fi select:focus{outline:none;border-color:var(--blu);box-shadow:0 0 0 3px rgba(67,97,238,.15)}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}.fg3{display:grid;grid-template-columns:1fr 1fr 1.3fr;gap:0 8px}
.firh{display:flex;gap:6px;align-items:center}.firh .fb{flex:1;font-weight:600}.fir label{margin-top:8px}
.fisub{text-align:right;font-weight:800;margin-top:8px;font-size:15px}
.fitot{display:flex;justify-content:space-between;align-items:center;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:14px 16px;margin:14px 0 10px;font-weight:700}.fitot b{font-size:22px;color:var(--blu)}
@media(max-width:420px){.fg3{grid-template-columns:1fr 1fr}.fg3>div:last-child{grid-column:1/-1}}
.tkbox{display:inline-flex;gap:6px;align-items:center;flex-wrap:wrap;margin:4px 0;padding:6px 8px;background:var(--blu2);border-radius:10px}.tkbox input{padding:6px 8px;border:1px solid var(--ln2);border-radius:8px;font:inherit;font-size:14px}
.btn.wa{background:#25D366;color:#fff}.btn.wa:hover{background:#1EBE5A}
.cdr{display:flex;gap:10px;align-items:center;padding:9px 0;border-bottom:1px solid var(--ln)}.cdi{flex:1;min-width:0}.cdi .mut{font-size:13px;overflow:hidden;text-overflow:ellipsis}.cf{background:var(--sf2);border-radius:12px;padding:4px 12px 12px;margin:8px 0}
#phead{display:none}
@media print{
html,body{background:#fff!important;color:#000!important;display:block!important}.card,.box,table,th,td,.cards,.empty,.act{background:#fff!important;color:#000!important}.card b,.mut,.mut b,th,small,.card span{color:#000!important}.hb .t i,.vc i{background:#333!important;box-shadow:none!important}.todo{display:none}
@page{size:A4;margin:12mm}
body{background:#fff;color:#000;font-size:11pt}
header,.tabs,.btn,button,input[type=search],#kbSel,.noprint,td:last-child button{display:none!important}
#phead{display:block;border-bottom:2px solid #000;margin-bottom:10px;padding-bottom:4px}#phead h1{margin:0;font-size:16pt}#phead div{font-size:10pt}
main{max-width:none;padding:0}.pane{display:none}.pane.on{display:block}
body.printall .pane{display:block}body.printall .pane#p_stok,body.printall .pane#p_gudang{display:none}body.printall .pane+.pane{page-break-before:always}
.card,.box,.act,tr{break-inside:avoid;border-color:#888!important;box-shadow:none}
.cards{grid-template-columns:repeat(4,1fr)}
.hb .t i,.vc i,.bs i,.rg circle,.bb circle,.pill{-webkit-print-color-adjust:exact;print-color-adjust:exact}
table{font-size:10pt}th{background:#eee!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
td input{border:0!important;background:none!important;width:auto!important;text-align:right}
.hide-s{display:table-cell!important}
}
details summary::-webkit-details-marker{display:none}details[open] summary .arw{transform:rotate(180deg)}
/* ==== tampilan baru (Nov 2026): menu samping di laptop, tab bulat di tablet, menu bawah di HP ==== */
.side{display:contents}
.pt,.sbrand,.tabs svg,.tabs .ts,.tabs .more,#obaru{display:none}
.tabs svg{width:18px;height:18px;flex:0 0 auto}
.card{border-radius:18px;padding:16px 18px}.card b{font-size:24px;letter-spacing:-.6px}
.todo button{min-height:48px}.todo .ic{display:none}.todo button .go{padding:6px 12px}
.duo{display:grid;grid-template-columns:minmax(0,1fr);gap:14px 16px;margin:14px 0 4px}
.duo .todo,.duo .box{margin:0}.bh{font-size:16px;font-weight:800;letter-spacing:-.2px;margin:0 0 10px}
@media(min-width:700px){#obaru{display:inline-block}.tabs button{min-height:44px}.card b{font-size:26px}}
@media(min-width:900px){.duo{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)}.duo .dt,.duo .dc{display:flex}.duo .dt{align-items:flex-start}.duo .dt>*,.duo .dc>*{flex:1;min-width:0}}
@media(min-width:1100px){
body{display:grid;grid-template-columns:248px minmax(0,1fr);grid-template-rows:auto 1fr;align-items:start}
.side{display:flex;flex-direction:column;gap:24px;grid-column:1;grid-row:1/3;position:sticky;top:0;height:100vh;overflow-y:auto;background:var(--sf);border-right:1px solid var(--ln);padding:22px 14px}
.sbrand{display:flex;align-items:center;gap:11px;padding:0 8px}.sbrand b{display:block;font-size:14px;font-weight:800;line-height:1.25}.sbrand small{display:block;font-size:12px;color:var(--mu);font-weight:500}
.tabs{flex-direction:column;position:static;padding:0;border:0;background:none;overflow:visible;gap:4px}
.tabs button{display:flex;align-items:center;gap:12px;border:0;background:none;text-align:left;border-radius:12px;padding:0 12px;min-height:44px;font-size:14px;white-space:normal}
.tabs svg{display:block}.tabs button .tl{flex:1}
.tabs button:hover{background:var(--sf2)}
.tabs button.on{background:var(--blu2);color:#2F49C9;font-weight:700}
header{grid-column:2;background:none;border:0;padding:26px 32px 4px}
header .logo,header .bz{display:none}header .pt{display:inline}
header h1{font-size:26px;letter-spacing:-.5px}
main{grid-column:2;margin:0;width:100%;max-width:1180px;padding:14px 32px 56px}
.cards{gap:16px;margin-bottom:16px}.card{padding:18px 20px}.card b{font-size:28px}
}
@media(max-width:699px){
.tabs{position:fixed;top:auto;bottom:0;left:0;right:0;z-index:30;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;padding:0 0 env(safe-area-inset-bottom);background:var(--sf);border-top:1px solid var(--ln);border-bottom:0;overflow:visible}
.tabs button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:60px;padding:6px 2px;border:0;border-radius:0;background:none;font-size:11px;font-weight:600;color:var(--mu);white-space:nowrap;position:relative}
.tabs svg{display:block;width:21px;height:21px}
.tabs .tl{display:none}.tabs .ts{display:block}
.tabs button.on{background:none;color:#2F49C9;font-weight:700}
.tabs button.x{display:none;order:-1;border-bottom:1px solid var(--ln)}
.tabs.open button.x{display:flex}
.tabs .more{display:flex}
.tabs button .pill{position:absolute;top:6px;right:14%;margin:0;font-size:10px;padding:1px 5px}
.tabs .dot{position:absolute;top:10px;right:30%;width:8px;height:8px;border-radius:50%;background:var(--red)}
main{padding-bottom:calc(84px + env(safe-area-inset-bottom))}
.cards>.card.blu:first-child,.cards>.card.blu:first-child~.card:last-child{grid-column:1/-1}.cards>.card.blu:first-child b{font-size:30px}
}
@media print{.side{display:block!important;position:static;height:auto;border:0;padding:0}.sbrand,#obaru{display:none!important}}
</style><script src="/thermal.js"></script></head><body>
<header><div class="brand"><div class="logo">AS</div><div><h1><span class="bz">__BIZ__</span><span class="pt" id="pt">Ringkasan</span></h1><small id="hsub">Dashboard owner</small></div></div><div class="hctl"><input type="month" id="bln" placeholder="2026-10" pattern="[0-9]{4}-[0-9]{2}" aria-label="Pilih bulan"><button class="chip" id="semuaBln">Semua bulan</button><button class="ib" id="pr1" title="Cetak halaman ini">Cetak</button><button class="ib" id="prAll" title="Cetak semua laporan">Cetak semua</button><button class="btn" id="obaru">Order baru</button></div></header>
<div id="phead"><h1>__BIZ__</h1><div id="phinfo"></div></div>
<nav class="side" aria-label="Menu"><div class="sbrand"><div class="logo">AS</div><div><b>__BIZ__</b><small>Dashboard pemilik</small></div></div><div class="tabs" id="tabs"></div></nav>
<main>
<div class="pane" id="p_ringkasan"></div>
<div class="pane" id="p_buat"></div>
<div class="pane" id="p_penjualan"></div>
<div class="pane" id="p_tagihan"></div>
<div class="pane" id="p_utang"></div>
<div class="pane" id="p_customer"></div>
<div class="pane" id="p_kas"></div>
<div class="pane" id="p_harga"></div>
<div class="pane" id="p_stok">
<div class="cards"><div class="card stok red" data-f="habis"><b id="c_h">0</b><span>Habis</span></div><div class="card stok amb" data-f="menipis"><b id="c_m">0</b><span>Menipis</span></div>
<div class="card stok grn" data-f="aman"><b id="c_a">0</b><span>Aman</span></div><div class="card stok" data-f="belum"><b id="c_b">0</b><span>Belum dihitung</span></div></div>
<div style="display:flex;gap:8px;margin-top:10px"><button class="btn" id="belanja">📋 Salin daftar belanja</button><button class="btn k" id="semua">Tampilkan semua</button></div>
<input type="search" id="cari" placeholder="cari barang...">
<table><thead><tr><th>Barang</th><th class="n">Stok</th><th></th><th class="n">Min</th><th>Status</th><th class="n hide-s">Isi 1 bal</th><th class="hide-s">Supplier</th></tr></thead><tbody id="tb"></tbody></table></div>
<div class="pane" id="p_gudang">
<h2>✅ Menunggu persetujuan</h2><div id="pend"></div>
<h2>📦 PO yang barangnya belum lengkap datang</h2><div id="pobel"></div>
<h2>🛒 Permintaan barang dari gudang</h2><div id="perm"></div>
<h2>🚚 Status pengiriman pesanan</h2><div class="mut" id="ord"></div>
<h2>🧾 Stok yang udah disetujui (3 hari terakhir)</h2><div class="mut" style="margin-bottom:4px">Kalau ada yang salah masuk (mis. staff ngisi di Barang Masuk padahal maksudnya stok opname), klik <b>Jadikan stok real</b>: angka-angka itu langsung jadi stok sekarang.</div><div id="setuju"></div>
<h2>✔ Permintaan yang udah ditandai beres</h2><div id="permsel"></div>
<h2>Gerakan stok terakhir</h2><div class="mut" id="mut"></div></div>
</main>
<script>
const TOKEN=location.pathname.split('/')[2],B='/dashboard/'+TOKEN;let D=[],F='',L=null,TAB='ringkasan';
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=n=>(Math.round(n*100)/100).toLocaleString('id-ID');
const rp=n=>'Rp'+Math.round(n||0).toLocaleString('id-ID');
const rps=n=>{n=n||0;const a=Math.abs(n);return a>=1e9?'Rp'+(n/1e9).toFixed(1).replace('.',',')+' M':a>=1e6?'Rp'+(n/1e6).toFixed(1).replace('.',',')+' jt':rp(n)};
const dmy=s=>s?String(s).slice(8,10)+'-'+String(s).slice(5,7)+'-'+String(s).slice(0,4):'-';
const IC={ringkasan:'<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',buat:'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M12 11v6M9 14h6"/>',penjualan:'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',tagihan:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',utang:'<path d="M3 7h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 7l2-3h12l2 3M16 13h2"/>',customer:'<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M17 4a4 4 0 0 1 0 8M22 21a7 7 0 0 0-4-6"/>',kas:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',stok:'<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',gudang:'<path d="M1 6h13v10H1zM14 9h4l4 4v3h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',harga:'<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',more:'<path d="M4 6h16M4 12h16M4 18h16"/>'};
const svgi=k=>'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+IC[k]+'</svg>';
const TABS=[['ringkasan','Ringkasan','Ringkasan'],['buat','Order / PO Customer','Order'],['penjualan','Penjualan','Penjualan'],['tagihan','Tagihan','Tagihan'],['utang','Utang Supplier','Utang'],['customer','Customer','Customer'],['kas','Kas','Kas'],['stok','Stok','Stok'],['gudang','Gudang','Gudang'],['harga','Price List','Harga']];
const PRIMER=['ringkasan','buat','tagihan','stok'];
let PEND=0;function drawTabs(){const el=document.getElementById('tabs');el.innerHTML=TABS.map(t=>'<button data-t="'+t[0]+'" class="'+(t[0]==TAB?'on':'')+(PRIMER.indexOf(t[0])<0?' x':'')+'">'+svgi(t[0])+'<span class="tl">'+t[1]+'</span><span class="ts">'+t[2]+'</span>'+(t[0]=='gudang'&&PEND?' <span class="pill p-belum">'+PEND+'</span>':'')+'</button>').join('')+'<button data-more="1" class="more'+(PRIMER.indexOf(TAB)<0?' on':'')+'" aria-label="Menu lainnya">'+svgi('more')+'<span class="ts">Lainnya</span>'+(PEND?'<i class="dot"></i>':'')+'</button>'}drawTabs();
function showTab(t){TAB=t;if(t=='buat')setTimeout(renderBuat,0);if(t=='harga')setTimeout(renderHarga,0);try{location.hash=t}catch(_){}document.querySelectorAll('.tabs button').forEach(b=>{b.classList.toggle('on',b.dataset.t==t);if(b.dataset.t==t&&b.scrollIntoView&&innerWidth<1100)try{b.scrollIntoView({block:'nearest',inline:'center'})}catch(_){}});const tb=document.getElementById('tabs');tb.classList.remove('open');const mb=tb.querySelector('.more');if(mb)mb.classList.toggle('on',PRIMER.indexOf(t)<0);const pt=document.getElementById('pt');if(pt)pt.textContent=(TABS.find(x=>x[0]==t)||['',''])[1];document.querySelectorAll('.pane').forEach(p=>p.classList.toggle('on',p.id=='p_'+t))}
document.getElementById('tabs').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.more){document.getElementById('tabs').classList.toggle('open');return}showTab(b.dataset.t)};document.getElementById('obaru').onclick=()=>showTab('buat');
function card(l,v,cls,sub){return '<div class="card '+(cls||'')+'"><span>'+l+'</span><b>'+v+'</b>'+(sub?'<small>'+sub+'</small>':'')+'</div>'}
function hbars(arr,empty){if(!arr||!arr.length)return '<div class="empty">'+(empty||'Belum ada data.')+'</div>';const mx=Math.max(...arr.map(a=>a.total),1);
return arr.map(a=>'<div class="hb"><div class="l" title="'+esc(a.nama)+'">'+esc(a.nama)+'</div><div class="t"><i style="width:'+Math.max(a.total/mx*100,1)+'%"></i></div><div class="v">'+rps(a.total)+'</div></div>').join('')}
function nice(m){if(m<=0)return 1;const e=Math.pow(10,Math.floor(Math.log10(m))),f=m/e;return (f<=1?1:f<=2?2:f<=2.5?2.5:f<=5?5:10)*e}
function sk(n){const a=Math.abs(n);return a>=1e9?(n/1e9).toFixed(a%1e9?1:0).replace('.',',')+' M':a>=1e6?(n/1e6).toFixed(a%1e6?1:0).replace('.',',')+' jt':a>=1e3?Math.round(n/1e3)+' rb':String(Math.round(n))}
function chart(arr,keys,names,lab,hiIdx){const mx=nice(Math.max(1,...arr.flatMap(a=>keys.map(k=>a[k]||0)))/4)*4;const tk=[4,3,2,1,0].map(i=>mx*i/4);
const many=arr.length>14;
return '<div class="ch"><div class="ya">'+tk.map(t=>'<span>'+sk(t)+'</span>').join('')+'</div><div class="pl"><div class="gl">'+tk.map(()=>'<i></i>').join('')+'</div><div class="cols'+(many?' many':'')+'">'+
arr.map((a,i)=>'<div class="col'+(i==hiIdx?' hi':'')+'" tabindex="0"><div class="bs">'+keys.map((k,j)=>'<i class="s'+j+'" style="height:'+((a[k]||0)/mx*100)+'%"></i>').join('')+'</div><div class="tip"><b>'+esc(a.label||a.bulan||dmy(a.tgl))+'</b>'+keys.map((k,j)=>'<div><em class="d s'+j+'"></em>'+esc(names[j])+': '+rp(a[k]||0)+'</div>').join('')+'</div><small>'+lab(a,i)+'</small></div>').join('')+
'</div></div></div>'+(keys.length>1?'<div class="lg2">'+names.map((n,j)=>'<span><em class="d s'+j+'"></em>'+esc(n)+'</span>').join('')+'</div>':'')}
function vbars(arr,key,lab){const td=new Date(Date.now()+7*3600e3).toISOString().slice(0,10);let hi=arr.findIndex(a=>a.tgl==td);if(hi<0){hi=arr.length-1;if(arr.length&&arr[0].tgl&&String(arr[0].tgl).length==10)for(let i=arr.length-1;i>=0;i--)if(arr[i][key]>0){hi=i;break}}
return chart(arr,[key],['Omzet'],lab,hi)}
function rings(arr,title){if(!arr||!arr.length)return '<div class="empty">Belum ada data.</div>';const T=arr.reduce((a,b)=>a+b.total,0)||1;const top=arr.slice(0,3),C=['#4361EE','#F87171','#9DB0FA'];
let svg='<svg viewBox="0 0 200 200" class="rg">';top.forEach((a,i)=>{const r=86-i*16,c=2*Math.PI*r,f=Math.max(a.total/T,0.01);
svg+='<circle cx="100" cy="100" r="'+r+'" fill="none" stroke="#EEF0F5" stroke-width="10"/><circle cx="100" cy="100" r="'+r+'" fill="none" stroke="'+C[i]+'" stroke-width="10" stroke-linecap="round" stroke-dasharray="'+(c*f*0.75)+' '+c+'" transform="rotate(135 100 100)"/>'});
svg+='<text x="100" y="98" text-anchor="middle" class="rv">'+esc(sk(T))+'</text><text x="100" y="118" text-anchor="middle" class="rl">'+esc(title)+'</text></svg>';
return '<div class="rgw">'+svg+'<div class="rleg">'+arr.slice(0,5).map((a,i)=>'<div><em class="d" style="background:'+(C[i]||'#C3C9D6')+'"></em><span>'+esc(a.nama)+'</span><b>'+rps(a.total)+'</b><em class="pc">'+Math.round(a.total/T*100)+'%</em></div>').join('')+'</div></div>'}
function bubbles(arr){if(!arr||!arr.length)return '<div class="empty">Belum ada data.</div>';const A=arr.slice(0,5),mx=A[0].total||1,R=62;const rr=A.map(a=>Math.max(20,Math.sqrt(a.total/mx)*R));
const P=[[0,0]],ang=[200,330,90,20];for(let i=1;i<A.length;i++){const d=rr[0]+rr[i]-6,t=ang[i-1]*Math.PI/180;P.push([Math.cos(t)*d,Math.sin(t)*d])}
const C=['#4361EE','#6C84F2','#9DB0FA','#C3CFFC','#DDE4FD'],TX=['#fff','#fff','#fff','#1A2233','#1A2233'];
let svg='<svg viewBox="-140 -95 280 190" class="bb">';A.map((a,i)=>i).reverse().forEach(i=>{svg+='<circle cx="'+P[i][0]+'" cy="'+P[i][1]+'" r="'+rr[i]+'" fill="'+C[i]+'" stroke="#fff" stroke-width="3"/>'+(rr[i]>=22?'<text x="'+P[i][0]+'" y="'+(P[i][1]+5)+'" text-anchor="middle" fill="'+TX[i]+'" style="font-size:'+(rr[i]>40?15:12)+'px;font-weight:700">'+esc(sk(A[i].total))+'</text>':'')});svg+='</svg>';
return '<div class="rgw">'+svg+'<div class="rleg">'+A.map((a,i)=>'<div><em class="d" style="background:'+C[i]+'"></em><span>'+esc(a.nama)+'</span><b>'+rps(a.total)+'</b></div>').join('')+'</div></div>'}
function chg(){if(!L||L.bulan=='semua'||!L.tren||L.tren.length<2)return '';const a=L.tren[L.tren.length-1].omzet,b=L.tren[L.tren.length-2].omzet;if(!b)return '';const p=(a-b)/b*100;return ' <em class="bdg '+(p>=0?'up':'dn')+'">'+(p>=0?'▲ ':'▼ ')+Math.abs(p).toFixed(p>-10&&p<10?1:0).replace('.',',')+'%</em> vs bulan lalu'}
function dok(inv){return '<button class="btn s" data-ei="'+esc(inv)+'">✏️ Edit item</button> <a class="btn s k" style="text-decoration:none;display:inline-block" target="_blank" rel="noopener" href="'+B+'/dok/'+encodeURIComponent(inv)+'/inv">🧾 Invoice</a> <a class="btn s k" style="text-decoration:none;display:inline-block" target="_blank" rel="noopener" href="'+B+'/dok/'+encodeURIComponent(inv)+'/sj">🚚 Surat Jalan</a> <a class="btn s k" style="text-decoration:none;display:inline-block" href="'+B+'/dok/'+encodeURIComponent(inv)+'/invtxt">📝 Inv teks</a> <a class="btn s k" style="text-decoration:none;display:inline-block" href="'+B+'/dok/'+encodeURIComponent(inv)+'/sjtxt">📝 SJ teks</a> <button class="btn s" style="background:var(--blu)" data-th="'+esc(inv)+'">📠 Thermal</button> <button class="btn s wa" data-wa="'+esc(inv)+'">📲 Invoice WA</button> <button class="btn s k" data-cat="'+esc(inv)+'">🗒️ Catatan</button> <button class="btn s k" data-tk="'+esc(inv)+'">📅 Tgl kirim</button>'}
function pill(k,telat){if(telat)return '<span class="pill p-telat">Lewat tempo</span>';return k=='belum'?'<span class="pill p-belum">Belum kontra bon</span>':k=='sudah'?'<span class="pill p-sudah">Sudah kontra bon</span>':'<span class="pill p-x">Tanpa kontra bon</span>'}

function renderRingkasan(){const r=L.ringkas;const a=[];const T=(ic,tx,tab,lab)=>a.push([ic,tx,tab,lab]);
if(PEND)T('🏭',PEND+' kiriman dari gudang nunggu persetujuan lu','gudang','Gudang');
if(r.web_menunggu)T('🌐',r.web_menunggu+' order dari web nunggu dipencet "Simpan" di Telegram','#web','Lihat');
if(r.belum_kirim)T('🚚',r.belum_kirim+' invoice belum dikirim','#kirim','Lihat');
if(r.belum_kontra_bon)T('📋',r.belum_kontra_bon+' invoice belum kontra bon','tagihan','Tagihan');
if((L.tagih||[]).length)T('📨',L.tagih.length+' customer waktunya ditagih · '+rp(L.tagih.reduce((a,t)=>a+t.total,0)),'tagihan','Tagihan');
if(r.telat)T('⏰',r.telat+' invoice lewat tempo · '+rp(r.total_telat),'tagihan','Tagihan');
if(r.komisi_belum)T('🤫',r.komisi_belum+' komisi belum dibayar · '+rp(r.komisi_belum_total),'tagihan','Tagihan');
if(r.po_telat)T('💸',r.po_telat+' PO supplier lewat jatuh tempo','utang','Utang');
if(r.stok_habis)T('🔴',r.stok_habis+' barang stoknya habis','stok','Stok');
if(r.stok_menipis)T('🟡',r.stok_menipis+' barang stoknya menipis','stok','Stok');
const todo=a.length?'<div class="todo"><h3>Yang perlu diurus</h3>'+a.map(x=>'<button data-go="'+x[2]+'"><span class="ic">'+x[0]+'</span><span class="tx">'+esc(x[1])+'</span><span class="go">'+x[3]+'</span></button>').join('')+'</div>'
:'<div class="todo clear"><h3>Semua beres 👍</h3><p>Gak ada yang perlu diurus sekarang.</p></div>';
let h='<div class="sec"><h2>Penjualan</h2><span>'+esc(L.bulan_label)+'</span></div><div class="cards">'+
card('Omzet',rps(r.omzet),'blu',r.jml_invoice+' invoice'+chg())+card('Laba kotor (perkiraan)',rps(r.laba_kotor),r.laba_kotor>=0?'grn':'red',(r.laba_lengkap?'dari harga beli':'harga beli belum lengkap')+(r.komisi_bulan?' · udah dipotong komisi '+rps(r.komisi_bulan):''))+
card('Udah dibayar',rps(r.lunas),'grn')+card('Belum dibayar',rps(r.belum_lunas),'amb')+'</div>'+'<div class="duo"><div class="dt">'+todo+'</div><div class="dc"><div class="box"><div class="bh">Omzet 6 bulan</div>'+chart(L.tren,['omzet'],['Omzet'],a=>esc(a.bulan),L.tren.length-1)+'</div></div></div>'+
'<div class="sec"><h2>Piutang & utang</h2><span>sampai hari ini</span></div><div class="cards">'+
card('Piutang customer',rps(r.total_piutang),'amb',r.jml_tagihan+' invoice')+card('Belum kontra bon',r.belum_kontra_bon,r.belum_kontra_bon?'red':'grn','invoice')+
card('Lewat tempo',rps(r.total_telat),r.telat?'red':'grn',r.telat+' invoice')+card('Utang supplier',rps(r.total_utang),'amb',r.jml_po_terbuka+' PO belum lunas')+'</div>'+
'<div class="sec"><h2>Kas</h2><span>'+esc(L.bulan_label)+'</span></div><div class="cards">'+
card('Kas masuk',rps(r.kas_masuk),'grn')+card('Kas keluar',rps(r.kas_keluar),'red')+card('Laba kas',rps(r.kas_laba),r.kas_laba>=0?'grn':'red')+card('Saldo kas',rps(r.saldo_kas),'blu','semua waktu')+'</div>';
h+='<h2>Kas masuk vs keluar</h2><div class="box">'+chart(L.tren,['kas_masuk','kas_keluar'],['Masuk','Keluar'],a=>esc(a.bulan),L.tren.length-1)+'</div>';
h+='<h2 id="web">🌐 Order web menunggu persetujuan</h2>'+(L.web_list.length?'<div class="box">'+L.web_list.map(w=>'<div>• <b>'+esc(w.nama)+'</b> — '+w.n_item+' item • '+esc(w.waktu)+'</div>').join('')+'<div class="mut" style="margin-top:6px">Klik ✅ Simpan di Telegram biar jadi invoice.</div></div>':'<div class="empty">Gak ada.</div>');
h+='<h2 id="kirim">🚚 Invoice belum dikirim</h2>'+(L.belum_kirim_list.length?'<div style="margin:6px 0"><button class="btn k" id="kirimAll">✅ Tandai SEMUA sudah dikirim ('+L.ringkas.belum_kirim+')</button></div><table><thead><tr><th>Invoice</th><th>Customer</th><th>Req. kirim</th></tr></thead><tbody>'+L.belum_kirim_list.map(o=>'<tr><td>'+esc(o.invoice)+'<br><small style="color:var(--mu)">'+dmy(o.tgl)+' • '+o.n_item+' item</small><div style="margin-top:4px">'+dok(o.invoice)+' <button class="btn s" data-kirim="'+esc(o.invoice)+'">✅ Sudah dikirim</button></div></td><td>'+esc(o.customer)+'</td><td>'+(o.kirim?esc(o.kirim):'-')+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Semua udah dikirim 🎉</div>');
document.getElementById('p_ringkasan').innerHTML=h}

function renderPenjualan(){const r=L.ringkas;let h='<div class="cards">'+card('Omzet '+esc(L.bulan_label),rps(r.omzet),'blu',chg().replace(/^ /,''))+card('Jumlah invoice',r.jml_invoice)+card('Rata-rata / invoice',rps(r.rata_invoice))+card('Estimasi laba kotor',rps(r.laba_kotor),'grn',r.laba_lengkap?'':'harga beli belum lengkap')+'</div>';
h+=L.bulan=='semua'?'<h2>Omzet per bulan</h2><div class="box">'+vbars(L.harian,'total',a=>esc(a.label||a.tgl))+'</div>':'<h2>Omzet per hari</h2><div class="box">'+vbars(L.harian,'total',a=>(+a.tgl.slice(8,10))%5==1||a.tgl.slice(8,10)=='31'?+a.tgl.slice(8,10):'')+'</div>';
h+='<div class="grid2"><div><h2>Customer teratas</h2><div class="box">'+bubbles(L.top_customer)+'</div></div>';
h+='<div><h2>Produk terlaris</h2><div class="box">'+rings(L.top_produk.map(p=>({nama:p.nama+' ('+fmt(p.qty)+' '+p.satuan+')',total:p.total})),'omzet produk')+'</div></div></div>';
h+='<h2>Per kategori</h2><div class="box">'+hbars(L.per_kategori)+'</div>';
h+='<h2>Daftar invoice bulan ini</h2>'+(L.invoice_bulan.length?'<table><thead><tr><th>Invoice</th><th>Customer</th><th class="n">Total</th><th>Pembayaran</th></tr></thead><tbody>'+L.invoice_bulan.map(o=>'<tr><td>'+esc(o.invoice)+'<br><small style="color:var(--mu)">'+dmy(o.tgl)+'</small><div style="margin-top:4px">'+dok(o.invoice)+'</div></td><td>'+esc(o.customer)+'</td><td class="n">'+rp(o.total)+'</td><td>'+(o.status=='Lunas'?'<span class="pill p-sudah">✅ Lunas</span>':'<span class="pill p-belum">Belum bayar</span>')+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Belum ada invoice bulan ini.</div>');
document.getElementById('p_penjualan').innerHTML=h}

function renderTagihan(){const r=L.ringkas;let h='';
const TG=L.tagih||[],TM=L.tagih_menunggu||[];
h+='<h2 style="margin-top:4px">📨 Waktunya ditagih <small class="mut" style="font-weight:600">('+(L.tagih_hari||14)+' hari setelah dikirim, belum lunas)</small></h2>';
h+=TG.length?TG.map(t=>'<div class="box"><div style="display:flex;justify-content:space-between;gap:8px;align-items:baseline;flex-wrap:wrap"><b style="font-size:16px">'+esc(t.nama)+'</b><b style="color:var(--red)">'+rp(t.total)+'</b></div>'+
'<div class="mut" style="margin:6px 0">'+t.invoices.map(o=>'<div>• '+esc(o.invoice)+' • dikirim '+dmy(o.kirim)+' • jatuh tempo <b style="color:var(--red)">'+dmy(o.jatuh)+'</b> • '+rp(o.total)+(o.tagih_tgl?' <span class="pill p-x">ditagih '+dmy(o.tagih_tgl)+'</span>':'')+'</div>').join('')+'</div>'+
'<div style="display:flex;gap:6px;flex-wrap:wrap"><a class="btn s" target="_blank" rel="noopener" href="'+B+'/surattagihan?k='+encodeURIComponent(t.kunci)+'">📄 Surat tagihan (PDF)</a></div></div>').join('')
:'<div class="empty">Belum ada yang jatuh tempo. Hitungan '+(L.tagih_hari||14)+' hari mulai dari invoice ditandai <b>Sudah dikirim</b>.</div>';
if(TM.length)h+='<details class="box" style="margin-top:8px"><summary><b>⏳ Segera jatuh tempo ('+TM.length+')</b></summary><div class="mut" style="margin-top:6px">'+TM.slice(0,40).map(o=>'<div>• '+esc(o.nama)+' • '+esc(o.invoice)+' • jatuh tempo '+dmy(o.jatuh)+' • '+rp(o.total)+'</div>').join('')+'</div></details>';
h+='<div class="box" style="border-color:rgba(92,225,255,.45)"><b>🔎 Cek transfer masuk</b><div class="mut">Ketik nominal transfer, gua cariin bon mana aja yang jumlahnya pas (termasuk yang udah ditandai lunas, biar ketahuan kalau ada yang kepencet).</div><div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px"><input id="tfn" placeholder="mis. 1.223.500 / 1,2jt" inputmode="decimal" style="flex:1;min-width:140px;padding:9px;border:1px solid var(--ln);border-radius:8px"><input id="tfc" placeholder="customer (boleh kosong)" style="flex:1;min-width:140px;padding:9px;border:1px solid var(--ln);border-radius:8px"><button class="btn" id="tfgo">Cek</button></div><div id="tfres"></div></div>'+'<div class="cards">'+card('Total piutang',rps(r.total_piutang),'amb',r.jml_tagihan+' invoice')+card('Belum kontra bon',r.belum_kontra_bon,r.belum_kontra_bon?'red':'grn')+card('Lewat tempo',rps(r.total_telat),r.telat?'red':'grn')+card('Umur >30 hari',rps(L.aging[3].total),L.aging[3].total?'red':'grn')+'</div>';
h+='<h2>🤫 Komisi jalur belakang</h2><div class="box">'+(L.komisi_setting.length?L.komisi_setting.map(k=>'<div>• '+esc(k.customer)+': <b>'+rp(k.rate)+'</b>/satuan'+(k.penerima?' → '+esc(k.penerima):'')+'</div>').join(''):'<div class="mut">Belum ada. Pasang lewat Telegram (chat pribadi): /komisi baso yen 100 Pak Andi</div>')+'</div>'+
(L.komisi_belum_list.length?'<table><thead><tr><th>Belum dibayar</th><th class="n">Komisi</th></tr></thead><tbody>'+L.komisi_belum_list.map(k=>'<tr><td><b>'+esc(k.penerima||'-')+'</b><br><small style="color:var(--mu)">'+esc(k.invoice)+' • '+esc(k.customer)+' • '+fmt(k.qty)+' × '+rp(k.rate)+'</small><div style="margin-top:4px"><button class="btn s" data-km="'+esc(k.invoice)+'" data-j="'+k.jumlah+'">✅ Sudah dibayar</button></div></td><td class="n">'+rp(k.jumlah)+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Semua komisi udah dibayar.</div>');
{const by={};L.tagihan.forEach(t=>{const k=t.customer.toLowerCase().replace(/[^a-z0-9]/g,'');(by[k]=by[k]||{nama:t.customer,inv:[],total:0}).inv.push(t);by[k].total+=t.total});
const C=Object.values(by).sort((a,b)=>b.total-a.total);
h+='<h2>📄 Rincian piutang per customer</h2>'+(C.length?C.map((c,ci)=>'<div class="box" data-cust="'+ci+'"><div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap"><b>'+esc(c.nama)+'</b><b>'+rp(c.total)+'</b></div><div class="mut">'+c.inv.length+' invoice belum lunas</div>'+
c.inv.slice().sort((a,b)=>a.tgl<b.tgl?-1:1).map(t=>'<label style="display:flex;gap:8px;align-items:center;padding:4px 0;border-bottom:1px solid var(--ln)"><input type="checkbox" class="pc" data-ci="'+ci+'" value="'+esc(t.invoice)+'" data-j="'+t.total+'"><span style="flex:1">'+esc(t.invoice)+' <small style="color:var(--mu)">'+dmy(t.tgl)+' • '+t.umur+' hari</small></span><span>'+rp(t.total)+'</span></label>').join('')+
'<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:8px"><button class="btn s" data-lb="'+ci+'">✅ Lunas yang dicentang</button><button class="btn s k" data-lball="'+ci+'">✅ Lunas semua ('+rp(c.total)+')</button><button class="btn s k" data-tf="'+ci+'">💸 Transfer sejumlah…</button><button class="btn s k" data-cr="'+ci+'">🖨️ Cetak rincian</button></div></div>').join(''):'<div class="empty">Gak ada piutang 🎉</div>');
window._PC=C}
h+='<h2>Umur piutang</h2><div class="box">'+hbars(L.aging)+'</div><h2>Piutang per customer</h2><div class="box">'+hbars(L.piutang_customer,'Gak ada piutang 🎉')+'</div>';
h+='<h2>Invoice belum lunas</h2>';
if(!L.tagihan.length)h+='<div class="empty">Semua invoice udah lunas 🎉</div>';else{
h+='<div style="margin:6px 0;display:flex;gap:6px;flex-wrap:wrap">'+(r.belum_kontra_bon?'<button class="btn" id="kbAll">✅ Semua yang belum → sudah kontra bon ('+r.belum_kontra_bon+')</button>':'')+'<button class="btn k" id="kbSel">Tandai yang dicentang saja</button></div><table><thead><tr><th></th><th>Invoice</th><th class="n">Total</th><th>Status</th></tr></thead><tbody>'+L.tagihan.map(t=>'<tr><td>'+(t.kontra_bon=='belum'?'<input type="checkbox" class="kbc" value="'+esc(t.invoice)+'">':'')+'</td><td><b>'+esc(t.customer)+'</b><br><small style="color:var(--mu)">'+esc(t.invoice)+' • '+dmy(t.tgl)+' • '+t.umur+' hari</small><div style="margin-top:4px;display:flex;gap:4px;flex-wrap:wrap">'+dok(t.invoice)+' <button class="btn s" data-lunas="'+esc(t.invoice)+'" data-n="'+esc(t.customer)+'" data-j="'+t.total+'">✅ Lunas</button></div></td><td class="n">'+rp(t.total)+'</td><td>'+pill(t.kontra_bon,t.telat)+(t.jadwal?'<br><small style="color:var(--mu)">'+(t.kontra_bon=='belum'?'jadwal ':'cek bayar ')+dmy(t.jadwal)+'</small>':'')+'</td></tr>').join('')+'</tbody></table>'}
document.getElementById('p_tagihan').innerHTML=h}

function renderUtang(){const r=L.ringkas;let h='<div class="cards">'+card('Total utang supplier',rps(r.total_utang),'amb')+card('PO terbuka',r.jml_po_terbuka)+card('PO lewat tempo',r.po_telat,r.po_telat?'red':'grn')+'</div>';
h+='<h2>Utang per supplier</h2><div class="box">'+hbars(L.utang_supplier,'Gak ada utang 🎉')+'</div><h2>PO yang belum lunas</h2>';
h+=L.po_terbuka.length?'<div style="margin:6px 0"><button class="btn" id="bayarSel">✅ Tandai yang dicentang: SUDAH DIBAYAR</button></div><table><thead><tr><th></th><th>PO</th><th class="n">Total</th><th>Jatuh tempo</th></tr></thead><tbody>'+L.po_terbuka.map(o=>'<tr><td><input type="checkbox" class="poc" value="'+esc(o.po)+'" data-j="'+o.total+'"></td><td><b>'+esc(o.supplier||'-')+'</b><br><small style="color:var(--mu)">'+esc(o.po)+' • '+dmy(o.tgl)+'</small><div style="margin-top:4px"><button class="btn s" data-bpo="'+esc(o.po)+'" data-n="'+esc(o.supplier)+'" data-j="'+o.total+'">✅ Sudah dibayar</button></div></td><td class="n">'+rp(o.total)+'</td><td>'+(o.jatuh_tempo?(o.telat?'<span class="pill p-telat">'+dmy(o.jatuh_tempo)+'</span>':dmy(o.jatuh_tempo)):'-')+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Semua PO udah lunas.</div>';
h+='<div class="mut" style="margin-top:8px">Klik "Sudah dibayar" → utang supplier berkurang, dicatat Kas Keluar, PO jadi Lunas. Bisa juga lewat Telegram: /bayarutang.</div>';
document.getElementById('p_utang').innerHTML=h}

function renderKas(){const r=L.ringkas;let h='<div class="cards">'+card('Kas masuk',rps(r.kas_masuk),'grn',esc(L.bulan_label))+card('Kas keluar',rps(r.kas_keluar),'red')+card('Laba/rugi kas',rps(r.kas_laba),r.kas_laba>=0?'grn':'red')+card('Saldo kas (semua)',rps(r.saldo_kas),'blu')+'</div>';
h+='<h2>Kas masuk per kategori</h2><div class="box">'+hbars(L.kas_masuk_kat)+'</div><h2>Kas keluar per kategori</h2><div class="box">'+hbars(L.kas_keluar_kat)+'</div><h2>Transaksi kas bulan ini</h2>';
h+=L.kas_list.length?'<table><thead><tr><th>Tanggal</th><th>Keterangan</th><th class="n">Jumlah</th></tr></thead><tbody>'+L.kas_list.map(k=>'<tr><td>'+dmy(k.tgl)+'</td><td>'+esc(k.kategori)+'<br><small style="color:var(--mu)">'+esc(k.ket)+'</small></td><td class="n" style="color:'+(k.jenis=='Masuk'?'var(--ok)':'var(--red)')+'">'+(k.jenis=='Masuk'?'+':'-')+rp(k.jumlah)+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Belum ada transaksi kas bulan ini.</div>';
document.getElementById('p_kas').innerHTML=h}

let CPER='semua';
let CDB=null;
async function dataCust(force){if(!CDB||force){try{const r=await (await fetch(B+'/forminvoice')).json();CDB=r.ok?r.customers:[]}catch(e){CDB=CDB||[]}}return CDB}
function custForm(c){c=c||{};return '<div class="fi cf"><label>Nama customer</label><input class="cfN" value="'+esc(c.nama||'')+'"'+(c.nama?' readonly style="background:var(--sf2)"':' placeholder="mis. Hanam"')+'>'+
'<div class="fg"><div><label>No HP <small>(boleh nyusul)</small></label><input class="cfH" inputmode="tel" value="'+esc(c.hp||'')+'"></div><div><label>Alamat <small>(boleh nyusul)</small></label><input class="cfA" value="'+esc(c.alamat||'')+'"></div></div>'+
'<div style="display:flex;gap:6px;margin-top:10px"><button class="btn s" data-cfsave>💾 Simpan</button><button class="btn s k" data-cfx>Batal</button></div></div>'}
async function drawCustDB(){const el=document.getElementById('cdb');if(!el)return;el.innerHTML='<div class="mut">Ngambil data...</div>';const D=await dataCust();
const q=(document.getElementById('cdbq')||{}).value||'';const ql=q.toLowerCase();const L2=D.filter(c=>c.nama.toLowerCase().includes(ql));const kosong=D.filter(c=>!c.alamat).length;
el.innerHTML=(kosong?'<div class="mut" style="margin:4px 0 8px">⚠️ '+kosong+' customer alamatnya belum ada</div>':'')+L2.slice(0,60).map(c=>'<div class="cdr"><div class="cdi"><b>'+esc(c.nama)+'</b><div class="mut">'+(c.hp?esc(c.hp):'<span style="color:var(--amb)">HP belum ada</span>')+' • '+(c.alamat?esc(c.alamat):'<span style="color:var(--amb)">alamat belum ada</span>')+'</div></div><button class="btn s k" data-cfe="'+esc(c.nama)+'">✏️ Edit</button></div><div class="cfslot"></div>').join('')+(L2.length>60?'<div class="mut">...ketik nama buat nyari</div>':'')+(!L2.length?'<div class="empty">Gak ketemu.</div>':'')}
let HARGA=null;
const HMAP={Harga_Jual:'jual',Harga_Beli:'beli',Supplier:'supplier',Stok_Min:'stok_min',Qty_Order:'qty_order'};
async function renderHarga(force){const P=document.getElementById('p_harga');
if(!HARGA||force){P.innerHTML='<div class="box">Lagi ambil price list...</div>';try{const r=await fetch(B+'/pricelist');const j=await r.json();if(!j.ok)throw 0;HARGA=j.items}catch(e){P.innerHTML='<div class="box">Gagal ambil price list. Coba refresh sebentar lagi.</div>';return}}
P.innerHTML='<div class="sec"><h2>Price List</h2><span>klik angka atau nama supplier buat ubah, langsung kesimpen</span></div><div class="box"><input type="search" id="hq" placeholder="cari nama / kode barang..." style="margin:0 0 8px;width:100%"><div id="hl"></div></div>';
const cols=[['jual','Harga_Jual','Harga jual'],['beli','Harga_Beli','Harga beli'],['supplier','Supplier','Supplier'],['stok_min','Stok_Min','Stok min'],['qty_order','Qty_Order','Qty order']];
const draw=()=>{const q=(document.getElementById('hq').value||'').toLowerCase();
const rows=HARGA.filter(i=>(i.nama+' '+i.code+' '+i.kategori+' '+i.deskripsi+' '+i.supplier).toLowerCase().includes(q));
document.getElementById('hl').innerHTML=rows.length?'<div style="overflow-x:auto"><table><thead><tr><th>Barang</th>'+cols.map(c=>'<th class="n">'+c[2]+'</th>').join('')+'</tr></thead><tbody>'+rows.map(i=>'<tr><td><b>'+esc(i.nama)+'</b><br><small style="color:var(--mu)">'+esc(i.code)+' • '+esc(i.kategori)+' • '+esc(i.satuan)+(i.deskripsi&&i.deskripsi!='POLOS'?' • '+esc(i.deskripsi):'')+'</small></td>'+cols.map(c=>'<td class="n"><input data-hc="'+esc(i.code)+'" data-hf="'+c[1]+'" value="'+esc(i[c[0]]||'')+'" style="width:'+(c[0]=='supplier'?'120px':'100px')+';text-align:'+(c[0]=='supplier'?'left':'right')+'"></td>').join('')+'</tr>').join('')+'</tbody></table></div>':'<div class="empty">Gak nemu barang itu.</div>';
};
draw();document.getElementById('hq').oninput=draw;
document.getElementById('hl').onchange=async e=>{const el=e.target;if(!el.dataset.hc)return;const code=el.dataset.hc,field=el.dataset.hf,v=el.value.trim();
el.style.borderColor='#F59E0B';
try{const r=await fetch(B+'/setharga',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:code,field:field,value:v})});const j=await r.json();
if(!j.ok){el.style.borderColor='#E5484D';alert(j.error||'Gagal simpan');return}
el.style.borderColor='#16A34A';const it=HARGA.find(x=>x.code==code);if(it){const k=HMAP[field];it[k]=v;if(k=='jual'||k=='beli'||k=='stok_min'||k=='qty_order'){it[k]=v?String(Math.round(+v.split('.').join('').replace(',','.'))):''}}
}catch(err){el.style.borderColor='#E5484D';alert('Gagal simpan, coba lagi.')}};
}
function renderCustomer(){const C=L.customers||[];let h='';
h+='<h2 style="margin-top:4px">📇 Data customer</h2><div class="box"><div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center"><button class="btn s" data-cfadd>➕ Tambah customer</button><input type="search" id="cdbq" placeholder="cari customer buat edit HP / alamat..." style="flex:1;min-width:180px;margin:0"></div><div id="cfnew"></div><div id="cdb" style="margin-top:8px"></div></div>';
h+='<h2>⚠️ Ditandai LUNAS 7 hari terakhir</h2><div class="mut" style="margin-bottom:4px">Cek di sini kalau ada yang kepencet lunas. Klik ↩️ buat balikin jadi belum lunas (Kas Masuk-nya ikut dihapus).</div>'+
((L.lunas_baru||[]).length?'<table><thead><tr><th>Invoice</th><th class="n">Total</th></tr></thead><tbody>'+L.lunas_baru.map(o=>'<tr><td><b>'+esc(o.customer)+'</b><br><small style="color:var(--mu)">'+esc(o.invoice)+' • invoice '+dmy(o.tgl)+' • <b>lunas '+dmy(o.bayar)+'</b>'+(o.via?' • lewat '+esc(o.via):'')+'</small><div style="margin-top:4px"><button class="btn s r" data-bl="'+esc(o.invoice)+'" data-n="'+esc(o.customer)+'" data-j="'+o.total+'">↩️ Batal lunas</button></div></td><td class="n">'+rp(o.total)+'</td></tr>').join('')+'</tbody></table>':'<div class="empty">Gak ada.</div>');
const per=CPER=='semua'||L.bulan=='semua'?'':L.bulan;
h+='<h2>👥 Per customer</h2><div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px"><button class="btn s '+(CPER=='semua'?'':'k')+'" data-cper="semua">Semua waktu</button>'+(L.bulan!='semua'?'<button class="btn s '+(CPER=='bulan'?'':'k')+'" data-cper="bulan">'+esc(L.bulan_label)+'</button>':'')+'</div><input type="search" id="ccari" placeholder="cari customer..."><div id="clist"></div>';
document.getElementById('p_customer').innerHTML=h;
const data=C.map(c=>{const inv=c.invoices.filter(o=>!per||o.tgl.startsWith(per));const tot=inv.reduce((a,o)=>a+o.total,0),bel=inv.filter(o=>o.status!='Lunas').reduce((a,o)=>a+o.total,0);
const brg={};inv.forEach(o=>o.items.forEach(it=>{const k=it.nama+'|'+it.satuan;(brg[k]=brg[k]||{nama:it.nama,sat:it.satuan,qty:0,sub:0});brg[k].qty+=it.qty;brg[k].sub+=it.sub}));
return {nama:c.nama,inv,tot,bel,brg:Object.values(brg).sort((a,b)=>b.sub-a.sub)}}).filter(c=>c.inv.length).sort((a,b)=>b.tot-a.tot);
const draw=()=>{const q=(document.getElementById('ccari').value||'').toLowerCase();
document.getElementById('clist').innerHTML=data.filter(c=>c.nama.toLowerCase().includes(q)).map(c=>'<details class="box" style="padding:0"><summary style="padding:10px 12px;cursor:pointer;list-style:none;display:flex;gap:8px;align-items:center"><span style="flex:1"><b>'+esc(c.nama)+'</b><br><small style="color:var(--mu)">'+c.inv.length+' invoice • '+c.inv.filter(o=>o.status=='Lunas').length+' lunas</small></span><span style="text-align:right"><b>'+rp(c.tot)+'</b><br>'+(c.bel>0?'<span class="pill p-belum">belum '+rps(c.bel)+'</span>':'<span class="pill p-sudah">lunas semua</span>')+'</span><span class="arw" style="color:var(--mu)">▾</span></summary>'+
'<div style="padding:0 12px 12px"><div class="cards">'+card('Total belanja',rps(c.tot),'blu',c.inv.length+' invoice')+card('Sudah bayar',rps(c.tot-c.bel),'grn')+card('Belum bayar',rps(c.bel),c.bel>0?'red':'grn')+'</div>'+
'<div style="font-weight:600;margin:8px 0 4px">📦 Barang yang dipesan</div>'+c.brg.map(b=>'<div class="hb"><div class="l" title="'+esc(b.nama)+'">'+esc(b.nama)+'</div><div class="v" style="min-width:auto">'+fmt(b.qty)+' '+esc(b.sat)+'</div><div class="v">'+rp(b.sub)+'</div></div>').join('')+
'<div style="font-weight:600;margin:10px 0 4px">🧾 Invoice</div>'+c.inv.map(o=>'<div style="padding:6px 0;border-bottom:1px solid var(--ln)"><div style="display:flex;gap:6px;align-items:center"><span>'+(o.status=='Lunas'?'✅':'⏳')+'</span><span style="flex:1"><b>'+esc(o.invoice)+'</b> <small style="color:var(--mu)">'+dmy(o.tgl)+'</small></span><b>'+rp(o.total)+'</b></div><div class="mut">'+esc(o.items.map(it=>it.nama+' x'+fmt(it.qty)+' '+it.satuan).join(', '))+'</div><div style="margin-top:4px">'+(o.status=='Lunas'?'<span class="pill p-sudah">Lunas '+dmy(o.bayar)+'</span> <button class="btn s r" data-bl="'+esc(o.invoice)+'" data-n="'+esc(c.nama)+'" data-j="'+o.total+'">↩️ Batal lunas</button>':'<span class="pill p-belum">Belum lunas</span> <button class="btn s" data-lunas="'+esc(o.invoice)+'" data-n="'+esc(c.nama)+'" data-j="'+o.total+'">✅ Lunas</button>')+' '+dok(o.invoice)+'</div></div>').join('')+'</div></details>').join('')||'<div class="empty">Gak ada data.</div>'};
draw();document.getElementById('ccari').oninput=draw;drawCustDB();document.getElementById('cdbq').oninput=()=>{clearTimeout(window._cq);window._cq=setTimeout(drawCustDB,200)}}
let MODE='';async function loadLap(){const bl=MODE||document.getElementById('bln').value;document.getElementById('semuaBln').style.background=MODE?'var(--blu)':'';document.getElementById('semuaBln').style.color=MODE?'#fff':'';try{const r=await fetch(B+'/laporan?bulan='+encodeURIComponent(bl));const j=await r.json();if(!j.ok)throw 0;L=j;if(!bl&&j.bulan!='semua')document.getElementById('bln').value=j.bulan;
renderRingkasan();renderPenjualan();renderTagihan();renderUtang();renderKas();renderCustomer()}catch(e){document.getElementById('p_ringkasan').innerHTML='<div class="box">Gagal ambil laporan. Coba refresh sebentar lagi (Google Sheets lagi sibuk).</div>'}}
document.getElementById('bln').onchange=()=>{MODE='';loadLap()};document.getElementById('semuaBln').onclick=()=>{MODE=MODE?'':'semua';loadLap()};
function cetak(all){const nm=(TABS.find(t=>t[0]==TAB)||['',''])[1];
document.getElementById('phinfo').textContent=(all?'Laporan lengkap':nm)+' — '+(L?L.bulan_label:'')+' • dicetak '+new Date().toLocaleString('id-ID');
document.body.classList.toggle('printall',!!all);setTimeout(()=>{window.print();setTimeout(()=>document.body.classList.remove('printall'),500)},100)}
document.getElementById('pr1').onclick=()=>cetak(false);document.getElementById('prAll').onclick=()=>cetak(true);

document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
if(b.dataset.kirim||b.id=='kirimAll'){const v=b.id=='kirimAll'?L.belum_kirim_all:[b.dataset.kirim];if(!confirm(b.id=='kirimAll'?'Tandai SEMUA '+v.length+' invoice sudah dikirim?':'Tandai '+v[0]+' sudah dikirim?'))return;b.disabled=true;const r=await (await fetch(B+'/kirim',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoices:v})})).json();if(!r.ok)alert('Gagal');loadLap();loadPend();return}
if(b.dataset.ubah){const v=prompt('Stok REAL '+b.dataset.nm+' sekarang berapa '+b.dataset.sat+'?\n(stok sistem: '+(b.dataset.st===''?'belum ada':b.dataset.st)+')',b.dataset.st);if(v===null||v.trim()==='')return;const n=/^\d{1,3}(\.\d{3})+$/.test(v.trim())?v.trim().replace(/\./g,''):v.trim();if(isNaN(parseFloat(n.replace(',','.')))||parseFloat(n.replace(',','.'))<0){alert('Angkanya salah');return}
b.disabled=true;const r=await (await fetch(B+'/setstok',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:b.dataset.ubah,qty:n})})).json();if(!r.ok)alert(r.error||'Gagal');loadStok();loadLap();return}
if(b.dataset.jh){if(!confirm('Jadikan angka-angka di kiriman ini STOK REAL sekarang? (stok barang-barang itu ditimpa jadi angka ini)'))return;b.disabled=true;const r=await (await fetch(B+'/jadihitung',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({batch:b.dataset.jh})})).json();if(r.ok){b.outerHTML='<span class="pill p-sudah">✅ Sudah jadi stok real</span>';alert('✅ '+r.n+' barang: stoknya sekarang ikut angka ini.')}else alert(r.error||'Gagal');loadStok();loadPend();return}
if(b.dataset.poall){const ids=b.dataset.poall.split(',');if(!confirm('Bikin PO otomatis buat '+ids.length+' permintaan? Supplier & harga beli diambil dari PriceList, PDF PO langsung dikirim ke Telegram.'))return;b.disabled=true;
const r=await (await fetch(B+'/popermintaan',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids})})).json();
const noSup=(r.gagal||[]).filter(g=>g.kurang=='supplier');
if(noSup.length){let sl=[];try{sl=(await (await fetch(B+'/suppliers')).json()).suppliers||[]}catch(e){}
for(const g of noSup){const s=prompt('Supplier buat "'+g.nama+'" belum diisi.\nKetik nama supplier-nya'+(sl.length?' (yang udah ada: '+sl.join(', ')+')':'')+':');
if(!s||!s.trim())continue;const semua=g.kategori&&confirm('Sekalian isi supplier "'+s.trim()+'" buat SEMUA barang kategori '+g.kategori+' yang supplier-nya masih kosong?');
await fetch(B+'/setsupplier',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({codes:[g.code],supplier:s.trim(),kategori:semua?g.kategori:''})})}
const r2=await (await fetch(B+'/popermintaan',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids:noSup.map(g=>g.id)})})).json();
r.pos=(r.pos||[]).concat(r2.pos||[]);r.gagal=(r.gagal||[]).filter(g=>g.kurang!='supplier').concat(r2.gagal||[])}
let m=(r.pos||[]).map(p=>'✅ '+p.no_po+' → '+p.supplier+' ('+rp(p.total)+')').join('\n');if((r.gagal||[]).length)m+=(m?'\n\n':'')+'⚠️ Belum bisa dibikinin PO:\n'+r.gagal.map(g=>'• '+g.nama+' — '+g.alasan).join('\n')+'\n\nLengkapi kolom Supplier / Harga_Beli di PriceList, lalu klik Buat PO lagi.';
alert(m||'Gak ada yang diproses (mungkin udah dibikin PO).');loadPend();return}
if(b.dataset.lb!==undefined||b.dataset.lball!==undefined){const ci=b.dataset.lb!==undefined?b.dataset.lb:b.dataset.lball;const c=window._PC[ci];
const v=b.dataset.lball!==undefined?c.inv.map(t=>t.invoice):[...document.querySelectorAll('.pc[data-ci="'+ci+'"]:checked')].map(x=>x.value);
if(!v.length){alert('Centang dulu invoice yang dibayar.');return}const tot=c.inv.filter(t=>v.includes(t.invoice)).reduce((a,t)=>a+t.total,0);
if(!confirm('Tandai LUNAS '+v.length+' invoice '+c.nama+' = '+rp(tot)+'?\nOtomatis dicatat Kas Masuk.'))return;b.disabled=true;
const r=await (await fetch(B+'/lunasbanyak',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoices:v})})).json();alert(r.ok?'✅ '+r.n+' invoice lunas, '+rp(r.total)+' masuk Kas.':'Gagal');loadLap();return}
if(b.dataset.tf!==undefined){const c=window._PC[b.dataset.tf];let s=prompt('Berapa yang ditransfer '+c.nama+'? (mis. 5.000.000 atau 5jt)');if(!s)return;s=s.toLowerCase().replace(/rp|\s/g,'');
let n=/jt|juta/.test(s)?parseFloat(s.replace(',','.'))*1e6:/rb|ribu|k$/.test(s)?parseFloat(s.replace(',','.'))*1e3:parseFloat(s.replace(/[.,]/g,''));if(!(n>0)){alert('Nominal salah');return}
let sisa=n;document.querySelectorAll('.pc[data-ci="'+b.dataset.tf+'"]').forEach(x=>x.checked=false);
c.inv.slice().sort((a,b)=>a.tgl<b.tgl?-1:1).forEach(t=>{if(t.total<=sisa+0.5){sisa-=t.total;const x=document.querySelector('.pc[data-ci="'+b.dataset.tf+'"][value="'+t.invoice+'"]');if(x)x.checked=true}});
alert(sisa>=n?'Nominal belum cukup buat 1 invoice pun.':'☑️ Udah dicentang invoice terlama yang pas sama '+rp(n)+'.'+(sisa>0.5?'\n⚠️ Sisa '+rp(sisa)+' gak pas — cek lagi.':'\n✅ Pas!')+'\nCek centangnya, terus klik "Lunas yang dicentang".');return}
if(b.dataset.cr!==undefined){const c=window._PC[b.dataset.cr];const w=window.open('','_blank');if(!w){alert('Izinkan pop-up buat cetak');return}
w.document.write('<html><head><meta charset="utf-8"><title>Rincian '+esc(c.nama)+'</title><style>body{font:14px system-ui,sans-serif;margin:24px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:6px 8px;text-align:left}td.n,th.n{text-align:right}h2,h3{margin:4px 0}</style></head><body><h2>'+esc(document.title.indexOf('Dashboard')>=0?'__BIZ__':'__BIZ__')+'</h2><h3>Rincian tagihan: '+esc(c.nama)+'</h3><div>Per '+new Date().toLocaleDateString('id-ID')+'</div><br><table><tr><th>No</th><th>Invoice</th><th>Tanggal</th><th class="n">Jumlah</th></tr>'+
c.inv.slice().sort((a,b)=>a.tgl<b.tgl?-1:1).map((t,i)=>'<tr><td>'+(i+1)+'</td><td>'+esc(t.invoice)+'</td><td>'+dmy(t.tgl)+'</td><td class="n">'+rp(t.total)+'</td></tr>').join('')+'<tr><th colspan="3">TOTAL</th><th class="n">'+rp(c.total)+'</th></tr></table></body></html>');w.document.close();setTimeout(()=>w.print(),300);return}
if(b.dataset.bl){if(!confirm('Balikin '+b.dataset.bl+' ('+b.dataset.n+', '+rp(+b.dataset.j)+') jadi BELUM LUNAS?\nCatatan Kas Masuk-nya dihapus & pengingat tagihan dipasang lagi.'))return;b.disabled=true;
const r=await (await fetch(B+'/batallunas',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoice:b.dataset.bl})})).json();alert(r.ok?'↩️ '+b.dataset.bl+' balik jadi belum lunas.':'Gagal');loadLap();return}
if(b.id=='tfgo'){const n=document.getElementById('tfn').value.trim();if(!n){alert('Isi nominalnya dulu');return}b.disabled=true;
const r=await (await fetch(B+'/cektransfer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nominal:n,customer:document.getElementById('tfc').value})})).json();b.disabled=false;
const box=document.getElementById('tfres');if(!r.ok){box.innerHTML='<div class="empty">'+esc(r.error||'Gagal')+'</div>';return}
const H=(r.pas&&r.pas.length)?r.pas:(r.mirip||[]);
if(!H.length){box.innerHTML='<div class="empty">Gak ketemu kombinasi bon yang pas sama '+rp(r.nominal)+'. Mungkin ada potongan/biaya transfer atau bayar sebagian.</div>';return}
box.innerHTML='<div class="mut" style="margin:8px 0 4px">'+(r.pas&&r.pas.length?'✅ Pas '+rp(r.nominal)+':':'Gak ada yang pas persis, yang paling mirip:')+'</div>'+H.map((m,i)=>'<div class="box"><b>'+(i+1)+'. '+esc(m.customer)+'</b> — '+m.invoices.length+' bon = '+rp(m.invoices.reduce((a,o)=>a+o.total,0))+(m.selisih?' <span class="pill p-telat">selisih '+rp(Math.abs(m.selisih))+'</span>':'')+
m.invoices.map(o=>'<div>• '+esc(o.invoice)+' <small style="color:var(--mu)">'+dmy(o.tgl)+'</small> '+rp(o.total)+' — '+(o.status=='Lunas'?'<b style="color:var(--amb)">⚠️ udah ditandai lunas '+dmy(o.bayar)+'</b>':'belum lunas')+'</div>').join('')+
(m.sudah.length&&m.belum.length?'<div class="mut">↳ sebagian udah lunas duluan — cek, mungkin ada yang kepencet</div>':m.sudah.length?'<div class="mut">↳ semua udah ditandai lunas</div>':'')+
(m.belum.length?'<div style="margin-top:6px"><button class="btn s" data-tfl="'+esc(m.belum.join(','))+'">✅ Lunasin '+m.belum.length+' bon yang belum</button></div>':'')+'</div>').join('')+(H.length>1?'<div class="mut">Ada beberapa kemungkinan — pilih yang sesuai bukti transfer.</div>':'');return}
if(b.dataset.tfl){const v=b.dataset.tfl.split(',');if(!confirm('Tandai LUNAS: '+v.join(', ')+'?'))return;b.disabled=true;const r=await (await fetch(B+'/lunasbanyak',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoices:v})})).json();alert(r.ok?'✅ '+r.n+' bon lunas ('+rp(r.total)+').':'Gagal');loadLap();return}
if(b.dataset.cper){CPER=b.dataset.cper;renderCustomer();return}
if(b.dataset.bpo||b.id=='bayarSel'){const v=b.id=='bayarSel'?[...document.querySelectorAll('.poc:checked')].map(x=>x.value):[b.dataset.bpo];
if(!v.length){alert('Centang dulu PO yang udah dibayar.');return}const tot=b.id=='bayarSel'?[...document.querySelectorAll('.poc:checked')].reduce((a,x)=>a+(+x.dataset.j),0):+b.dataset.j;
if(!confirm('Tandai '+v.length+' PO SUDAH DIBAYAR = '+rp(tot)+'?\n'+v.join(', ')+'\n\nUtang supplier berkurang & dicatat Kas Keluar.'))return;b.disabled=true;
const r=await (await fetch(B+'/bayarpo',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pos:v})})).json();
alert(r.ok&&r.hasil.length?'✅ '+r.hasil.map(h=>h.po+' '+h.supplier+' '+rp(h.total)).join('\n'):'Gak ada yang diproses (mungkin udah lunas).');loadLap();return}
if(b.dataset.tpo){const p=(window._POB||[]).find(x=>x.po==b.dataset.tpo);const box=document.getElementById('tpo_'+p.po);if(box.innerHTML){box.innerHTML='';return}
box.innerHTML='<div class="mut" style="margin:10px 0 4px">Isi jumlah yang <b>datang sekarang</b> (angka awal = sisa). Isi 0 kalau belum datang. Langsung masuk stok.</div>'+p.items.map((it,i)=>{const isBal=it.unit=='bal';
const opts=(it.kandidat||[]).map(k=>'<option value="'+esc(k.code)+'">'+esc(k.nama)+'</option>').join('')+D.map(x=>'<option value="'+esc(x.code)+'">'+esc(x.nama)+'</option>').join('');
return '<div class="tpr"><div class="tpn">'+esc(it.nama)+(it.code?'':'<select data-ti="'+i+'"><option value="">— pilih barang di stok —</option>'+opts+'</select>')+'</div><input data-tq="'+i+'" inputmode="decimal" value="'+String(it.sisa>0?it.sisa:0).replace('.',',')+'"><span class="tps">'+esc(isBal?'bal':(it.satuan_stok||it.satuan))+'</span></div>'}).join('')+
'<input data-tc placeholder="Catatan (boleh kosong)" style="width:100%;padding:10px;margin:8px 0;border:1px solid var(--ln2)"><button class="btn" data-tgo="'+esc(p.po)+'">✅ Simpan, masuk stok</button>';return}
if(b.dataset.tgo){const p=(window._POB||[]).find(x=>x.po==b.dataset.tgo);const box=document.getElementById('tpo_'+p.po);const E=[];let err='';
p.items.forEach((it,i)=>{const q=box.querySelector('[data-tq="'+i+'"]').value.trim();const sel=box.querySelector('[data-ti="'+i+'"]');const code=it.code||(sel?sel.value:'');const n=parseFloat(q.replace(/\./g,'').replace(',','.'))||0;
if(n>0&&!code)err='Pilih dulu barangnya buat: '+it.nama;if(n>0)E.push({nama:it.nama,code,qty:n,unit:it.unit})});
if(err){alert(err);return}if(!E.length){alert('Isi dulu jumlah yang datang.');return}
if(!confirm('Masukin ke stok?\n'+E.map(e=>'• '+e.nama+': '+fmt(e.qty)).join('\n')))return;b.disabled=true;
const r=await (await fetch(B+'/terimapo',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({po:p.po,entries:E,catatan:(box.querySelector('[data-tc]')||{}).value||''})})).json();
alert(r.ok?'✅ '+r.n+' barang masuk stok.':(r.error||'Gagal'));b.disabled=false;loadStok();loadPend();loadLap();return}
if(b.dataset.wa){const inv=b.dataset.wa,url=B+'/dok/'+encodeURIComponent(inv)+'/wa';const old=b.textContent;b.disabled=true;b.textContent='Nyiapin...';
try{const bl=await (await fetch(url,{cache:'no-store'})).blob();const f=new File([bl],inv+'.jpg',{type:'image/jpeg'});
if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f],title:'Invoice '+inv})}catch(e){}}
else{const a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download=inv+'.jpg';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>window.open(url,'_blank'),300)}}
catch(e){window.open(url,'_blank')}b.disabled=false;b.textContent=old;return}
if(b.dataset.cfadd!==undefined){const s=document.getElementById('cfnew');s.innerHTML=s.innerHTML?'':custForm();const i=s.querySelector('.cfN');i&&i.focus();return}
if(b.dataset.cfe){const slot=b.closest('.cdr').nextElementSibling;if(slot.innerHTML){slot.innerHTML='';return}const c=(CDB||[]).find(x=>x.nama==b.dataset.cfe)||{nama:b.dataset.cfe};slot.innerHTML=custForm(c);return}
if(b.dataset.cfx!==undefined){b.closest('.cf').remove();return}
if(b.dataset.cfsave!==undefined){const f=b.closest('.cf');const nama=f.querySelector('.cfN').value.trim();if(!nama){alert('Isi nama customer dulu.');return}b.disabled=true;
const r=await (await fetch(B+'/customer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nama,hp:f.querySelector('.cfH').value,alamat:f.querySelector('.cfA').value})})).json();
if(!r.ok){alert(r.error||'Gagal');b.disabled=false;return}alert(r.baru?'✅ Customer '+nama+' ditambahin.':'✅ Data '+nama+' disimpan'+(r.n_invoice?' + '+r.n_invoice+' invoice belum lunas ikut keupdate.':'.'));
f.remove();FI=null;await dataCust(true);drawCustDB();return}
if(b.dataset.ei){const inv=b.dataset.ei;const nx=b.nextElementSibling;if(nx&&nx.classList.contains('eibox')){nx.remove();return}
let j;try{j=await (await fetch(B+'/itemsinv?inv='+encodeURIComponent(inv))).json()}catch(e){j={}}
if(!j.ok){alert(j.error||'Gagal ambil item');return}
if(j.status=='Lunas'){alert('Invoice ini udah LUNAS. Batal lunas dulu baru bisa diedit.');return}
if(j.status=='Batal'){alert('Invoice ini udah dibatalin.');return}
const d=document.createElement('div');d.className='eibox box';d.style.marginTop='8px';
d.innerHTML='<b>✏️ Edit item '+esc(inv)+'</b><div style="overflow-x:auto"><table style="margin-top:6px"><thead><tr><th>Barang</th><th class="n">Qty</th><th class="n">Harga satuan</th></tr></thead><tbody>'+j.items.map(it=>'<tr data-c="'+esc(it.code)+'"><td>'+esc(it.nama)+'<br><small class="mut">'+esc(it.satuan)+'</small></td><td class="n"><input class="eq" inputmode="decimal" value="'+it.qty+'" style="width:90px;text-align:right;margin:0"></td><td class="n"><input class="eh" inputmode="decimal" value="'+it.harga+'" style="width:110px;text-align:right;margin:0"></td></tr>').join('')+'</tbody></table></div><div style="margin-top:8px;display:flex;gap:6px;flex-wrap:wrap"><button class="btn s" data-eis="'+esc(inv)+'">💾 Simpan</button><button class="btn s k" data-eix="1">Tutup</button></div><div class="mut" style="margin-top:4px">Ganti jenis barang atau hapus barang tetap lewat Telegram.</div>';
b.after(d);return}
if(b.dataset.eix){b.closest('.eibox').remove();return}
if(b.dataset.eis){const inv=b.dataset.eis,d=b.closest('.eibox');const num=s=>{s=String(s).trim().replace(/\s/g,'');if(/^\d{1,3}(\.\d{3})+$/.test(s))s=s.split('.').join('');return s===''?NaN:+s.replace(',','.')};
const items=[...d.querySelectorAll('tr[data-c]')].map(tr=>({code:tr.dataset.c,qty:num(tr.querySelector('.eq').value),harga:num(tr.querySelector('.eh').value)}));
if(items.some(i=>!(i.qty>0)||isNaN(i.harga)||i.harga<0)){alert('Qty harus lebih dari 0 dan harga gak boleh kosong.');return}
b.disabled=true;let r;try{r=await (await fetch(B+'/edititem',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoice:inv,items:items})})).json()}catch(e){r={}}
b.disabled=false;if(!r.ok){alert(r.error||'Gagal simpan');return}
alert(r.n?'✅ '+inv+' udah diupdate ('+r.n+' barang). Buka lagi Invoice / Surat Jalan buat cetak ulang.':'Gak ada yang berubah.');d.remove();loadLap();return}
if(b.dataset.tk){const inv=b.dataset.tk;const nx=b.nextElementSibling;if(nx&&nx.classList.contains('tkbox')){nx.remove();return}
let cur='';try{cur=(await (await fetch(B+'/catatan?inv='+encodeURIComponent(inv))).json()).tgl_kirim||''}catch(e){}
const iso=/^\d{4}-\d{2}-\d{2}$/.test(cur)?cur:'';const sp=document.createElement('span');sp.className='tkbox';
sp.innerHTML=(cur&&!iso?'<small class="mut">sekarang: '+esc(cur)+' </small>':'')+'<input type="date" value="'+iso+'"> <button class="btn s" data-tks="'+esc(inv)+'">Simpan</button> <button class="btn s k" data-tkx="'+esc(inv)+'">Kosongin</button>';b.after(sp);return}
if(b.dataset.tks||b.dataset.tkx){const inv=b.dataset.tks||b.dataset.tkx;const sp=b.closest('.tkbox');const v=b.dataset.tks?sp.querySelector('input').value:'';if(b.dataset.tks&&!v){alert('Pilih tanggalnya dulu.');return}
b.disabled=true;const r=await (await fetch(B+'/tglkirim',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoice:inv,tgl:v})})).json();
alert(r.ok?(v?'✅ Tanggal kirim '+inv+' jadi '+dmy(v)+'. Cetak ulang biar keliatan.':'✅ Tanggal kirim '+inv+' dikosongin.'):(r.error||'Gagal'));sp.remove();loadLap();return}
if(b.dataset.cat){const inv=b.dataset.cat;let cur='';try{cur=(await (await fetch(B+'/catatan?inv='+encodeURIComponent(inv))).json()).catatan||''}catch(e){}
const v=prompt('Catatan buat '+inv+' (ikut kecetak di invoice & surat jalan).\nKosongin buat hapus:',cur);if(v===null)return;
const r=await (await fetch(B+'/catatan',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoice:inv,catatan:v})})).json();alert(r.ok?'✅ Catatan disimpan. Cetak ulang invoice / surat jalan biar keliatan.':'Gagal nyimpen catatan');return}
if(b.dataset.go){const g=b.dataset.go;if(g[0]=='#'){const el=document.querySelector(g);el&&el.scrollIntoView({behavior:'smooth',block:'start'})}else{showTab(g);scrollTo(0,0)}return}
if(b.dataset.hid){try{const h=JSON.parse(localStorage.getItem('hid_setuju')||'[]');h.push(b.dataset.hid);localStorage.setItem('hid_setuju',JSON.stringify(h.slice(-200)))}catch(e){}b.closest('.box').remove();return}
if(b.dataset.km){if(!confirm('Komisi '+b.dataset.km+' ('+rp(+b.dataset.j)+') sudah dibayar? Otomatis dicatat Kas Keluar.'))return;b.disabled=true;const r=await (await fetch(B+'/bayarkomisi',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoice:b.dataset.km})})).json();if(!r.ok)alert(r.error||'Gagal');loadLap();return}
if(b.dataset.tutup){if(!confirm('Tutup '+b.dataset.tutup+'? Sisa barang dianggap gak dikirim & PO hilang dari daftar staff.'))return;b.disabled=true;await fetch(B+'/tutuppo',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({po:b.dataset.tutup})});loadPend();return}
if(b.dataset.th){cetakThermal(B+'/struk/'+encodeURIComponent(b.dataset.th),b);return}
if(b.id=='kbSel'||b.id=='kbAll'){const v=b.id=='kbAll'?L.tagihan.filter(t=>t.kontra_bon=='belum').map(t=>t.invoice):[...document.querySelectorAll('.kbc:checked')].map(x=>x.value);if(!v.length){alert('Centang dulu invoice yang udah di-kontra bon.');return}
if(!confirm('Tandai '+v.length+' invoice sudah kontra bon?'))return;b.disabled=true;const r=await (await fetch(B+'/kontrabon',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoices:v})})).json();alert(r.ok?'✅ '+r.n+' invoice ditandai sudah kontra bon.':'Gagal');loadLap()}
if(b.dataset.lunas){if(!confirm('Tandai '+b.dataset.lunas+' ('+b.dataset.n+', '+rp(+b.dataset.j)+') LUNAS? Otomatis masuk Kas.'))return;b.disabled=true;const r=await (await fetch(B+'/lunas',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({invoice:b.dataset.lunas})})).json();alert(r.ok?'✅ Lunas '+rp(r.total)+' & dicatat ke Kas.':(r.error||'Gagal'));loadLap()}
if(b.dataset.b){if(!confirm(b.dataset.a=='1'?'Setujui pengajuan ini? Stok akan berubah.':'Tolak pengajuan ini?'))return;b.disabled=true;await fetch(B+'/decide',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({batch:b.dataset.b,approve:b.dataset.a=='1'})});loadStok();loadPend()}
if(b.dataset.q){b.disabled=true;await fetch(B+'/permintaan',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:b.dataset.q,status:'Selesai'})});loadPend()}});


/* ---------- buat invoice ---------- */
let FI=null,HK={},BR=[],BI=null;
const pnum=v=>{v=String(v||'').trim().replace(/\s|rp/gi,'');if(/^\d{1,3}(\.\d{3})+(,\d+)?$/.test(v))v=v.replace(/\./g,'').replace(',','.');else v=v.replace(',','.');const n=parseFloat(v);return isNaN(n)?0:n};
async function renderBuat(){const P=document.getElementById('p_buat');
if(BI){P.innerHTML='<div class="box" style="text-align:center;padding:26px 16px"><div style="font-size:40px">✅</div><h2 style="margin:6px 0">'+esc(BI.inv)+' tersimpan</h2><div class="mut" style="margin-bottom:14px">'+esc(BI.nama)+' • '+rp(BI.tot)+'</div><div style="display:flex;gap:6px;flex-wrap:wrap;justify-content:center">'+dok(BI.inv)+'</div><div style="margin-top:16px"><button class="btn" id="biLagi">➕ Bikin invoice lagi</button></div></div>';
document.getElementById('biLagi').onclick=()=>{BI=null;BR=[];renderBuat()};return}
if(!FI){P.innerHTML='<div class="empty">Ngambil data customer & barang...</div>';try{FI=await (await fetch(B+'/forminvoice')).json()}catch(e){FI=null}if(!FI||!FI.ok){FI=null;P.innerHTML='<div class="empty">Gagal ambil data, coba refresh.</div>';return}}
if(!BR.length)BR=[{}];
const today=new Date(Date.now()+7*3600e3).toISOString().slice(0,10);
P.innerHTML='<h2 style="margin-top:4px">Order baru / PO customer</h2><div class="mut" style="margin:-4px 2px 10px">Abis disimpan otomatis jadi invoice + surat jalan. Alamat, HP & tanggal kirim boleh nyusul.</div><div class="box fi">'+
'<label>Customer</label><input id="fiN" list="fiCL" placeholder="ketik nama customer..." autocomplete="off"><datalist id="fiCL">'+FI.customers.map(c=>'<option value="'+esc(c.nama)+'">').join('')+'</datalist>'+
'<div id="fiHK" class="mut" style="margin:2px 0 6px"></div>'+
'<div class="fg"><div><label>No HP</label><input id="fiH" inputmode="tel"></div><div><label>Kirim / ambil</label><select id="fiM"><option>Kirim</option><option>Ambil</option></select></div></div>'+
'<label>Alamat</label><input id="fiA">'+
'<div class="fg"><div><label>No. PO customer</label><input id="fiPO"></div><div><label>Tanggal kirim <small>(kalau ada)</small></label><input id="fiTK" type="date"></div></div>'+
'<label>Catatan <small>(ikut kecetak di invoice & surat jalan, boleh kosong)</small></label><textarea id="fiC" rows="2" maxlength="200" placeholder="mis. barang dikirim 2x / pembayaran tempo 30 hari"></textarea>'+
'<div class="fg"><div><label>Tanggal invoice</label><input id="fiT" type="date" value="'+today+'"></div><div><label>Ongkir</label><input id="fiO" inputmode="numeric" placeholder="0"></div></div></div>'+
'<h2>Barang</h2><datalist id="fiBL">'+FI.barang.map(b=>'<option value="'+esc(b.nama)+' ['+esc(b.code)+']">').join('')+'</datalist><div id="fiRows"></div>'+
'<button class="btn k" id="fiAdd" style="margin-top:4px">➕ Tambah barang</button>'+
'<div class="fitot"><span>Total</span><b id="fiTot">Rp0</b></div><button class="btn" id="fiGo" style="width:100%;padding:14px;font-size:16px">💾 Simpan order</button><div class="mut" style="margin-top:8px;text-align:center">Abis disimpan bisa langsung cetak invoice & surat jalan.</div>';
const $=id=>document.getElementById(id);
const rows=()=>{$('fiRows').innerHTML=BR.map((r,i)=>'<div class="box fir" data-r="'+i+'"><div class="firh"><input class="fb" data-i="'+i+'" list="fiBL" placeholder="cari barang (nama / ukuran)..." value="'+esc(r.label||'')+'" autocomplete="off"><button class="btn s k" data-del="'+i+'" title="Hapus">✕</button></div>'+
'<div class="mut fiinfo" style="margin:2px 0 4px">'+info(r)+'</div>'+
'<div class="fg3"><div><label>Jumlah</label><input class="fq" data-i="'+i+'" inputmode="decimal" value="'+esc(r.qty||'')+'"></div><div><label>Satuan</label><input class="fs" data-i="'+i+'" value="'+esc(r.satuan||'')+'"></div><div><label>Harga / satuan</label><input class="fh" data-i="'+i+'" inputmode="numeric" value="'+(r.harga!=null&&r.harga!==''?esc(String(r.harga)):'')+'"></div></div><div class="fisub">'+rp(pnum(r.qty)*pnum(r.harga))+'</div></div>').join('');tot()};
const info=r=>r.code?esc(r.code)+(r.stok!=null?' • stok '+fmt(r.stok)+' '+esc(r.satuan):'')+(r.khusus?' • <b style="color:var(--blu)">harga khusus customer</b>':''):'';
const upd=i=>{const el=document.querySelector('.fir[data-r="'+i+'"]');if(!el)return;const r=BR[i];el.querySelector('.fiinfo').innerHTML=info(r);el.querySelector('.fs').value=r.satuan||'';el.querySelector('.fh').value=(r.harga!=null&&r.harga!=='')?r.harga:'';tot()};
const tot=()=>{const t=BR.reduce((a,r)=>a+pnum(r.qty)*pnum(r.harga),0)+pnum($('fiO').value);$('fiTot').textContent=rp(t);document.querySelectorAll('.fir').forEach(el=>{const r=BR[+el.dataset.r];el.querySelector('.fisub').textContent=rp(pnum(r.qty)*pnum(r.harga))})};
const pilih=(i,val)=>{const m=/\[([^\]]+)\]\s*$/.exec(val);const b=m&&FI.barang.find(x=>x.code==m[1]);const r=BR[i];r.label=val;
if(r._v===val)return;r._v=val;if(b){r.code=b.code;r.nama=b.nama;r.satuan=b.satuan;r.kategori=b.kategori;r.stok=b.stok;const hk=HK[b.code.toUpperCase()];r.khusus=!!hk;r.harga=hk||b.harga||''}else{r.code='';r.nama=val;r.khusus=false;r.stok=null}upd(i)};
const cust=async()=>{const n=$('fiN').value.trim();const c=FI.customers.find(x=>x.nama.toLowerCase()==n.toLowerCase());if(c){$('fiN').value=c.nama;if(!$('fiH').value)$('fiH').value=c.hp;if(!$('fiA').value)$('fiA').value=c.alamat}
HK={};$('fiHK').textContent='';if(!n)return;try{const r=await (await fetch(B+'/hargacust?nama='+encodeURIComponent(n))).json();HK=r.harga||{}}catch(e){}
const k=Object.keys(HK).length;$('fiHK').innerHTML=c?(k?'✅ Customer lama • <b>'+k+' harga khusus</b> dipakai otomatis':'✅ Customer lama'):'🆕 Customer baru — otomatis disimpan';
BR.forEach((r,i)=>{if(r.code){const hk=HK[r.code.toUpperCase()];if(hk){r.harga=hk;r.khusus=true}else if(r.khusus){const b=FI.barang.find(x=>x.code==r.code);r.harga=b?b.harga:r.harga;r.khusus=false}upd(i)}})};
$('fiN').addEventListener('change',cust);$('fiO').addEventListener('input',tot);
$('fiRows').addEventListener('change',e=>{if(e.target.classList.contains('fb'))pilih(+e.target.dataset.i,e.target.value)});
$('fiRows').addEventListener('input',e=>{const i=e.target.dataset.i;if(i===undefined)return;const r=BR[+i];if(e.target.classList.contains('fq'))r.qty=e.target.value;else if(e.target.classList.contains('fh'))r.harga=e.target.value;else if(e.target.classList.contains('fs'))r.satuan=e.target.value;else return;tot()});
$('fiRows').addEventListener('click',e=>{const d=e.target.closest('[data-del]');if(!d)return;BR.splice(+d.dataset.del,1);if(!BR.length)BR=[{}];rows()});
$('fiAdd').onclick=()=>{BR.push({});rows();const x=document.querySelectorAll('.fb');x[x.length-1].focus()};
$('fiGo').onclick=async()=>{const nama=$('fiN').value.trim();if(!nama){alert('Isi nama customer dulu.');$('fiN').focus();return}
const it=BR.filter(r=>(r.nama||r.label)&&pnum(r.qty)>0).map(r=>({code:r.code||'',nama:r.nama||r.label,kategori:r.kategori||'',qty:pnum(r.qty),satuan:r.satuan||'',harga:pnum(r.harga)}));
if(!it.length){alert('Isi barang & jumlahnya dulu.');return}const nol=it.filter(x=>!x.harga);if(nol.length&&!confirm('Ada barang harganya 0:\n'+nol.map(x=>'• '+x.nama).join('\n')+'\n\nTetep simpan?'))return;
const t=it.reduce((a,x)=>a+x.qty*x.harga,0)+pnum($('fiO').value);
if(!confirm('Simpan invoice buat '+nama+'?\n\n'+it.map(x=>'• '+x.nama+': '+fmt(x.qty)+' '+x.satuan+' × '+rp(x.harga)).join('\n')+'\n\nTotal '+rp(t)))return;
$('fiGo').disabled=true;$('fiGo').textContent='Nyimpen...';
try{const r=await (await fetch(B+'/buatinvoice',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nama,hp:$('fiH').value,alamat:$('fiA').value,metode:$('fiM').value,no_po:$('fiPO').value,tgl_kirim:$('fiTK').value,tanggal:$('fiT').value==today?'':$('fiT').value,catatan:$('fiC').value,ongkir:pnum($('fiO').value),items:it})})).json();
if(!r.ok){alert(r.error||'Gagal');$('fiGo').disabled=false;$('fiGo').textContent='💾 Simpan order';return}
BI={inv:r.invoice,nama,tot:t};FI=null;BR=[];renderBuat();scrollTo(0,0);loadLap()}catch(e){alert('Gagal nyimpen, cek koneksi lalu coba lagi.');$('fiGo').disabled=false;$('fiGo').textContent='💾 Simpan order'}};
rows()}
/* ---------- stok & gudang ---------- */
function stokTxt(i){if(i.stok===null)return '-';let t=fmt(i.stok)+' '+esc(i.satuan)+(i.estimasi?' <small title="belum ada Hitung Stok awal">(sementara)</small>':'');if(i.isi_bal>0&&i.stok>=i.isi_bal)t+=' <small>('+(Math.round(i.stok/i.isi_bal*10)/10)+' bal)</small>';return t}
const ORD={habis:0,menipis:1,belum:2,aman:3};
function renderStok(){const q=document.getElementById('cari').value.toLowerCase();let X=D.filter(i=>(!F||i.status==F)&&(i.nama+' '+i.code+' '+i.kategori).toLowerCase().includes(q));
X.sort((a,b)=>ORD[a.status]-ORD[b.status]||a.nama.localeCompare(b.nama));
document.getElementById('tb').innerHTML=X.map(i=>'<tr class="'+i.status+'"><td><b>'+esc(i.nama)+'</b><br><small style="color:var(--mu)">'+esc(i.code)+'</small></td><td class="n">'+stokTxt(i)+'</td><td><button class="btn s k" data-ubah="'+esc(i.code)+'" data-nm="'+esc(i.nama)+'" data-st="'+(i.stok===null?'':i.stok)+'" data-sat="'+esc(i.satuan)+'">✏️</button></td><td class="n"><input data-k="min" data-c="'+esc(i.code)+'" value="'+(i.min||'')+'" inputmode="decimal"></td><td>'+({aman:'🟢 Aman',menipis:'🟡 Menipis',habis:'🔴 Habis',belum:'⚪ Belum dihitung'})[i.status]+'</td><td class="n hide-s"><input data-k="isi_bal" data-c="'+esc(i.code)+'" value="'+(i.isi_bal||'')+'" inputmode="decimal"></td><td class="hide-s">'+esc(i.supplier||'')+'</td></tr>').join('');
const c=s=>D.filter(i=>i.status==s).length;['h:habis','m:menipis','a:aman','b:belum'].forEach(x=>{const[a,b]=x.split(':');document.getElementById('c_'+a).textContent=c(b)})}
document.getElementById('tb').addEventListener('change',async e=>{const c=e.target.dataset.c;if(!c)return;const v=parseFloat(String(e.target.value).replace(',','.'))||0;
await fetch(B+'/set',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:c,field:e.target.dataset.k,value:v})});loadStok()});
document.querySelectorAll('.card.stok').forEach(x=>x.onclick=()=>{F=F==x.dataset.f?'':x.dataset.f;renderStok()});
document.getElementById('semua').onclick=()=>{F='';document.getElementById('cari').value='';renderStok()};
document.getElementById('cari').oninput=renderStok;
document.getElementById('belanja').onclick=()=>{const X=D.filter(i=>i.status=='menipis'||i.status=='habis').map(i=>{const need=Math.max((i.min||0)*2-(i.stok||0),0);let t='• '+i.nama+' — stok '+fmt(i.stok||0)+' '+i.satuan;if(need>0){t+=' → order ±'+fmt(need)+' '+i.satuan;if(i.isi_bal>0)t+=' (±'+Math.ceil(need/i.isi_bal)+' bal)'}return t});
const txt='Daftar belanja:\n'+(X.join('\n')||'(semua aman)');navigator.clipboard?navigator.clipboard.writeText(txt).then(()=>alert('Tersalin:\n\n'+txt)):alert(txt)};
async function loadStok(){const r=await fetch(B+'/data');const j=await r.json();D=j.items;renderStok();
document.getElementById('mut').innerHTML=j.mutasi.map(m=>'<div>'+esc(m.Waktu)+' — <b>'+esc(m.Jenis)+'</b> '+esc(m.Nama||m.Item_Code)+': '+esc(m.Qty)+' '+esc(m.Satuan)+(m.Oleh?' ('+esc(m.Oleh)+')':'')+(m.Ref?' • '+esc(m.Ref):'')+'</div>').join('')||'Belum ada.'}
async function loadPend(){const r=await (await fetch(B+'/pending')).json();if(!r.ok)return;
PEND=r.pengajuan.length+r.permintaan.length;drawTabs();if(L)renderRingkasan();
document.getElementById('pend').innerHTML=r.pengajuan.map(b=>'<div class="box"><b>'+esc(b.jenis=='Masuk'?'📥 Barang Masuk':'🧮 Hitung Stok')+' — '+esc(b.staff)+'</b><div class="mut">'+esc(b.waktu)+(b.ref?' • '+esc(b.ref):'')+'</div>'+(b.banding?'<div class="mut" style="margin:6px 0 2px">Dipesan vs diterima ('+esc(b.ref)+'):</div>'+b.banding.map(x=>'<div>'+(Math.abs(x.sisa)<0.001?'✅':x.sisa<0?'⚠️':'🕒')+' '+esc(x.nama)+': dipesan '+fmt(x.pesan)+(x.sebelumnya>0?', sebelumnya '+fmt(x.sebelumnya):'')+', <b>datang sekarang '+fmt(x.terima)+'</b> '+esc(x.satuan)+(Math.abs(x.sisa)<0.001?' (lengkap)':x.sisa>0?' <b style="color:var(--amb)">(sisa '+fmt(x.sisa)+')</b>':' <b style="color:var(--red)">(lebih '+fmt(-x.sisa)+')</b>')+'</div>').join(''):b.items.map(i=>'<div>• '+esc(i.nama)+': <b>'+esc(i.qty)+' '+esc(i.satuan)+'</b>'+(i.sekarang===undefined?'':(b.jenis=='Hitung'?' <span class="mut">(stok sistem sekarang '+(i.sekarang===null?'belum ada':fmt(i.sekarang))+' → jadi <b>'+esc(i.qty)+'</b>)</span>':' <span class="mut">(stok '+(i.sekarang===null?'belum ada':fmt(i.sekarang))+' → '+(i.sekarang===null?'':fmt(i.sekarang+(+i.qty||0)))+')</span>'))+'</div>').join(''))+'<div style="margin-top:8px"><button class="btn" data-b="'+esc(b.batch)+'" data-a="1">✅ Setujui</button> <button class="btn r" data-b="'+esc(b.batch)+'" data-a="0">❌ Tolak</button></div></div>').join('')||'<div class="mut">Tidak ada yang menunggu.</div>';
document.getElementById('pobel').innerHTML=(r.po_belum||[]).map(p=>'<div class="box"><b>'+esc(p.po)+' — '+esc(p.supplier)+'</b> <span class="mut">'+esc(p.tgl)+(p.status_terima=='Menunggu'?' • ada kiriman nunggu persetujuan':'')+'</span>'+(p.catatan?'<div class="mut" style="margin:4px 0">🗒️ '+esc(p.catatan)+'</div>':'')+p.items.map(i=>'<div>• '+esc(i.nama)+': datang <b>'+fmt(i.qty-i.sisa)+'</b> dari '+fmt(i.qty)+' '+esc(i.satuan)+(i.sisa>0?' — <b style="color:var(--amb)">sisa '+fmt(i.sisa)+'</b>':' ✅')+'</div>').join('')+'<div style="margin-top:8px;display:flex;gap:6px;flex-wrap:wrap">'+(p.status_terima=='Menunggu'?'':'<button class="btn s" data-tpo="'+esc(p.po)+'">📥 Terima barang</button>')+'<button class="btn s k" data-tutup="'+esc(p.po)+'">Tutup PO (sisa gak dikirim)</button></div><div class="tpo" id="tpo_'+esc(p.po)+'"></div></div>').join('')||'<div class="mut">Semua PO sudah lengkap.</div>';
window._POB=r.po_belum||[];
document.getElementById('perm').innerHTML=(r.permintaan.length?'<div style="margin:4px 0 6px"><button class="btn" data-poall="'+esc(r.permintaan.map(q=>q.ID).join(','))+'">📝 Buat PO dari SEMUA permintaan ('+r.permintaan.length+')</button></div>':'')+r.permintaan.map(q=>'<div class="box"><b>'+esc(q.Nama)+': '+esc(q.Qty)+' '+esc(q.Satuan)+'</b><div class="mut">'+esc(q.Staff)+' • '+esc(q.Waktu)+(q.Catatan?' • '+esc(q.Catatan):'')+'</div><div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px"><button class="btn s" data-poall="'+esc(q.ID)+'">📝 Buat PO</button><button class="btn s k" data-q="'+esc(q.ID)+'">✔ Udah diurus sendiri</button></div></div>').join('')||'<div class="mut">Tidak ada permintaan baru.</div>';
let HID=[];try{HID=JSON.parse(localStorage.getItem('hid_setuju')||'[]')}catch(e){}
const DS=(r.disetujui||[]),DSb=DS.filter(b=>b.beres||HID.includes(b.batch)),DSo=DS.filter(b=>!b.beres&&!HID.includes(b.batch));
document.getElementById('setuju').innerHTML=(DSo.length?'':'<div class="mut">✅ Semua kiriman stok udah beres.</div>')+(DSb.length?'<div class="mut" style="margin:4px 0">'+DSb.length+' kiriman lain udah beres (stok opname / udah dijadiin stok real / ketimpa hitungan terbaru) — disembunyiin.</div>':'')+DSo.map(b=>'<div class="box"><b>'+(b.jenis=='Masuk'?'📥 Barang Masuk':'🧮 Hitung Stok')+' — '+esc(b.staff)+'</b> <span class="mut">'+esc(b.waktu)+(b.ref?' • '+esc(b.ref):'')+'</span>'+b.items.map(i=>'<div>• '+esc(i.nama)+': <b>'+esc(i.qty)+' '+esc(i.satuan)+'</b></div>').join('')+'<div style="margin-top:6px;display:flex;gap:6px;flex-wrap:wrap"><button class="btn s k" data-jh="'+esc(b.batch)+'">🔁 Jadikan stok real</button><button class="btn s" data-hid="'+esc(b.batch)+'">✓ Udah dicek, sembunyiin</button></div></div>').join('');
document.getElementById('permsel').innerHTML=(r.permintaan_selesai||[]).map(q=>'<div class="box"><b>'+esc(q.Nama)+': '+esc(q.Qty)+' '+esc(q.Satuan)+'</b> <span class="mut">'+esc(q.Staff)+' • '+esc(q.Waktu)+'</span><div style="margin-top:6px"><button class="btn s" data-poall="'+esc(q.ID)+'">📝 Buat PO</button></div></div>').join('')||'<div class="mut">Gak ada.</div>';
document.getElementById('ord').innerHTML=r.orders.map(o=>'<div>'+(o.dikirim?'✅':'⏳')+' '+esc(o.invoice)+' — '+esc(o.customer)+(o.dikirim?' (dikirim oleh '+esc(o.dikirim_oleh)+')':' (belum dikirim)')+'</div>').join('')||'Belum ada.'}
showTab((location.hash||'').slice(1)&&TABS.some(t=>t[0]==location.hash.slice(1))?location.hash.slice(1):'ringkasan');
loadLap();loadStok();loadPend();setInterval(()=>{loadLap();loadStok();loadPend()},120000);
</script></body></html>"""
