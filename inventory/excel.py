from collections import defaultdict
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile
from zoneinfo import ZoneInfo

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from .source import SITE
from .units import add_unit_sheets


def export(name, records, output):
    book = Workbook()
    people = book.active
    people.title = "Akademisyenler"
    people.append(["Ad soyad", "Unvan", "Üniversite", "Kadro yeri", "Temel alan",
                   "Bilim alanı", "Anahtar kelime 1", "Anahtar kelime 2",
                   "Anahtar kelime 3", "YÖK profili"])
    groups = defaultdict(set)
    for row in sorted(records, key=lambda r: r["personelAdiSoyadi"]):
        terms = [row[f"anahtarkelime{i}Ad"] for i in range(1, 4)]
        url = SITE + "/academician-details?authorGuidId=" + row["authorGuidId"]
        people.append([row["personelAdiSoyadi"], row["kadroUnvanAdi"], name,
                       row["kadroYeri"], row["temelAlanAd"], row["bilimAlanAd"], *terms, url])
        people.cell(people.max_row, 10).hyperlink = url
        for category, term in [("Temel alan", row["temelAlanAd"]),
                               ("Bilim alanı", row["bilimAlanAd"]),
                               *(("Anahtar kelime", t) for t in terms)]:
            if term and term.strip():
                groups[category, term.strip()].add(row["authorGuidId"])
    summary = book.create_sheet("Alan envanteri")
    summary.append(["Alan türü", "Alan", "Akademisyen sayısı"])
    for (kind, term), ids in sorted(groups.items(), key=lambda p: (p[0][0], -len(p[1]), p[0][1])):
        summary.append([kind, term, len(ids)])
    info = book.create_sheet("Kapsam")
    info.append(["Gösterge", "Değer"])
    info.append(["Üniversite", name])
    info.append(["Çekim zamanı (İstanbul)", datetime.now(ZoneInfo("Europe/Istanbul")).isoformat(timespec="minutes")])
    info.append(["Aktif akademisyen", len(records)])
    info.append(["Kaynak", SITE + "/universities"])
    for sheet in book:
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="245674")
        for i, cells in enumerate(sheet.columns, 1):
            sheet.column_dimensions[get_column_letter(i)].width = min(85, max(len(str(c.value or "")) for c in cells) + 3)
            for cell in cells:
                if cell.data_type == "f":
                    cell.data_type = "s"
    add_unit_sheets(book, people)
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=output.parent, suffix=".xlsx", delete=False) as tmp:
        temp = Path(tmp.name)
    try:
        book.save(temp)
        temp.replace(output)
    finally:
        temp.unlink(missing_ok=True)
