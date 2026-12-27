# Flask GitHub Activity

<a href="README.md"><img src="docs/lang-tr-on.svg" alt="Türkçe" height="28"></a> <a href="README.en.md"><img src="docs/lang-en-off.svg" alt="English" height="28"></a>

Bir GitHub kullanıcısının son herkese açık etkinliklerini listeleyen ve günlere göre
grafiğini çizen bir Flask uygulaması.

<img src="docs/image2.png" width="600" alt="Bir kullanıcının günlük etkinlik sayısını gösteren çizgi grafik">

## Ne yapar?

- Etkinlikleri türü, deposu ve zamanıyla listeler.
- Günlük etkinlik sayısını grafik olarak çizer.
- Aynı veriyi JSON olarak da sunar.
- GitHub'a az istek gönderir: cevaplar 3 dakika bellekte tutulur, süre dolunca ETag ile
  yalnızca değişiklik olup olmadığı sorulur.

<img src="docs/image3.png" width="600" alt="Etkinliklerin tür, depo ve zaman bilgisiyle listesi">

## Çalıştırma

[Python](https://www.python.org) 3.12 veya üstü gerekir.

```bash
git clone https://github.com/NazliUnay/flask-github-activity.git
cd flask-github-activity/github-activity-flask
python -m venv .venv
```

Sanal ortamı etkinleştirin: Windows'ta `.venv\Scripts\activate`, Linux ve macOS'ta
`source .venv/bin/activate`. Ardından:

```bash
pip install -r requirements.txt
python app.py
```

Uygulama `http://localhost:5001` adresinde açılır.

### Docker ile

```bash
cd flask-github-activity/github-activity-flask
docker build -t flask-github-activity .
docker run --rm -p 5001:5001 flask-github-activity
```

### İstek sınırı

GitHub, kimliksiz isteklere saatlik bir sınır koyar. Sınırı yükseltmek için `GITHUB_TOKEN`
ortam değişkenine bir erişim anahtarı verilebilir. Anahtarı koda veya depoya yazmayın.

## Adresler

| Adres | Ne döner? |
| --- | --- |
| `/u?username=<ad>` | Etkinlik sayfası |
| `/api/u/<ad>/events?type=PushEvent` | JSON, `type` isteğe bağlı |
| `/charts/<ad>/events-per-day.png` | Grafik |
| `/healthz` | Uygulama çalışıyor mu? |

## Testler

```bash
pip install pytest
python -m pytest
```

Testler GitHub'a bağlanmaz, API cevaplarını taklit eder. Önbellek, ETag, grafik, hata
kodları ve geçersiz kullanıcı adları denenir.

## Sınırlar

- GitHub bu API'de yalnızca yakın tarihli etkinlikleri verir, tüm geçmişi göstermez.
- Önbellek bellektedir, uygulama yeniden başlayınca boşalır.

## Kullanılanlar

Python, Flask, Requests, Matplotlib, Gunicorn, Docker

[LinkedIn](https://www.linkedin.com/in/serife-nazli-unay/)
