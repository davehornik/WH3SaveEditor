# -*- coding: utf-8 -*-
"""Test obnovy pohybu: python test_movement.py <save s armádou, která se v tahu pohnula>

Najde síly se spotřebovaným pohybem, obnoví ho, uloží, znovu načte a zkontroluje, že
(1) velitel, vložení hrdinové i jednotky mají aktuální = plný a ujetou vzdálenost 0,
(2) zablokované síly (tábor, karavana na cestě…) zůstaly beze změny,
(3) nic jiného se v savu nezměnilo (počty jednotek, síla, hodnosti).
"""
import os
import sys
import tempfile

import esf
import tables
from esf import Record, Value


def all_force_ids(save):
    out = []
    for f in tables.factions(save):
        aa = f["record"].child("ARMY_ARRAY")
        for e in (aa.entries if aa else []):
            mf = next((c for c in e.children if isinstance(c, Record)
                       and c.name == "MILITARY_FORCE"), None)
            if mf is None:
                continue
            fid = next((c.value for c in mf.children
                        if isinstance(c, Value) and c.type_name == "u32"), None)
            if fid:
                out.append((f["key"], fid))
    return out


def snapshot(save, fid):
    chars, units = tables._force_ap_holders(save, fid)
    rows = []
    for h in chars + units:
        cur, full, blk = tables._ap_state(h)
        moved = h.children[1].value if h.name == "LOCOMOTABLE_ACTION_POINTS" else None
        rows.append((h.name, cur.value, full, blk, moved))
    return rows


def unit_fingerprint(save, faction_key):
    return [(u["unit_id"], u["unit_key"], u["hp"].value, u["hp_max"].value, u["rank"].value)
            for u in tables.units(save, faction_key)]


path = sys.argv[1]
save = esf.SaveFile(path)
forces = all_force_ids(save)
print("sil v savu:", len(forces))

spent, blocked, full_already = [], [], []
for key, fid in forces:
    m = tables.force_movement(save, fid)
    if m["blocked"]:
        blocked.append((key, fid))
    elif m["pct"] is not None and m["pct"] < 100:
        spent.append((key, fid, m["pct"]))
    else:
        full_already.append((key, fid))
print("spotřebovaný pohyb: %d, zablokováno: %d, plný: %d" % (len(spent), len(blocked), len(full_already)))
assert spent, "save nemá žádnou sílu se spotřebovaným pohybem"

factions_touched = sorted({k for k, _, _ in spent})
before_units = {k: unit_fingerprint(save, k) for k in factions_touched[:3]}
before_blocked = {fid: snapshot(save, fid) for _, fid in blocked}

done = 0
for key, fid, pct in spent:
    r = tables.restore_movement(save, fid)
    assert not r["blocked"] and r["changed"] > 0, (key, fid, pct, r)
    assert tables.force_movement(save, fid) == {"pct": 100, "blocked": False}
    done += 1
for key, fid in blocked:
    r = tables.restore_movement(save, fid)
    assert r == {"changed": 0, "blocked": True}, (key, fid, r)
for key, fid in full_already[:200]:
    r = tables.restore_movement(save, fid)
    assert r["changed"] == 0 and not r["blocked"], (key, fid, r, snapshot(save, fid))
print("obnoveno sil:", done)

out = os.path.join(tempfile.gettempdir(), "wh3_movement_test.save")
save.save(out)
again = esf.SaveFile(out)
for key, fid, pct in spent:
    for name, cur, full, blk, moved in snapshot(again, fid):
        assert not blk and cur >= full, (key, fid, name, cur, full)
        if name == "LOCOMOTABLE_ACTION_POINTS":
            assert moved == 0, (key, fid, moved)
    assert tables.force_movement(again, fid)["pct"] == 100
for _, fid in blocked:
    assert snapshot(again, fid) == before_blocked[fid], fid
for k, fp in before_units.items():
    assert unit_fingerprint(again, k) == fp, k
assert len(all_force_ids(again)) == len(forces)
os.remove(out)
print("OK: po uložení a načtení mají obnovené síly 100 %, zablokované a ostatní data beze změny")
