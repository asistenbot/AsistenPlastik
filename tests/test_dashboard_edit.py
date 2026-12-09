"""Tes tab Price List & Edit item di dashboard (pakai Sheets palsu)."""
import asyncio

from aiohttp import web
from aiohttp.test_utils import TestClient, TestServer

import config
import stokweb


def _app(sheets):
    sheets._ws(config.SHEET_LINKORDER).append_row(["tok123", "@owner", "YA", "2026-12-09"])
    app = web.Application()
    stokweb.add_stok_routes(app, lambda: sheets)
    return app


def _run(coro):
    return asyncio.new_event_loop().run_until_complete(coro)


def _order(sheets):
    return sheets.add_order("Pillow Cake", "08", "Jl. Aceh", "Kirim", [
        {"item_code": "PCT", "nama_item": "Pillow Cake XL", "kategori": "PILLOW CAKE", "qty": 3000,
         "satuan": "Piece", "harga_satuan": 1600},
        {"item_code": "PCG", "nama_item": "Pillow Cake L", "kategori": "PILLOW CAKE", "qty": 150,
         "satuan": "Piece", "harga_satuan": 915},
    ])


def test_edit_item_qty_dan_harga(sheets):
    inv = _order(sheets)

    async def go():
        async with TestClient(TestServer(_app(sheets))) as c:
            j = await (await c.get(f"/dashboard/tok123/itemsinv?inv={inv}")).json()
            assert j["ok"] and len(j["items"]) == 2
            r = await c.post("/dashboard/tok123/edititem", json={"invoice": inv, "items": [
                {"code": "PCT", "qty": 150, "harga": 1600}, {"code": "PCG", "qty": 3000, "harga": 900}]})
            return await r.json()
    j = _run(go())
    assert j == {"ok": True, "n": 2}
    rows = {r["Item_Code"]: r for r in sheets.get_order_items(inv)}
    assert float(rows["PCT"]["Qty"]) == 150 and float(rows["PCT"]["Subtotal"]) == 150 * 1600
    assert float(rows["PCG"]["Qty"]) == 3000 and float(rows["PCG"]["Subtotal"]) == 3000 * 900


def test_edit_item_lunas_ditolak(sheets):
    inv = _order(sheets)
    sheets.mark_order_lunas(inv)

    async def go():
        async with TestClient(TestServer(_app(sheets))) as c:
            r = await c.post("/dashboard/tok123/edititem", json={"invoice": inv, "items": [
                {"code": "PCT", "qty": 1, "harga": 1600}]})
            return r.status, await r.json()
    st, j = _run(go())
    assert st == 400 and not j["ok"]


def test_edit_item_token_salah(sheets):
    inv = _order(sheets)

    async def go():
        async with TestClient(TestServer(_app(sheets))) as c:
            return (await c.post("/dashboard/salah/edititem", json={"invoice": inv, "items": []})).status
    assert _run(go()) == 404


def test_pricelist_edit(sheets):
    ws = sheets._ws(config.SHEET_PRICELIST)
    h = ws.row_values(1)
    row = [""] * len(h)
    row[h.index("Item_Code")], row[h.index("Nama")], row[h.index("Harga_Jual")] = "PCT", "Pillow Cake XL", "1600"
    ws.append_row(row)

    async def go():
        async with TestClient(TestServer(_app(sheets))) as c:
            r = await c.post("/dashboard/tok123/setharga", json={"code": "pct", "field": "Harga_Jual", "value": "1.750"})
            j = await r.json()
            lst = await (await c.get("/dashboard/tok123/pricelist")).json()
            return j, lst
    j, lst = _run(go())
    assert j["ok"]
    assert [i["jual"] for i in lst["items"] if i["code"] == "PCT"] == ["1750"]
