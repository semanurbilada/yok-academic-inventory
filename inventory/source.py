"""YÖK Akademik üniversite seçimi ve sayfalı akademisyen listesi."""
import json
import time
import unicodedata
from urllib.parse import urlencode
from urllib.request import Request, urlopen

SITE = "https://akademik.yok.gov.tr"


def get(path, **params):
    url = SITE + "/api/" + path + "?" + urlencode(params)
    request = Request(url, headers={"Referer": SITE + "/search-results"})
    with urlopen(request, timeout=60) as response:
        payload = json.load(response)
    if not payload["result"]:
        raise RuntimeError(payload.get("errorMessage") or "YÖK isteği başarısız")
    return payload["data"]


def normalize(name):
    folded = name.casefold().replace("ı", "i")
    return " ".join("".join(c for c in unicodedata.normalize("NFKD", folded)
                            if not unicodedata.combining(c)).split())


def collect(university):
    options = get("genel/birim-list", listVal=1)
    matches = [item for item in options if normalize(university) in
               {normalize(item["label"]), normalize(item.get("labelEn") or "")}]
    if len(matches) != 1:
        raise ValueError(f"Üniversite eşleştirilemedi: {university}")
    selected = matches[0]
    records = {}
    page = 1
    expected = None
    while True:
        result = get("akademisyen/list", page=page, size=100,
                     birimId=selected["value"], aktifAkademisyen="true")
        if expected is None:
            expected = result["totalElements"]
        if result["totalElements"] != expected:
            raise RuntimeError("Tarama sırasında kaynak toplamı değişti.")
        for row in result["data"]:
            if normalize(row["universiteAd"]) != normalize(selected["label"]):
                raise RuntimeError("Kaynak farklı bir üniversite döndürdü.")
            key = row["authorGuidId"]
            if not key or key in records:
                raise RuntimeError("Eksik veya yinelenen profil kimliği.")
            records[key] = row
        if page >= result["totalPages"]:
            break
        time.sleep(1)
        page += 1
    if len(records) != expected:
        raise RuntimeError(f"Eksik envanter: {len(records)}/{expected}")
    return selected["label"], list(records.values())
