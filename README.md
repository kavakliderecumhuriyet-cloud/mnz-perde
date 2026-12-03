# MNZ Perde – Web Sitesi

MNZ Perde'nin web sitesi (Buca / İzmir): özel ölçü perde, stor, zebra, plise, ahşap jaluzi, motorlu perde, duvar kağıdı, iç mimari ve akıllı ev sistemleri.

- Yayın: GitHub Pages (Branch `main`, root) · Alan adı: https://mnzperde.com
- Ölçü randevu formu WhatsApp'a (0542 306 66 04) hazır mesaj olarak gider
- Yazı tipleri yerel (`assets/fonts`), çerez yönetimi `assets/consent.js`

## Aufbau (Deutsch)

Die Startseite ist eine Single-Page-Seite. Jeder Bereich hat zusätzlich eine **eigene, echte Adresse**, damit Google ihn als eigene Seite erfasst:

| Bereich (Abschnitt-ID) | Adresse |
|---|---|
| Startseite (`top`) | `/` |
| Son İşlerimiz (`galeri`) | `/son-islerimiz/` |
| Ürünler (`urunler`) | `/urunler/` |
| Perdenizi Deneyin (`dene`) | `/perdenizi-deneyin/` |
| Nasıl Çalışıyoruz (`surec`) | `/nasil-calisiyoruz/` |
| İç Mimari (`ic-mimari`) | `/ic-mimari/` |
| Buca ve Çevresi (`buca`) | `/buca-ve-cevresi/` |
| İletişim (`iletisim`) | `/iletisim/` |

- **Vorlage ist `index.html`** im Hauptordner. Die Ordner der Tabelle oben (z. B. `urunler/index.html`) werden daraus **erzeugt** – dort nichts von Hand ändern.
- Jede erzeugte Seite hat eigenen `<title>`, eigene `meta description`, eigenen `canonical`-Link und eigene `og:url` / `og:title` / `og:description`. Die Texte stehen in `scripts/routes.json`.
- Menüwechsel laufen ohne Neuladen (`history.pushState`); die Zurück-Taste funktioniert. Alte Links wie `/#urunler` werden automatisch auf `/urunler/` umgestellt.
- Alle Bilder, CSS- und Skript-Pfade sind absolut (`/assets/…`), damit sie auch in den Unterordnern laden.

## Wann welches Skript ausführen?

Python 3 genügt, keine Pakete nötig. Im Hauptordner des Repos:

| Wann? | Befehl |
|---|---|
| Nach **jeder** Änderung an `index.html` oder `scripts/routes.json` (Texte, Bilder, neuer Bereich, neuer Titel) | `python3 scripts/build_routes.py` |
| Nach Änderungen an den Leistungsseiten (`/buca-perde/`, `/plise-perde/` …) | `python3 scripts/build_service_pages.py` und danach `python3 scripts/build_routes.py` |
| Nach Änderungen an Çerez Politikası / KVKK Aydınlatma Metni | `python3 scripts/build_legal_pages.py` |

`build_routes.py` schreibt außerdem `sitemap.xml` neu (alle Bereiche, Leistungsseiten und Rechtstexte). Danach committen und pushen – GitHub Pages veröffentlicht automatisch.

**Neuen Bereich hinzufügen:** In `index.html` einen `<section id="…">` anlegen, im Menü mit `href="/neue-adresse/"` verlinken, in `scripts/routes.json` einen Eintrag (`id`, `path`, `title`, `description`) ergänzen und `python3 scripts/build_routes.py` ausführen.

İletişim: Menderes Mah., Erdem Cd. No:167/A, 35370 Buca / İzmir · Instagram [@mnzperde](https://www.instagram.com/mnzperde/)
