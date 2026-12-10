- [Türkçe](#türkçe)
- [English](#english)

## Türkçe

### YÖK Akademik alan envanteri

Seçtiğiniz üniversitenin aktif akademik kadrosunu ve YÖK Akademik profillerinde bildirilen çalışma alanlarını filtrelenebilir bir Excel dosyasında toplar.

#### Kurulum ve çalıştırma

Python 3.11 veya üzeri gerekir. Repoyu klonlayın veya indirin, ardından proje dizininde şu komutları çalıştırın:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m inventory --config config.toml
```

Windows PowerShell'de sanal ortamı etkinleştirmek için `source .venv/bin/activate` yerine `.\.venv\Scripts\Activate.ps1` kullanın.

`config.toml` dosyasındaki Piri Reis Üniversitesi adı örnektir. Başka bir üniversite seçmek için `university` değerini YÖK Akademik listesindeki Türkçe veya İngilizce tam adla değiştirin.

Varsayılan çıktı `output/<Üniversite adı> Akademik Envanter.xlsx` biçiminde adlandırılır. Özel bir dosya yolu kullanmak için yapılandırmaya `output = "output/rapor.xlsx"` gibi bir değer ekleyin. Göreli yollar yapılandırma dosyasının bulunduğu dizinden hesaplanır. Başarılı her çalıştırma seçili çıktı dosyasını yeniler.

#### Excel çıktısı

| Sayfa | İçerik |
| --- | --- |
| Akademisyenler | Ad soyad, unvan, üniversite, kadro yeri, temel alan, bilim alanı, üç anahtar kelime ve profil bağlantısı |
| Alan envanteri | Her alan veya anahtar kelime için benzersiz akademisyen sayısı |
| Kapsam | Üniversite, veri çekim zamanı, toplam aktif akademisyen sayısı ve kaynak |
| Fakülte ve birim sekmeleri | Kadro yolunda üniversiteden sonra gelen ilk birime göre gruplandırılmış akademisyenler |

Boş hücreler YÖK listesindeki eksik bilgileri gösterir. Çalışma alanları profil kayıtlarından alınır. Bir akademisyen birden fazla anahtar kelimede sayılabilir. Kaynak toplamı değişirse veya bir profil yinelenirse işlem durur.

Veri kaynağı [YÖK Akademik üniversite listesi](https://akademik.yok.gov.tr/universities).

Bağlantı hatası alırsanız YÖK Akademik adresinin komutu çalıştırdığınız ortamdan erişilebilir olduğunu kontrol edin. Bağlantı kurulamazsa komut hata nedenini gösterir ve mevcut Excel dosyasını korur.

#### Lisans

Projenin kaynak kodu ve belgeleri [MIT Lisansı](LICENSE) kapsamındadır. YÖK Akademik'ten alınan veriler ve bu verileri içeren Excel çıktıları lisansın kapsamı dışındadır.

## English

### YÖK Academic research area inventory

The tool collects a selected university's active academic staff and the research areas listed in their YÖK Academic profiles, then writes a filterable Excel workbook.

#### Setup and usage

Python 3.11 or later is required. Clone or download the repository, then run these commands from the project directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m inventory --config config.toml
```

On Windows PowerShell, use `.\.venv\Scripts\Activate.ps1` to activate the virtual environment in place of `source .venv/bin/activate`.

Piri Reis University is the example in `config.toml`. To select another university, set `university` to its full Turkish or English name as listed in YÖK Academic.

The default workbook path is `output/<University name> Akademik Envanter.xlsx`. To choose a custom path, set `output` in the configuration, for example `output = "output/report.xlsx"`. Relative paths are resolved from the directory containing the configuration file. Each successful run replaces the selected output file.

#### Excel output

| Worksheet | Contents |
| --- | --- |
| Akademisyenler (Academic staff) | Full name, title, university, appointment unit, broad field, discipline, three keywords, and profile link |
| Alan envanteri (Research area inventory) | Number of distinct academics per field or keyword |
| Kapsam (Scope) | University, retrieval time, total number of active academics, and data source |
| Faculty and unit worksheets | Academic staff grouped by the first unit after the university in the appointment hierarchy |

Blank cells indicate missing information in the YÖK list. Research areas come from profile records. An academic can count toward multiple keywords. The run stops if the total reported by the source changes or a profile appears twice.

The data source is the [YÖK Academic university list](https://akademik.yok.gov.tr/universities).

If you see a connection error, check whether you can reach YÖK Academic from the environment where you run the command. If the connection fails, the command reports the reason and preserves any existing workbook.

#### License

The project's source code and documentation are available under the [MIT License](LICENSE). Data retrieved from YÖK Academic and Excel files containing that data fall outside the license's scope.
