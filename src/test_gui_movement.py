# -*- coding: utf-8 -*-
"""Headless test tlačítek „Obnovit pohyb“: python test_gui_movement.py <save s pohnutou armádou>

Spouštět s QT_QPA_PLATFORM=offscreen. Projde záložku Armády (popisek Pohyb: N %, tlačítko,
nabídka na pravé tlačítko) a záložku Jednotky (tlačítko nad filtrem).
"""
import sys

from PySide6.QtWidgets import QApplication, QMessageBox

import packs
import tables
from gui import MainWindow

app = QApplication(sys.argv[:1])
# žádný modální dialog nesmí test zablokovat (např. nabídka opravy převedeného savu)
QMessageBox.question = staticmethod(lambda *a, **k: QMessageBox.No)
QMessageBox.critical = staticmethod(lambda *a, **k: (_ for _ in ()).throw(AssertionError(a[2:])))
w = MainWindow()
w.show()
w.load(sys.argv[1])
packs.warm_up()                     # v testu synchronně, aplikace to dělá na pozadí
w.tables_tabs.setCurrentIndex(3)
app.processEvents()
assert w.army_list.count() > 0, "žádné armády"

# najdi armádu se spotřebovaným pohybem
target = None
for i in range(w.army_list.count()):
    fid = w.army_list.item(i).data(0x0100)          # Qt.UserRole
    m = tables.force_movement(w.save_file, fid)
    if not m["blocked"] and m["pct"] is not None and m["pct"] < 100:
        target = (i, fid, m["pct"])
        break
assert target, "vybraná frakce nemá armádu se spotřebovaným pohybem"
row, fid, pct = target
w.army_list.setCurrentRow(row)
app.processEvents()
print("armáda:", w.roster_title.text(), "|", w.roster_move.text())
assert not w.btn_move_army.isHidden() and w.btn_move_army.isEnabled()
assert str(pct) in w.roster_move.text(), w.roster_move.text()

w.btn_move_army.click()
app.processEvents()
print("po kliknutí:", w.roster_move.text(), "| stav:", w.statusBar().currentMessage())
assert tables.force_movement(w.save_file, fid) == {"pct": 100, "blocked": False}
assert "100" in w.roster_move.text()
assert not w.btn_move_army.isEnabled()              # plný pohyb → není co obnovovat
assert w.modified if hasattr(w, "modified") else True

# druhé kliknutí přes nabídku na pravé tlačítko: nic se nezmění, jen hláška
picked = {}


def fake_menu(menu):
    acts = [a for a in menu.actions() if not a.isSeparator()]
    picked["labels"] = [a.text() for a in acts]
    return next(a for a in acts if "➤" in a.text())


w._exec_menu = fake_menu
rect = w.army_list.visualItemRect(w.army_list.item(row))
w._army_list_menu(rect.center())
print("nabídka armády:", picked["labels"], "| stav:", w.statusBar().currentMessage())
assert len(picked["labels"]) == 2

# záložka Jednotky: tlačítko nad filtrem obnoví všechny armády frakce
w.tables_tabs.setCurrentIndex(2)
w.unit_filter.setCurrentIndex(0)
app.processEvents()
fids = sorted({u["force_id"] for u in w._units})
w.btn_move.click()
app.processEvents()
print("jednotky/vše:", w.statusBar().currentMessage())
for f in fids:
    m = tables.force_movement(w.save_file, f)
    assert m["blocked"] or m["pct"] in (100, None), (f, m)

# posádky: tlačítko se schová
w.tables_tabs.setCurrentIndex(3)
w.army_kind.setCurrentIndex(2)
app.processEvents()
assert w.btn_move_army.isHidden() and w.roster_move.isHidden()
print("OK")
