"""Halaman stok gudang (input pegawai) + dashboard stok (owner)."""

import datetime
import asyncio
import html
import json
import logging

from aiohttp import web

import config

logger = logging.getLogger(__name__)

GUDANG_HTML = """<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Stok Gudang</title><style>
:root{--g:#0f7b6c;--bg:#f4f7f6;--ink:#1c2b28;--mu:#6b7c78;--ln:#dbe4e1}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 system-ui,sans-serif}
header{background:var(--g);color:#fff;padding:14px 16px}header h1{margin:0;font-size:19px}
.tabs{display:flex;background:#fff;border-bottom:1px solid var(--ln);position:sticky;top:0;z-index:5}
.tabs button{flex:1;padding:12px 4px;border:0;background:none;font-size:15px;font-weight:600;color:var(--mu);border-bottom:3px solid transparent}
.tabs button.on{color:var(--g);border-color:var(--g)}
main{max-width:720px;margin:0 auto;padding:10px 12px 130px}
.info{background:#e7f5f2;border:1px solid #bfe3dc;border-radius:10px;padding:10px 12px;font-size:14px;margin:8px 0}
input[type=text],input[type=search],select{width:100%;padding:10px;border:1px solid var(--ln);border-radius:8px;font:inherit;background:#fff}
.it{background:#fff;border:1px solid var(--ln);border-radius:12px;padding:10px 12px;margin:8px 0}
.it b{display:block}.it small{color:var(--mu)}
.row{display:flex;gap:8px;margin-top:8px}.row input{flex:1.2;padding:10px;border:1px solid var(--ln);border-radius:8px;font-size:17px;text-align:center}.row select{flex:1}
.bar{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid var(--ln);padding:10px 14px;display:flex;gap:10px;align-items:center}
.bar .t{flex:1;font-size:14px;color:var(--mu)}.bar button{background:var(--g);color:#fff;border:0;border-radius:10px;padding:13px 20px;font-size:16px;font-weight:600}
.bar button:disabled{opacity:.5}.badge{display:inline-block;font-size:12px;padding:2px 8px;border-radius:10px;margin-left:6px}
.menipis{background:#fff0c9;color:#7a5a00}.habis{background:#ffd9d6;color:#9a1b12}.aman{background:#d9f3e4;color:#14633a}.belum{background:#e8e8e8;color:#555}
.lbl{font-size:13px;color:var(--mu);margin:10px 2px 4px}
</style></head><body>
<header><h1>📦 Stok Gudang — __BIZ__</h1></header>
<div class="tabs"><button id="t_hitung" class="on">Hitung / Stok Awal</button><button id="t_masuk">Barang Masuk</button><button id="t_lihat">Lihat Stok</button></div>
<main>
<div class="info" id="info"></div>
<div class="lbl">Nama kamu</div><input type="text" id="oleh" placeholder="mis. Budi">
<div id="extra"></div>
<div class="lbl">Cari barang</div><input type="search" id="cari" placeholder="ketik nama / ukuran...">
<div id="list"></div></main>
<div class="bar" id="bar"><div class="t" id="cnt">0 barang diisi</div><button id="go" disabled>Simpan</button></div>
<script>
const TOKEN=location.pathname.split('/')[2];let D=[],mode='hitung';const vals={};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=n=>(Math.round(n*100)/100).toLocaleString('id-ID');
function stokTxt(i){if(i.stok===null)return 'belum dihitung';let t=fmt(i.stok)+' '+i.satuan;if(i.isi_bal>0&&i.stok>=i.isi_bal){const b=Math.floor(i.stok/i.isi_bal),s=i.stok-b*i.isi_bal;t+=' ('+b+' bal'+(s>0?' + '+fmt(s)+' '+i.satuan:'')+')'}return t}
const INFO={hitung:'Isi jumlah SEBENARNYA yang ada di gudang sekarang (hitung fisik). Dipakai buat stok awal & koreksi. Barang yang gak diisi gak berubah.',masuk:'Isi jumlah barang yang BARU DATANG. Stok akan ditambah.',lihat:'Stok terkini semua barang.'};
function render(){const q=document.getElementById('cari').value.toLowerCase();document.getElementById('info').textContent=INFO[mode];
const ex=document.getElementById('extra');ex.innerHTML=mode=='masuk'?'<div class="lbl">No. PO / Catatan (boleh kosong)</div><input type="text" id="ref" placeholder="mis. PO-20261028-001 / dari CSB">':'';
let h='';D.filter(i=>(i.nama+' '+i.code+' '+i.kategori).toLowerCase().includes(q)).forEach(i=>{
h+='<div class="it"><b>'+esc(i.nama)+'<span class="badge '+i.status+'">'+({aman:'aman',menipis:'menipis',habis:'habis',belum:'belum dihitung'})[i.status]+'</span></b><small>Stok sekarang: '+esc(stokTxt(i))+'</small>';
if(mode!='lihat'){const v=vals[i.code]||{q:'',u:i.isi_bal>0?'bal':'sat'};
h+='<div class="row"><input inputmode="decimal" placeholder="'+(mode=='hitung'?'jumlah di gudang':'jumlah datang')+'" value="'+esc(v.q)+'" data-c="'+esc(i.code)+'"><select data-u="'+esc(i.code)+'">'+(i.isi_bal>0?'<option value="bal"'+(v.u=='bal'?' selected':'')+'>bal (isi '+fmt(i.isi_bal)+')</option>':'')+'<option value="sat"'+(v.u=='sat'?' selected':'')+'>'+esc(i.satuan)+'</option></select></div>'}
h+='</div>'});document.getElementById('list').innerHTML=h||'<p>Gak ada barang.</p>';
document.getElementById('bar').style.display=mode=='lihat'?'none':'flex';upd()}
function upd(){const n=Object.values(vals).filter(v=>v.q!==''&&!isNaN(parseFloat(v.q.replace(',','.')))).length;document.getElementById('cnt').textContent=n+' barang diisi';document.getElementById('go').disabled=n==0||!document.getElementById('oleh').value.trim()}
document.getElementById('list').addEventListener('input',e=>{const c=e.target.dataset.c;if(c){vals[c]=vals[c]||{u:'sat'};vals[c].q=e.target.value;upd()}});
document.getElementById('list').addEventListener('change',e=>{const c=e.target.dataset.u;if(c){vals[c]=vals[c]||{q:''};vals[c].u=e.target.value}});
document.getElementById('cari').oninput=()=>render();
document.getElementById('oleh').oninput=e=>{try{localStorage.setItem('oleh',e.target.value)}catch(_){}upd()};
try{document.getElementById('oleh').value=localStorage.getItem('oleh')||''}catch(_){}
['hitung','masuk','lihat'].forEach(m=>document.getElementById('t_'+m).onclick=()=>{mode=m;for(const k in vals)delete vals[k];['hitung','masuk','lihat'].forEach(x=>document.getElementById('t_'+x).classList.toggle('on',x==m));render()});
async function load(){const r=await fetch('/gudang/'+TOKEN+'/data');const j=await r.json();D=j.items;render()}
document.getElementById('go').onclick=async()=>{const b=document.getElementById('go');b.disabled=true;b.textContent='Menyimpan...';
const entries=Object.keys(vals).filter(c=>vals[c].q!==''&&!isNaN(parseFloat(vals[c].q.replace(',','.')))).map(c=>({code:c,qty:parseFloat(vals[c].q.replace(',','.')),unit:vals[c].u}));
const ref=document.getElementById('ref');
try{const r=await fetch('/gudang/'+TOKEN,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mode,oleh:document.getElementById('oleh').value.trim(),ref:ref?ref.value:'',entries})});
const j=await r.json();if(!r.ok||!j.ok)throw new Error(j.error||'Gagal');alert('✅ Tersimpan ('+j.n+' barang)');for(const k in vals)delete vals[k];await load()}catch(err){alert('Gagal menyimpan: '+err.message)}b.textContent='Simpan';upd()};
load();
</script></body></html>"""

