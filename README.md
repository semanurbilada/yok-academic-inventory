# yok-academic-inventory

## YÖK Akademik · Alan envanteri

Bir üniversitenin aktif akademisyenlerini ve YÖK profillerinde bildirilen çalışma alanlarını filtrelenebilir bir Excel dosyasında toplar.

## Çalıştırma

Python 3.11 veya üzeriyle proje dizininde:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m inventory --config config.toml
```

Başka bir üniversite için `config.toml` içindeki `university` değerini YÖK listesindeki Türkçe veya İngilizce tam adla değiştirin. Her kurum için ayrı bir config ve çıktı yolu kullanabilirsiniz. Çıktı yolu config dosyasının konumuna göredir.

| Excel sayfası | İçerik |
| --- | --- |
| Akademisyenler | Unvan, kadro yeri, temel alan, bilim alanı, üç anahtar kelime ve profil bağlantısı |
| Alan envanteri | Her alan veya anahtar kelime için benzersiz akademisyen sayısı |
| Kapsam | Kurum, kaynak, veri çekim zamanı ve toplam kişi sayısı |

Boş alanlar YÖK listesindeki eksik bilgileri gösterir. Araştırma konuları yayınlardan türetilmez. Bir kişi birden fazla anahtar kelimede sayılabilir.

`inventory/source.py` kurum eşleştirmesini, sayfalamayı ve kayıt kontrollerini yürütür. `inventory/excel.py` çalışma kitabını üretir. Kaynak toplamı değişirse veya bir profil yinelenirse işlem durur. Başarılı çalıştırma seçili çıktı dosyasını yeniler.

[Kaynak: YÖK Akademik](https://akademik.yok.gov.tr/universities)

Her fakülte, yüksekokul ve rektörlük için ayrıca bir sekme oluşturulur. Gruplama kadro yolunda üniversiteden sonra gelen ilk birime dayanır.
