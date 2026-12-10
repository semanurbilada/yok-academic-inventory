"""Kadro yolundaki üniversiteye bağlı ilk birim için bir sekme oluştur."""
import re
from copy import copy


def add_unit_sheets(book, people):
    units = {}
    for row in list(people.rows)[1:]:
        parts = str(row[3].value or "").split("/")
        unit = parts[1].strip() if len(parts) > 1 else ""
        units.setdefault(unit or "Birimi belirtilmemiş", []).append(row)

    for unit, rows in sorted(units.items()):
        base = re.sub(r"[\\/*?:\[\]]", "-", unit).strip("'") or "Birim"
        title = base[:31]
        number = 1
        while title.casefold() in {name.casefold() for name in book.sheetnames}:
            number += 1
            suffix = f" ({number})"
            title = base[:31-len(suffix)] + suffix
        sheet = book.create_sheet(title)
        for source in (people[1], *rows):
            sheet.append([cell.value for cell in source])
            for original, target in zip(source, sheet[sheet.max_row]):
                target.data_type = original.data_type
                target._style = copy(original._style)
                if original.hyperlink:
                    target.hyperlink = copy(original.hyperlink)
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for key, dimension in people.column_dimensions.items():
            sheet.column_dimensions[key].width = dimension.width