from dashhtml import DASH_HTML  # noqa: E402


def _stok_items(sheets):
    items = sheets.get_stok_all()
    sup = {str(r.get("Item_Code", "")).strip(): r.get("Supplier", "") for r in sheets.get_price_list()}
    for i in items:
        i["supplier"] = sup.get(i["code"], "")
    return items


def add_stok_routes(app, sheets_getter, notify=None):
    async def _link(request, perans):
        sheets = sheets_getter()
        link = await asyncio.to_thread(sheets.get_link_by_token, request.match_info["token"])
        nama = str((link or {}).get("Nama_Customer", ""))
        if not link or nama not in perans:
            return None
        return link

    async def gudang_page(request):
        if not await _link(request, ("@gudang", "@owner")):
            return web.Response(status=404, text="Link tidak valid.")
        return web.Response(text=GUDANG_HTML.replace("__BIZ__", html.escape(config.BUSINESS_NAME)),
                            content_type="text/html", charset="utf-8")

    async def gudang_data(request):
        if not await _link(request, ("@gudang", "@owner")):
            return web.json_response({"ok": False}, status=404)
        items = await asyncio.to_thread(_stok_items, sheets_getter())
        return web.json_response({"ok": True, "items": items})

    async def gudang_submit(request):
        if not await _link(request, ("@gudang", "@owner")):
            return web.json_response({"ok": False, "error": "Link tidak valid"}, status=404)
        try:
            body = await request.json()
            mode = body.get("mode")
            if mode not in ("hitung", "masuk"):
                return web.json_response({"ok": False, "error": "Mode salah"}, status=400)
            oleh = str(body.get("oleh", ""))[:40].strip()
            if not oleh:
                return web.json_response({"ok": False, "error": "Isi nama kamu dulu"}, status=400)
            sheets = sheets_getter()
            produk = {str(p["code"]).upper(): p for p in await asyncio.to_thread(_stok_items, sheets)}
            ents = []
            for e in (body.get("entries") or [])[:300]:
                p = produk.get(str(e.get("code", "")).strip().upper())
                try:
                    qty = float(e.get("qty"))
                except (TypeError, ValueError):
                    continue
                if p is None or qty < 0 or qty > 1_000_000 or (mode == "masuk" and qty == 0):
                    continue
                if e.get("unit") == "bal":
                    if p["isi_bal"] <= 0:
                        continue
                    qty *= p["isi_bal"]
                ents.append({"item_code": p["code"], "nama": p["nama"], "jenis": "Hitung" if mode == "hitung" else "Masuk",
                             "qty": qty, "satuan": p["satuan"], "ref": str(body.get("ref", ""))[:60] if mode == "masuk" else "",
                             "catatan": "", "oleh": oleh})
            if not ents:
                return web.json_response({"ok": False, "error": "Belum ada jumlah yang valid"}, status=400)
            n = await asyncio.to_thread(sheets.add_mutasi, ents)
            return web.json_response({"ok": True, "n": n})
        except Exception:
            logger.exception("gagal simpan stok")
            return web.json_response({"ok": False, "error": "Server bermasalah"}, status=500)

    async def dash_page(request):
        if not await _link(request, ("@owner",)):
            return web.Response(status=404, text="Link tidak valid.")
        return web.Response(text=DASH_HTML.replace("__BIZ__", html.escape(config.BUSINESS_NAME)),
                            content_type="text/html", charset="utf-8")

    async def dash_data(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        sheets = sheets_getter()
        items = await asyncio.to_thread(_stok_items, sheets)
        mut = await asyncio.to_thread(sheets.get_mutasi_recent, 15)
        return web.json_response({"ok": True, "items": items, "mutasi": mut})

    async def dash_set(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        field = body.get("field")
        if field not in ("min", "isi_bal"):
            return web.json_response({"ok": False}, status=400)
        try:
            val = max(0.0, float(body.get("value")))
        except (TypeError, ValueError):
            return web.json_response({"ok": False}, status=400)
        ok = await asyncio.to_thread(sheets_getter().set_stok_setting, str(body.get("code", "")), field, val)
        return web.json_response({"ok": bool(ok)})

    async def gudang_lama(request):
        raise web.HTTPFound("/staff")

    # link /gudang/<token> yang lama dimatiin: staff sekarang lewat /staff (login + persetujuan owner)
    app.router.add_get("/gudang/{token}", gudang_lama)
    app.router.add_get("/gudang/{token}/data", gudang_lama)
    app.router.add_post("/gudang/{token}", gudang_lama)

    async def pending(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        sheets = sheets_getter()
        await asyncio.to_thread(sheets.prefetch)
        rows = await asyncio.to_thread(sheets.get_pengajuan, "Menunggu", None)
        batches = {}
        for r in rows:
            b = batches.setdefault(r["Batch"], {"batch": r["Batch"], "staff": r.get("Staff", ""), "jenis": r.get("Jenis", ""),
                                                "waktu": r.get("Waktu", ""), "ref": r.get("Ref", ""), "items": []})
            b["items"].append({"nama": r.get("Nama", ""), "qty": r.get("Qty", ""), "satuan": r.get("Satuan", ""),
                               "code": str(r.get("Item_Code", "")).strip().upper()})
        if batches:
            try:
                stok_now = {str(i["code"]).upper(): i for i in await asyncio.to_thread(sheets.get_stok_all)}
                for b in batches.values():
                    for it in b["items"]:
                        s_ = stok_now.get(it["code"])
                        it["sekarang"] = s_["stok"] if s_ else None
            except Exception:
                logger.exception("gagal ambil stok sekarang buat pending")
        for b in batches.values():
            if str(b["ref"]).upper().startswith(config.PO_PREFIX):
                diterima = {}
                for r in rows:
                    if r["Batch"] == b["batch"]:
                        k = str(r.get("Item_Code", "")).strip().upper()
                        try:
                            diterima[k] = diterima.get(k, 0) + float(r.get("Qty") or 0)
                        except (TypeError, ValueError):
                            pass
                try:
                    b["banding"] = await asyncio.to_thread(sheets.po_banding, str(b["ref"]).strip(), diterima)
                except Exception:
                    logger.exception("gagal banding PO")
        perm = await asyncio.to_thread(sheets.get_permintaan, None, "Baru", 50)
        perm_selesai = [r for r in await asyncio.to_thread(sheets.get_permintaan, None, "Selesai", 30)]
        try:
            disetujui = await asyncio.to_thread(sheets.get_pengajuan_disetujui, 3)
        except Exception:
            logger.exception("gagal ambil pengajuan disetujui")
            disetujui = []
        try:
            po_belum = await asyncio.to_thread(sheets.get_po_untuk_terima, True, 40)
        except Exception:
            logger.exception("gagal ambil PO belum lengkap")
            po_belum = []
        orders = await asyncio.to_thread(sheets.get_orders_gudang, 15)
        return web.json_response({"ok": True, "pengajuan": list(batches.values()), "permintaan": perm,
                                  "po_belum": po_belum, "permintaan_selesai": perm_selesai, "disetujui": disetujui,
                                  "orders": orders})

    async def decide(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        batch, approve = str(body.get("batch", "")), bool(body.get("approve"))
        n = await asyncio.to_thread(sheets_getter().decide_pengajuan, batch, approve, "owner (dashboard)")
        if n is not None and notify is not None:
            try:
                await notify("diputuskan", {"batch": batch, "approve": approve, "n": n})
            except Exception:
                logger.exception("gagal update pesan Telegram pengajuan")
        return web.json_response({"ok": n is not None})

    async def perm_status(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        st = body.get("status")
        if st not in ("Diproses", "Selesai", "Baru"):
            return web.json_response({"ok": False}, status=400)
        ok = await asyncio.to_thread(sheets_getter().set_permintaan_status, str(body.get("id", "")), st)
        return web.json_response({"ok": bool(ok)})

    async def laporan(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        from laporan import hitung_laporan
        try:
            data = await asyncio.to_thread(hitung_laporan, sheets_getter(), request.query.get("bulan"))
        except Exception:
            logger.exception("gagal hitung laporan")
            return web.json_response({"ok": False, "error": "Gagal ambil data"}, status=500)
        return web.json_response(data)

    async def kontrabon(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        sheets = sheets_getter()
        n = 0
        for inv in [str(x) for x in (body.get("invoices") or [])][:50]:
            if await asyncio.to_thread(sheets.tandai_kontra_bon, inv):
                n += 1
        return web.json_response({"ok": True, "n": n})

    async def lunas(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        inv = str((await request.json()).get("invoice", "")).strip()
        sheets = sheets_getter()
        rows = await asyncio.to_thread(sheets.get_order_items, inv)
        status = str(rows[0].get("Status", "")) if rows else ""
        if not rows or status != "Pending":
            return web.json_response({"ok": False, "error": f"{inv} sudah {status or 'tidak ketemu'}"})
        total = await asyncio.to_thread(sheets.mark_order_lunas, inv)
        await asyncio.to_thread(sheets.add_kas_entry, "Masuk", "Penjualan", total, keterangan=f"Pelunasan {inv} (via dashboard)", ref=inv)
        if notify is not None:
            try:
                await notify("komisi", {"invoice": inv})
            except Exception:
                logger.exception("gagal kabar komisi")
        return web.json_response({"ok": True, "total": total})

    async def bayar_komisi(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        inv = str((await request.json()).get("invoice", "")).strip()[:40]
        r = await asyncio.to_thread(sheets_getter().bayar_komisi, inv)
        return web.json_response({"ok": bool(r), "error": "" if r else "Udah dibayar / gak ada"})

    async def dokumen(request):
        if not await _link(request, ("@owner",)):
            return web.Response(status=404, text="Link tidak valid.")
        kind = request.match_info["kind"]
        if kind not in ("inv", "sj", "invtxt", "sjtxt", "wa"):
            return web.Response(status=404, text="Jenis dokumen salah.")
        if kind == "wa":
            from invoicewa import generate_invoice_wa
            hasil = await asyncio.to_thread(generate_invoice_wa, sheets_getter(), request.match_info["inv"])
            if not hasil:
                return web.Response(status=404, text="Invoice tidak ketemu.")
            nama, data = hasil
            return web.Response(body=data, content_type="image/jpeg",
                                headers={"Content-Disposition": f'inline; filename="{nama}"', "Cache-Control": "no-store"})
        from docbuild import bangun_pdf, bangun_txt
        if kind.endswith("txt"):
            hasil = await asyncio.to_thread(bangun_txt, sheets_getter(), request.match_info["inv"], kind[:-3])
            if not hasil:
                return web.Response(status=404, text="Invoice tidak ketemu.")
            nama, data = hasil
            return web.Response(body=data, content_type="text/plain", charset="ascii",
                                headers={"Content-Disposition": f'attachment; filename="{nama}"', "Cache-Control": "no-store"})
        hasil = await asyncio.to_thread(bangun_pdf, sheets_getter(), request.match_info["inv"], kind)
        if not hasil:
            return web.Response(status=404, text="Invoice tidak ketemu.")
        nama, data = hasil
        return web.Response(body=data, content_type="application/pdf",
                            headers={"Content-Disposition": f'inline; filename="{nama}"', "Cache-Control": "no-store"})

    async def struk(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False, "error": "Link tidak valid"}, status=404)
        from thermal import struk_surat_jalan
        seg = await asyncio.to_thread(struk_surat_jalan, sheets_getter(), request.match_info["inv"])
        return web.json_response({"ok": bool(seg), "seg": seg or [], "error": "" if seg else "Invoice tidak ketemu"})

    async def tandai_kirim(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        sheets = sheets_getter()
        invs = [str(x).strip()[:40] for x in (body.get("invoices") or [])][:1000]
        n = await asyncio.to_thread(sheets.set_pengiriman_banyak, invs, "Owner (dashboard)")
        return web.json_response({"ok": True, "n": n})

    async def terima_po(request):
        """Owner nerima barang PO langsung dari dashboard -> langsung masuk stok (tanpa persetujuan)."""
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        no_po = str(body.get("po", "")).strip()[:40]
        sheets = sheets_getter()
        po = next((p for p in await asyncio.to_thread(sheets.get_po_untuk_terima, True, 200) if p["po"] == no_po), None)
        if not po:
            return web.json_response({"ok": False, "error": "PO gak ketemu / udah lengkap"})
        if po.get("status_terima") == "Menunggu":
            return web.json_response({"ok": False, "error": "PO ini udah dikirim staff, tinggal disetujui di atas (Menunggu persetujuan)."})
        produk = {str(p["code"]).upper(): p for p in await asyncio.to_thread(_stok_items, sheets)}
        ents, peta = [], {}
        for e in (body.get("entries") or [])[:200]:
            p = produk.get(str(e.get("code", "")).strip().upper())
            try:
                qty = float(str(e.get("qty", "")).replace(",", "."))
            except ValueError:
                continue
            if p is None or qty <= 0 or qty > 1_000_000:
                continue
            if e.get("unit") == "bal":
                if p["isi_bal"] <= 0:
                    continue
                qty *= p["isi_bal"]
            ents.append({"item_code": p["code"], "nama": p["nama"], "qty": qty, "satuan": p["satuan"]})
            if e.get("nama"):
                peta[str(e["nama"])[:120]] = p["code"]
        if not ents:
            return web.json_response({"ok": False, "error": "Isi dulu jumlah barang yang datang"})
        catatan = str(body.get("catatan", ""))[:120]

        def _jalan():
            batch = sheets.add_pengajuan("Owner", "Masuk", ents, no_po)
            sheets.add_penerimaan(no_po, batch, "Owner", catatan, peta)
            return sheets.decide_pengajuan(batch, True, "owner (dashboard)")
        n = await asyncio.to_thread(_jalan)
        return web.json_response({"ok": bool(n), "n": len(ents)})

    async def form_invoice(request):
        """Data buat form Buat Invoice: customer + barang (harga katalog)."""
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        sheets = sheets_getter()

        def _ambil():
            cust = {}
            for r in sheets.get_customers():
                n = str(r.get("Nama", "")).strip()
                if n:
                    cust[n.lower()] = {"nama": n, "hp": str(r.get("No_HP", "") or ""), "alamat": str(r.get("Alamat", "") or "")}
            stok = {i["code"].upper(): i for i in sheets.get_stok_all()}
            barang = []
            for p in sheets.get_price_list():
                code = str(p.get("Item_Code", "")).strip()
                if not code:
                    continue
                try:
                    hj = float(p.get("Harga_Jual") or 0)
                except (TypeError, ValueError):
                    hj = 0
                st = stok.get(code.upper(), {})
                barang.append({"code": code, "nama": sheets._label_produk(p), "satuan": str(p.get("Satuan", "") or ""),
                               "kategori": str(p.get("Kategori", "") or ""), "harga": hj, "stok": st.get("stok")})
            barang.sort(key=lambda b: b["nama"].lower())
            return sorted(cust.values(), key=lambda c: c["nama"].lower()), barang
        cust, barang = await asyncio.to_thread(_ambil)
        return web.json_response({"ok": True, "customers": cust, "barang": barang})

    async def harga_cust(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        nama = request.query.get("nama", "")[:80]
        hk = await asyncio.to_thread(sheets_getter().get_harga_customer, nama) if nama.strip() else {}
        return web.json_response({"ok": True, "harga": hk})

    async def buat_invoice(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        b = await request.json()
        nama = str(b.get("nama", "")).strip()[:80]
        if not nama:
            return web.json_response({"ok": False, "error": "Nama customer belum diisi"})
        items = []
        for it in (b.get("items") or [])[:60]:
            try:
                qty = float(str(it.get("qty", "")).replace(",", "."))
                harga = float(str(it.get("harga", "")).replace(",", "."))
            except ValueError:
                continue
            nm = str(it.get("nama", "")).strip()[:150]
            if not nm or qty <= 0 or harga < 0 or qty > 10_000_000:
                continue
            items.append({"item_code": str(it.get("code", "")).strip()[:40], "nama_item": nm,
                          "kategori": str(it.get("kategori", ""))[:40], "qty": qty if qty != int(qty) else int(qty),
                          "satuan": str(it.get("satuan", ""))[:20], "harga_satuan": harga if harga != int(harga) else int(harga)})
        if not items:
            return web.json_response({"ok": False, "error": "Belum ada barang (isi barang, jumlah & harga)"})
        try:
            ongkir = float(str(b.get("ongkir", "") or 0).replace(",", "."))
        except ValueError:
            ongkir = 0
        tgl = str(b.get("tanggal", "") or "")[:10]
        sheets = sheets_getter()
        inv = await asyncio.to_thread(
            sheets.add_order, nama, str(b.get("hp", ""))[:30], str(b.get("alamat", ""))[:200],
            "Ambil" if b.get("metode") == "Ambil" else "Kirim", items, ongkir,
            str(b.get("no_po", ""))[:40], str(b.get("tgl_kirim", ""))[:10],
            tgl if len(tgl) == 10 else "", str(b.get("catatan", "") or "").strip()[:200])
        if notify is not None:
            try:
                tot = sum(i["qty"] * i["harga_satuan"] for i in items) + ongkir
                await notify("invoice_dashboard", {"invoice": inv, "customer": nama, "n": len(items), "total": tot,
                                                   "codes": [i["item_code"] for i in items if i["item_code"]]})
            except Exception:
                logger.exception("gagal kabar invoice dashboard")
        return web.json_response({"ok": True, "invoice": inv})

    async def catatan_inv(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        sheets = sheets_getter()
        if request.method == "GET":
            rows = await asyncio.to_thread(sheets.get_order_items, request.query.get("inv", "")[:40])
            f0 = rows[0] if rows else {}
            return web.json_response({"ok": bool(rows), "catatan": str(f0.get("Catatan", "") or ""),
                                      "tgl_kirim": str(f0.get("Tanggal_Kirim", "") or "")})
        b = await request.json()
        ok = await asyncio.to_thread(sheets.set_catatan_invoice, str(b.get("invoice", ""))[:40],
                                     " ".join(str(b.get("catatan", "") or "").split())[:200])
        return web.json_response({"ok": bool(ok)})

    async def tgl_kirim(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        b = await request.json()
        tgl = str(b.get("tgl", "") or "").strip()[:10]
        if tgl:
            try:
                datetime.datetime.strptime(tgl, "%Y-%m-%d")
            except ValueError:
                return web.json_response({"ok": False, "error": "Tanggal gak valid"})
        ok = await asyncio.to_thread(sheets_getter().set_tgl_kirim_invoice, str(b.get("invoice", ""))[:40], tgl)
        return web.json_response({"ok": bool(ok)})

    async def surat_tagihan(request):
        """PDF Surat Tagihan 1 customer: invoice yang udah jatuh tempo (?semua=1 -> semua yang belum lunas)."""
        if not await _link(request, ("@owner",)):
            return web.Response(status=404, text="Link tidak valid.")
        k = request.query.get("k", "")
        semua = request.query.get("semua") == "1"
        import surattagihan

        def _bikin():
            cst = sheets_getter().get_tagihan_kirim().get(k)
            if not cst:
                return None
            inv = cst["invoices"] if semua else [o for o in cst["invoices"] if o["due"]]
            return surattagihan.buat_pdf(cst, inv or cst["invoices"]) if cst["invoices"] else None
        hasil = await asyncio.to_thread(_bikin)
        if not hasil:
            return web.Response(status=404, text="Customer ini gak punya tagihan.")
        nama, data = hasil
        return web.Response(body=data, content_type="application/pdf",
                            headers={"Content-Disposition": f'inline; filename="{nama}"', "Cache-Control": "no-store"})

    async def simpan_cust(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        b = await request.json()
        nama = str(b.get("nama", "")).strip()[:80]
        if not nama:
            return web.json_response({"ok": False, "error": "Nama customer belum diisi"})
        baru, n = await asyncio.to_thread(sheets_getter().simpan_customer, nama,
                                          str(b.get("hp", "") or "")[:30], str(b.get("alamat", "") or "")[:200])
        return web.json_response({"ok": True, "baru": baru, "n_invoice": n})

    async def tutup_po(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        no = str((await request.json()).get("po", "")).strip()[:40]
        if not no:
            return web.json_response({"ok": False}, status=400)
        await asyncio.to_thread(sheets_getter().tutup_po, no, "Owner (dashboard)")
        return web.json_response({"ok": True})

    async def po_permintaan(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        ids = [str(x)[:20] for x in ((await request.json()).get("ids") or [])][:100]
        hasil, gagal = await asyncio.to_thread(sheets_getter().buat_po_dari_permintaan, ids)
        if hasil and notify is not None:
            try:
                await notify("po_dibuat", {"pos": hasil})
            except Exception:
                logger.exception("gagal kirim PO ke Telegram")
        return web.json_response({"ok": True, "pos": [{"no_po": h["no_po"], "supplier": h["supplier"], "total": h["total"]}
                                                      for h in hasil], "gagal": gagal})

    async def setstok(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        import re as _re
        raw = str(body.get("qty", "")).strip().replace(" ", "")
        if _re.fullmatch(r"\d{1,3}(\.\d{3})+", raw):      # 2.500 = dua ribu lima ratus
            raw = raw.replace(".", "")
        try:
            qty = float(raw.replace(",", "."))
        except ValueError:
            return web.json_response({"ok": False, "error": "Angka salah"}, status=400)
        if qty < 0 or qty > 10_000_000:
            return web.json_response({"ok": False, "error": "Angka salah"}, status=400)
        ok = await asyncio.to_thread(sheets_getter().set_stok_owner, str(body.get("code", "")), qty)
        return web.json_response({"ok": ok})

    async def pricelist(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        return web.json_response({"ok": True, "items": await asyncio.to_thread(sheets_getter().get_pricelist_dash)})

    async def setharga(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        field = str(body.get("field", ""))
        code = str(body.get("code", ""))[:40]
        raw = str(body.get("value", "")).strip()[:60]
        if field == "Supplier":
            if not raw:
                return web.json_response({"ok": False, "error": "Supplier kosong"}, status=400)
            value = raw
        elif field in ("Harga_Jual", "Harga_Beli", "Stok_Min", "Qty_Order"):
            import re as _re
            s = raw.replace(" ", "")
            if raw == "":
                value = ""
            else:
                if _re.fullmatch(r"\d{1,3}(\.\d{3})+", s):      # 1.000 = seribu
                    s = s.replace(".", "")
                try:
                    q = float(s.replace(",", "."))
                except ValueError:
                    return web.json_response({"ok": False, "error": "Angka salah"}, status=400)
                if q < 0 or q > 1_000_000_000:
                    return web.json_response({"ok": False, "error": "Angka salah"}, status=400)
                value = str(int(q)) if q == int(q) else str(q)
        else:
            return web.json_response({"ok": False, "error": "Kolom gak dikenal"}, status=400)
        ok = await asyncio.to_thread(sheets_getter().set_pricelist_field, code, field, value)
        return web.json_response({"ok": bool(ok), "error": "" if ok else "Barang gak ketemu"})

    async def items_inv(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        inv = str(request.query.get("inv", "")).strip()[:40]
        rows = await asyncio.to_thread(sheets_getter().get_order_items, inv)
        if not rows:
            return web.json_response({"ok": False, "error": "Invoice gak ketemu"}, status=404)

        def n(v):
            try:
                return float(str(v).replace(",", "."))
            except (TypeError, ValueError):
                return 0.0
        return web.json_response({"ok": True, "status": str(rows[0].get("Status", "")),
                                  "items": [{"code": str(r.get("Item_Code", "")), "nama": str(r.get("Nama_Item", "")),
                                             "satuan": str(r.get("Satuan", "")), "qty": n(r.get("Qty")),
                                             "harga": n(r.get("Harga_Satuan"))} for r in rows]})

    async def edit_item(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        inv = str(body.get("invoice", "")).strip()[:40]
        sheets = sheets_getter()
        rows = await asyncio.to_thread(sheets.get_order_items, inv)
        if not rows:
            return web.json_response({"ok": False, "error": "Invoice gak ketemu"}, status=404)
        st = str(rows[0].get("Status", ""))
        if st == "Lunas":
            return web.json_response({"ok": False, "error": "Invoice udah LUNAS. Batal lunas dulu baru bisa diedit."}, status=400)
        if st == "Batal":
            return web.json_response({"ok": False, "error": "Invoice ini udah dibatalin."}, status=400)
        codes = [str(r.get("Item_Code", "")).strip().upper() for r in rows]
        lama = {str(r.get("Item_Code", "")).strip().upper(): r for r in rows}
        ubah = []
        for it in (body.get("items") or [])[:100]:
            code = str(it.get("code", "")).strip().upper()
            if code not in lama:
                continue
            try:
                q, h = float(it.get("qty")), float(it.get("harga"))
            except (TypeError, ValueError):
                return web.json_response({"ok": False, "error": "Angka qty/harga salah"}, status=400)
            if q <= 0 or h < 0:
                return web.json_response({"ok": False, "error": "Qty harus lebih dari 0. Buat hapus barang, pakai Telegram."}, status=400)
            r = lama[code]
            try:
                q0, h0 = float(str(r.get("Qty")).replace(",", ".")), float(str(r.get("Harga_Satuan")).replace(",", "."))
            except (TypeError, ValueError):
                q0 = h0 = None
            if q0 == q and h0 == h:
                continue
            if codes.count(code) > 1:
                return web.json_response({"ok": False, "error": f"{code} ada 2 baris di invoice ini, edit lewat Telegram aja."}, status=400)
            ubah.append((code, None if q0 == q else q, None if h0 == h else h))
        for code, q, h in ubah:
            await asyncio.to_thread(sheets.edit_order_item_qty, inv, code, q, h)
        return web.json_response({"ok": True, "n": len(ubah)})

    async def jadihitung(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        n = await asyncio.to_thread(sheets_getter().jadikan_stok_real, str((await request.json()).get("batch", "")))
        return web.json_response({"ok": n > 0, "n": n, "error": "Udah pernah dijadiin stok real" if n == -1 else ""})

    async def setsupplier(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        sup = str(body.get("supplier", "")).strip()[:60]
        codes = [str(c)[:40] for c in (body.get("codes") or [])][:500]
        kat = str(body.get("kategori", "")).strip()
        sheets = sheets_getter()
        if kat:   # sekalian semua barang satu kategori
            codes += [str(p["Item_Code"]) for p in await asyncio.to_thread(sheets.get_price_list)
                      if str(p.get("Kategori", "")).strip().lower() == kat.lower() and not str(p.get("Supplier", "")).strip()]
        if not sup or not codes:
            return web.json_response({"ok": False, "error": "Supplier / barang kosong"}, status=400)
        n = await asyncio.to_thread(sheets.set_supplier_produk, codes, sup)
        return web.json_response({"ok": True, "n": n})

    async def suppliers(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        return web.json_response({"ok": True, "suppliers": await asyncio.to_thread(sheets_getter().get_supplier_names)})

    async def lunas_banyak(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        invs = [str(x).strip()[:40] for x in ((await request.json()).get("invoices") or [])][:200]
        hasil = await asyncio.to_thread(sheets_getter().lunas_banyak, invs, "dashboard")
        if notify is not None:
            for n, _ in hasil:
                try:
                    await notify("komisi", {"invoice": n})
                except Exception:
                    logger.exception("gagal kabar komisi")
        return web.json_response({"ok": True, "n": len(hasil), "total": sum(t for _, t in hasil)})

    async def batal_lunas(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        inv = str((await request.json()).get("invoice", "")).strip()[:40]
        total = await asyncio.to_thread(sheets_getter().unmark_order_lunas, inv)
        return web.json_response({"ok": total is not None, "total": total or 0})

    async def cek_transfer(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        body = await request.json()
        import re as _re
        raw = str(body.get("nominal", "")).lower().replace("rp", "").replace(" ", "")
        m = _re.search(r"(\d[\d.,]*)(jt|juta|rb|ribu|k)?", raw)
        if not m:
            return web.json_response({"ok": False, "error": "Nominal salah"}, status=400)
        a, sat = m.group(1), m.group(2)
        try:
            n = float(a.replace(",", ".")) * (1e6 if sat in ("jt", "juta") else 1e3) if sat else float(a.replace(".", "").replace(",", ""))
        except ValueError:
            return web.json_response({"ok": False, "error": "Nominal salah"}, status=400)
        h = await asyncio.to_thread(sheets_getter().cocokkan_transfer, n, str(body.get("customer", "")).strip())
        return web.json_response({"ok": True, "nominal": n, **h})

    app.router.add_post("/dashboard/{token}/cektransfer", cek_transfer)
    async def bayar_po(request):
        if not await _link(request, ("@owner",)):
            return web.json_response({"ok": False}, status=404)
        pos = [str(x).strip()[:40] for x in ((await request.json()).get("pos") or [])][:100]
        sheets = sheets_getter()
        hasil = []
        for no in dict.fromkeys(pos):
            r = await asyncio.to_thread(sheets.bayar_po, no, "dashboard")
            if r:
                hasil.append({"po": no, "supplier": r[0], "total": r[1]})
        return web.json_response({"ok": True, "hasil": hasil})

    app.router.add_post("/dashboard/{token}/bayarpo", bayar_po)
    app.router.add_post("/dashboard/{token}/batallunas", batal_lunas)
    app.router.add_post("/dashboard/{token}/lunasbanyak", lunas_banyak)
    app.router.add_post("/dashboard/{token}/setsupplier", setsupplier)
    app.router.add_get("/dashboard/{token}/suppliers", suppliers)
    app.router.add_post("/dashboard/{token}/setstok", setstok)
    app.router.add_get("/dashboard/{token}/pricelist", pricelist)
    app.router.add_post("/dashboard/{token}/setharga", setharga)
    app.router.add_post("/dashboard/{token}/jadihitung", jadihitung)
    app.router.add_post("/dashboard/{token}/popermintaan", po_permintaan)
    app.router.add_post("/dashboard/{token}/tutuppo", tutup_po)
    app.router.add_post("/dashboard/{token}/terimapo", terima_po)
    app.router.add_get("/dashboard/{token}/forminvoice", form_invoice)
    app.router.add_get("/dashboard/{token}/hargacust", harga_cust)
    app.router.add_post("/dashboard/{token}/buatinvoice", buat_invoice)
    app.router.add_get("/dashboard/{token}/catatan", catatan_inv)
    app.router.add_post("/dashboard/{token}/catatan", catatan_inv)
    app.router.add_post("/dashboard/{token}/tglkirim", tgl_kirim)
    app.router.add_get("/dashboard/{token}/itemsinv", items_inv)
    app.router.add_post("/dashboard/{token}/edititem", edit_item)
    app.router.add_get("/dashboard/{token}/surattagihan", surat_tagihan)
    app.router.add_post("/dashboard/{token}/customer", simpan_cust)
    app.router.add_post("/dashboard/{token}/bayarkomisi", bayar_komisi)
    app.router.add_post("/dashboard/{token}/kirim", tandai_kirim)
    app.router.add_get("/dashboard/{token}/struk/{inv}", struk)
    app.router.add_get("/dashboard/{token}/dok/{inv}/{kind}", dokumen)
    app.router.add_get("/dashboard/{token}/laporan", laporan)
    app.router.add_post("/dashboard/{token}/kontrabon", kontrabon)
    app.router.add_post("/dashboard/{token}/lunas", lunas)
    app.router.add_get("/dashboard/{token}/pending", pending)
    app.router.add_post("/dashboard/{token}/decide", decide)
    app.router.add_post("/dashboard/{token}/permintaan", perm_status)
    app.router.add_get("/dashboard/{token}", dash_page)
    app.router.add_get("/dashboard/{token}/data", dash_data)
    app.router.add_post("/dashboard/{token}/set", dash_set)
