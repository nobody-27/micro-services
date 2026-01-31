"""Excel parsing and phone deduplication."""
import openpyxl


def parse_phones_from_excel(path: str) -> list[str]:
    """Extract phone-like values from all cells in workbook."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    phones = []
    for sheet in wb.worksheets:
        for row in sheet.iter_rows(values_only=True):
            for cell in row:
                if cell is not None:
                    s = str(cell).strip()
                    if s and s.replace("+", "").replace("-", "").replace(" ", "").isdigit():
                        phones.append(s)
    wb.close()
    return phones


def dedupe_phones(phones: list[str]) -> list[str]:
    """Deduplicate by normalized digits; keep first occurrence."""
    seen = set()
    out = []
    for p in phones:
        n = "".join(c for c in p if c.isdigit())
        if n and n not in seen:
            seen.add(n)
            out.append(p)
    return out
