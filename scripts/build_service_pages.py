#!/usr/bin/env python3
"""Erzeugt die Leistungsseiten (/buca-perde/, /plise-perde/ …). Ausführen nach Textänderungen hier:  python3 scripts/build_service_pages.py
MNZ Perde – lokale Leistungsseiten generieren (Ordner/index.html, absolute Pfade)."""
import json, os, html
import pathlib
R = str(pathlib.Path(__file__).resolve().parent.parent) + '/'
BASE = 'https://mnzperde.com'
WA = 'https://wa.me/905423066604?text='
from urllib.parse import quote

NAV = [('/buca-perde/', 'Buca Perde'), ('/plise-perde/', 'Plise'), ('/zebra-perde/', 'Zebra'), ('/stor-perde/', 'Stor'),
       ('/ahsap-jaluzi/', 'Ahşap Jaluzi'), ('/tul-fon-perde/', 'Tül & Fon'), ('/motorlu-perde/', 'Motorlu'), ('/hizmet-bolgeleri/', 'Bölgeler')]

def esc(t): return html.escape(t, quote=True)

def page(slug, title, desc, h1, kicker, lead, sections, faqs, service=None, swatch='p-plise', wa_text='Merhaba MNZ Perde, bilgi almak istiyorum.'):
    url = f'{BASE}/{slug}/'
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": BASE + '/'},
              {"@type": "ListItem", "position": 2, "name": h1, "item": url}]
    schema = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}]
    if service:
        schema.append({"@context": "https://schema.org", "@type": "Service", "name": service, "serviceType": service, "url": url,
                       "description": desc, "provider": {"@id": BASE + '/#business', "@type": "HomeGoodsStore", "name": "MNZ Perde",
                       "telephone": "+90 542 306 66 04", "address": {"@type": "PostalAddress", "streetAddress": "Menderes Mah., Erdem Cd. No:167/A",
                       "addressLocality": "Buca", "addressRegion": "İzmir", "postalCode": "35370", "addressCountry": "TR"}},
                       "areaServed": [{"@type": "City", "name": n} for n in ["Buca", "Karabağlar", "Gaziemir", "Bornova", "Konak", "İzmir"]]})
    if faqs:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == "/" + slug + "/" else ""}>{esc(t)}</a>' for h, t in NAV)
    body = ''.join(f'<section class="blk"><h2>{esc(h)}</h2>{c}</section>' for h, c in sections)
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    related = ''.join(f'<a href="{h}">{esc(t)}</a>' for h, t in NAV if h != '/' + slug + '/')
    doc = f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="MNZ Perde">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/hero-poster.jpg">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#1E1C1A">
<link rel="preload" href="/assets/fonts/fraunces-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/consent.css"><link rel="stylesheet" href="/assets/page.css">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap bar">
  <a class="logo" href="/"><img src="/assets/logo.webp" width="44" height="44" alt="MNZ Perde logosu"><span>MNZ PERDE<small>BUCA · İZMİR</small></span></a>
  <a class="btn btn-dark call" href="tel:+905423066604">☎ <span>0542 306 66 04</span></a>
</div><nav class="wrap subnav" aria-label="Hizmetler">{nav}</nav></header>
<main>
<section class="hero"><div class="wrap hero-grid">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Ana sayfa</a> › <span>{esc(h1)}</span></nav>
    <span class="eyebrow">{esc(kicker)}</span>
    <h1>{esc(h1)}</h1>
    <p class="lead">{lead}</p>
    <div class="cta"><a class="btn btn-dark" href="/iletisim/">Ölçü randevusu al →</a><a class="btn btn-wa" href="{WA}{quote(wa_text)}" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
  <div class="visual glass"><div class="swatch {swatch}"></div><div class="vcap"><b>MNZ Perde</b><span>Menderes Mah., Erdem Cd. 167/A · Buca</span></div></div>
</div></section>
<div class="wrap content">
  <div class="main-col">{body}
    <section class="blk"><h2>Sık sorulan sorular</h2><div class="faq">{faq_html}</div></section>
  </div>
  <aside class="side">
    <div class="box glass"><h3>Mağazamız</h3><p><b>MNZ Perde</b><br>Menderes Mah., Erdem Cd. No:167/A<br>35370 Buca / İzmir</p>
      <p><a href="tel:+905423066604"><b>0542 306 66 04</b></a></p><p>Pzt – Cmt: 08:30 – 20:30<br>Pazar: kapalı</p>
      <a class="btn btn-dark full" href="https://www.google.com/maps/dir/?api=1&destination=MNZ+Perde&destination_place_id=ChIJuXHRw0XZuxQRnCc8f793rPI" target="_blank" rel="noopener">Yol tarifi al</a>
      <a class="btn btn-line full" href="https://search.google.com/local/writereview?placeid=ChIJuXHRw0XZuxQRnCc8f793rPI" target="_blank" rel="noopener">★ Google'da yorum yazın</a></div>
    <div class="box glass"><h3>Diğer hizmetler</h3><div class="rel">{related}</div></div>
  </aside>
</div>
<section class="band"><div class="wrap band-in"><p><b>Buca'da perde için:</b> ölçüye gelelim, kumaşı birlikte seçelim, imalat ve montajı biz yapalım.</p>
<a class="btn btn-brass" href="{WA}{quote(wa_text)}" target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></section>
</main>
<footer><div class="wrap foot">
  <div><b>MNZ Perde</b> · Menderes Mah., Erdem Cd. No:167/A, 35370 Buca / İzmir · <a href="tel:+905423066604">0542 306 66 04</a> · Pzt–Cmt 08:30–20:30</div>
  <div class="flinks"><a href="/">Ana sayfa</a><a href="/hizmet-bolgeleri/">Hizmet bölgeleri</a><a href="/cerez-politikasi.html">Çerez Politikası</a><a href="/kvkk-aydinlatma-metni.html">KVKK Aydınlatma Metni</a><a href="#" data-cc-open role="button">Çerez Tercihleri</a></div>
</div></footer>
<a class="wa-float" href="{WA}{quote(wa_text)}" target="_blank" rel="noopener" aria-label="WhatsApp ile yazın"><svg viewBox="0 0 24 24" width="30" height="30"><path fill="#fff" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.06c-.24.68-1.42 1.31-1.95 1.36-.5.05-.97.23-3.28-.68-2.78-1.1-4.55-3.95-4.69-4.13-.13-.18-1.12-1.49-1.12-2.84s.71-2.01.96-2.29c.25-.27.55-.34.73-.34h.52c.17 0 .4-.06.62.47.24.56.8 1.94.87 2.08.07.14.12.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.52 1.9 1.05.94 1.93 1.23 2.2 1.37.27.14.43.12.59-.07.16-.18.68-.8.86-1.07.18-.27.36-.23.61-.14.25.09 1.6.75 1.87.89.27.14.46.2.52.32.07.11.07.66-.17 1.33Z"/></svg></a>
<script src="/assets/consent.js"></script>
</body>
</html>
'''
    os.makedirs(R + slug, exist_ok=True)
    open(R + slug + '/index.html', 'w').write(doc)
    return url

P = lambda *xs: ''.join(f'<p>{x}</p>' for x in xs)
UL = lambda *xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
L = lambda h, t: f'<a href="{h}">{t}</a>'

STEPS = UL('<b>Keşif ve ölçü:</b> Evinize gelir, pencerelerinizi yerinde ölçeriz.',
           '<b>Seçim:</b> Kumaşı, rengi ve sistemi kartelalardan birlikte seçeriz; net fiyatı keşifte veririz.',
           '<b>İmalat:</b> Perdeleriniz aldığımız ölçülere göre hazırlanır.',
           '<b>Montaj:</b> Ekibimiz temiz ve özenli montajla teslim eder, kullanımı gösterir.')

urls = []
urls.append(page('buca-perde', 'Buca Perde | Buca\'da Perdeci – MNZ Perde, Menderes Mah.',
  'Buca\'da perdeci: MNZ Perde, Menderes Mah. Erdem Cd. 167/A. Tül, fon, plise, zebra, stor perde ve ahşap jaluzi; ölçü, imalat ve montaj. Pzt–Cmt 08:30–20:30.',
  'Buca Perde', 'Buca\'da perdeci', 'MNZ Perde, Buca Menderes Mahallesi\'nde, Erdem Caddesi\'ndeki mağazasıyla Buca\'nın tüm mahallelerine özel ölçü perde, jaluzi ve montaj hizmeti veriyor.',
  [('Buca\'da perde için neden MNZ Perde?', UL(
      '<b>Ölçüden montaja tek ekip:</b> Ölçüyü alan, imalatı yapan ve takan aynı ekip; arada aracı yok.',
      '<b>Plise perdede aynı gün montaj:</b> Özel ölçü plise perdelerde sabah alınan ölçünün imalatı ve montajı aynı gün akşam tamamlanır.',
      '<b>Geniş ürün yelpazesi:</b> ' + ', '.join([L('/tul-fon-perde/', 'tül ve fon perde'), L('/plise-perde/', 'plise'), L('/zebra-perde/', 'zebra'), L('/stor-perde/', 'stor perde'), L('/ahsap-jaluzi/', 'ahşap jaluzi'), L('/motorlu-perde/', 'motorlu perde')]) + ', duvar kağıdı ve döşemelik kumaş.',
      '<b>İç mimari ve akıllı ev:</b> Perdeyi mekânın tamamıyla birlikte düşünür, istenirse motorlu sistemleri akıllı eve bağlarız.',
      '<b>Mahallenizde:</b> Menderes\'teki mağazamıza uğrayıp kartelaları yerinde inceleyebilirsiniz.')),
   ('Buca\'da hizmet verdiğimiz mahalleler', P('Menderes, Şirinyer, Kuruçeşme, Adatepe, Yıldız, Dumlupınar, Kaynaklar, Tınaztepe, Çamlık, Hasanağa, Buca Koop, Evka-1 ve Buca\'nın diğer tüm mahallelerine ölçü ve montaj için geliyoruz. Çevre ilçeler için ' + L('/hizmet-bolgeleri/', 'hizmet bölgeleri') + ' sayfamıza bakabilirsiniz.')),
   ('Nasıl çalışıyoruz?', STEPS)],
  [('Buca\'da mağazanız nerede?', 'Mağazamız Menderes Mahallesi, Erdem Caddesi No:167/A, 35370 Buca / İzmir adresindedir. Pazartesi–Cumartesi 08:30–20:30 arası açığız, pazar kapalıyız.'),
   ('Buca\'nın hangi mahallelerine ölçüye geliyorsunuz?', 'Buca\'nın tüm mahallelerine ölçü ve montaj için geliyoruz. Karabağlar, Gaziemir, Bornova ve Konak gibi çevre ilçelere de hizmet veriyoruz.'),
   ('Plise perdede gerçekten aynı gün montaj var mı?', 'Evet. Özel ölçü plise perdelerde sabah alınan ölçülerin imalatını ve montajını aynı gün akşam tamamlıyoruz. Yoğunluğa göre tarihi randevuda netleştiriyoruz.'),
   ('Randevuyu nasıl alırım?', 'Telefonla 0542 306 66 04 numarasından, WhatsApp üzerinden ya da sitemizdeki ölçü randevusu formuyla randevu alabilirsiniz.')],
  service='Perde ve jaluzi satış, ölçü ve montaj – Buca', swatch='p-fon', wa_text='Merhaba MNZ Perde, Buca\'dan yazıyorum, perde için ölçü randevusu almak istiyorum.'))

urls.append(page('plise-perde', 'Plise Perde İzmir | Cam Balkon Plise, Aynı Gün Montaj – MNZ Perde Buca',
  'Buca ve İzmir\'de özel ölçü plise perde: cam balkon ve pencereler için, aşağıdan ve yukarıdan açılabilir. Sabah ölçü, akşam montaj. MNZ Perde ☎ 0542 306 66 04',
  'Plise Perde İzmir', 'Cam balkon plise perde', 'Cam balkonlar ve özel ölçülü pencereler için plise perde. Buca\'daki mağazamızda sabah aldığımız ölçünün <b>imalatını ve montajını aynı gün akşam</b> tamamlıyoruz.',
  [('Plise perde nedir?', P('Plise perde, akordeon gibi katlanan ince pileli kumaştan oluşur. Hem aşağıdan hem yukarıdan açılabildiği için ışığı ve mahremiyeti aynı anda ayarlamanızı sağlar. Az yer kaplar; cam balkon profillerine ve dar pencere kanatlarına uygun şekilde monte edilir.')),
   ('Nerelerde kullanılır?', UL('Cam balkonlar ve kış bahçeleri', 'Çatı ve vasistas pencereler', 'Dar ya da özel ölçülü pencere kanatları', 'Ofis ve mağaza camları')),
   ('Neden MNZ Perde\'den plise?', UL('<b>Aynı gün montaj:</b> Sabah ölçü, akşam montaj.', '<b>Yerinde ölçü:</b> Milimetrik ölçüyü biz alırız; ölçünün sorumluluğu bizde.', '<b>Kumaş seçenekleri:</b> Tül görünümlüden karartmaya kadar farklı ışık geçirgenlikleri kartelamızda.', '<b>Buca\'da mağaza:</b> Menderes\'teki mağazamızda örnekleri görebilirsiniz.')),
   ('Süreç', STEPS)],
  [('Plise perde montajı aynı gün yapılıyor mu?', 'Evet, özel ölçü plise perdelerde sabah alınan ölçünün imalatı ve montajı aynı gün akşam tamamlanır. Kesin saat yoğunluğa göre randevuda belirlenir.'),
   ('Cam balkonuma plise takılabilir mi?', 'Çoğu cam balkon sistemine plise perde monte edilebilir. Profilinize uygun bağlantıyı keşifte yerinde belirliyoruz.'),
   ('Plise perde aşağıdan ve yukarıdan açılır mı?', 'Evet, çift yönlü sistemlerde perdeyi hem aşağıdan hem yukarıdan açarak ışığı ve mahremiyeti ayarlayabilirsiniz.'),
   ('Ölçüyü kendim alabilir miyim?', 'Alabilirsiniz, ancak plise sistemlerde birkaç milimetrelik hata perdenin çalışmasını etkiler. Bu yüzden ölçüyü yerinde bizim almamızı öneriyoruz.')],
  service='Plise perde', swatch='p-plise', wa_text='Merhaba MNZ Perde, cam balkon için plise perde hakkında bilgi almak istiyorum.'))

urls.append(page('zebra-perde', 'Zebra Perde Buca İzmir | Özel Ölçü Zebra Perde – MNZ Perde',
  'Buca\'da özel ölçü zebra perde: dolu ve tül şeritlerle ışığı tek hareketle ayarlayın. Ölçü, imalat ve montaj MNZ Perde\'den. ☎ 0542 306 66 04',
  'Zebra Perde', 'Özel ölçü zebra perde', 'Dolu ve tül şeritlerin üst üste kaymasıyla ışığı tek hareketle ayarlayan zebra perdeler; salon, yatak odası ve ofisler için Buca\'da ölçüye özel üretim ve montaj.',
  [('Zebra perde nasıl çalışır?', P('Zebra perde, opak ve tül şeritlerin dönüşümlü dizildiği çift katmanlı bir stor sistemidir. Şeritleri hizaladığınızda içeriye ışık girer, kaydırdığınızda oda kararır. Böylece tek bir perdeyle hem gün ışığını hem mahremiyeti kontrol edersiniz.')),
   ('Avantajları', UL('Işık ayarı tek hareketle', 'Sade, modern görünüm; az yer kaplar', 'Pencere içine ya da üstüne montaj seçenekleri', 'Motorlu sistemle ' + L('/motorlu-perde/', 'akıllı eve bağlanabilir'))),
   ('Renk ve kumaş seçimi', P('Krem, gri, antrasit ve ahşap tonları gibi farklı renkleri ve dokuları Menderes\'teki mağazamızda ya da keşifte kartelalardan birlikte seçiyoruz. Ana sayfamızdaki ' + L('/perdenizi-deneyin/', 'perde deneme aracında') + ' farklı tipleri karşılaştırabilirsiniz.')),
   ('Süreç', STEPS)],
  [('Zebra perde mi stor perde mi?', 'Stor perde tek parça kumaştır ve aşağı-yukarı sarılır. Zebra perde ise şeritleri kaydırarak ışığı kademeli ayarlamanıza izin verir. Işık kontrolü önemliyse zebra, sade ve tam karartma isteniyorsa blackout stor uygundur.'),
   ('Zebra perde motorlu olabilir mi?', 'Evet, birçok zebra sistemi motorla çalışacak şekilde yapılabilir ve kumanda ya da telefonla kontrol edilebilir. Uygunluğu keşifte yerinde değerlendiriyoruz.'),
   ('Buca dışına montaja geliyor musunuz?', 'Evet, Buca\'nın yanı sıra Karabağlar, Gaziemir, Bornova ve Konak gibi çevre ilçelere de geliyoruz.')],
  service='Zebra perde', swatch='p-zebra', wa_text='Merhaba MNZ Perde, zebra perde hakkında bilgi almak istiyorum.'))

urls.append(page('stor-perde', 'Stor Perde Buca İzmir | Blackout ve Tül Stor – MNZ Perde',
  'Buca\'da özel ölçü stor perde: mutfak, çocuk odası ve ofis için sade, pratik ve kolay temizlenen storlar; blackout seçenekleri. MNZ Perde ☎ 0542 306 66 04',
  'Stor Perde', 'Özel ölçü stor perde', 'Sade görünümü, kolay kullanımı ve pratik temizliğiyle stor perdeler; mutfak, çocuk odası, banyo ve ofisler için Buca\'da ölçüye özel.',
  [('Stor perde kimler için uygun?', P('Az yer kaplayan, tek parça ve kolay kullanılan bir perde arıyorsanız stor perde iyi bir seçimdir. Zincirle ya da motorla aşağı-yukarı sarılır; pencere içine veya üstüne monte edilebilir.')),
   ('Kumaş seçenekleri', UL('<b>Blackout:</b> Yatak odaları ve ev sinemaları için tam karartma', '<b>Dim-out:</b> Işığı azaltan, oda aydınlığını koruyan kumaşlar', '<b>Tül / screen:</b> Dışarıyı görmeye devam ederek güneşi kıran kumaşlar')),
   ('Kapalı kasa ve zincir seçenekleri', P('Tozdan korunması ve daha düzenli bir görünüm için kapalı kasa, uzun ömür için metal zincir gibi seçenekleri keşifte birlikte değerlendiriyoruz. Motorlu kullanım için ' + L('/motorlu-perde/', 'motorlu perde') + ' sayfamıza bakabilirsiniz.')),
   ('Süreç', STEPS)],
  [('Stor perde nasıl temizlenir?', 'Kumaşın türüne göre değişir; çoğu stor perde nemli bezle silinerek temizlenebilir. Kumaşınıza uygun bakım bilgisini teslimde veriyoruz.'),
   ('Blackout stor odayı tamamen karartır mı?', 'Blackout kumaş ışığı büyük ölçüde keser. Kenarlardan sızmayı azaltmak için doğru montaj tipini keşifte birlikte belirliyoruz.'),
   ('Mutfak için hangi stor uygun?', 'Mutfaklarda silinebilir, leke tutmayan kumaşlar tercih edilir. Uygun seçenekleri kartelamızda gösteriyoruz.')],
  service='Stor perde', swatch='p-stor', wa_text='Merhaba MNZ Perde, stor perde hakkında bilgi almak istiyorum.'))

urls.append(page('ahsap-jaluzi', 'Ahşap Jaluzi Buca İzmir | Özel Ölçü Ahşap Jaluzi – MNZ Perde',
  'Buca\'da özel ölçü ahşap jaluzi: doğal doku, sıcak atmosfer ve lamellerle hassas ışık kontrolü. Ölçü ve montaj MNZ Perde\'den. ☎ 0542 306 66 04',
  'Ahşap Jaluzi', 'Doğal ahşap jaluzi', 'Doğal ahşap dokusu ve lamelleri çevirerek ışığın yönünü bile ayarlayabildiğiniz ahşap jaluziler; çalışma odası, salon ve ofisler için Buca\'da ölçüye özel.',
  [('Ahşap jaluzinin farkı', P('Ahşap jaluzide lameller hem aşağı-yukarı toplanır hem de kendi ekseninde döner. Böylece ışığı tamamen kesmeden yönlendirebilir, mahremiyeti korurken odayı aydınlık tutabilirsiniz. Doğal doku mekâna sıcak ve şık bir hava katar.')),
   ('Nerelerde tercih edilir?', UL('Çalışma odaları ve ev ofisleri', 'Salon ve yemek odaları', 'Ofis, klinik ve mağazalar', 'Doğal, sıcak bir dekorasyon isteyen tüm mekânlar')),
   ('Renk ve lamel seçimi', P('Farklı ahşap tonlarını ve lamel genişliklerini mağazamızda ya da keşifte birlikte seçiyoruz. Duvar ve mobilya renkleriyle uyum için ' + L('/ic-mimari/', 'iç mimari') + ' desteğimizden de yararlanabilirsiniz.')),
   ('Süreç', STEPS)],
  [('Ahşap jaluzi nemli ortamda kullanılır mı?', 'Banyo gibi çok nemli ortamlar için ahşap yerine neme dayanıklı alternatifleri öneriyoruz. Uygun malzemeyi keşifte birlikte seçiyoruz.'),
   ('Ahşap jaluzi nasıl temizlenir?', 'Lameller kuru bir bez ya da toz fırçasıyla kolayca temizlenir.'),
   ('Ahşap jaluzi hangi pencerelere takılır?', 'Pencere içine ya da üstüne monte edilebilir. Pencerenizin yapısına uygun montajı yerinde belirliyoruz.')],
  service='Ahşap jaluzi', swatch='p-jaluzi', wa_text='Merhaba MNZ Perde, ahşap jaluzi hakkında bilgi almak istiyorum.'))

urls.append(page('tul-fon-perde', 'Tül ve Fon Perde Buca İzmir | Özel Dikim Perde – MNZ Perde',
  'Buca\'da özel dikim tül ve fon perde: keten, kadife ve blackout kumaşlar, pile seçenekleri, korniş ve rustik montajı. MNZ Perde ☎ 0542 306 66 04',
  'Tül ve Fon Perde', 'Özel dikim perde', 'Salonunuza karakter, yatak odanıza karanlık: pencerenize özel ölçüyle dikilen tül ve fon perdeler, korniş ve rustik montajıyla birlikte.',
  [('Tül perde', P('Tül perde gün ışığını yumuşatır ve odaya ferahlık katar. Sık ya da seyrek pile oranları, farklı doku ve desenlerle pencerenize göre dikiyoruz.')),
   ('Fon perde', P('Fon perdeler keten, kadife, saten ve blackout gibi kumaşlarla hem dekoratif hem işlevseldir. Yatak odaları için karartma özellikli fon perdeler öneriyoruz.')),
   ('Korniş, rustik ve aksesuar', P('Perdenin duruşunu belirleyen korniş, rustik ve aksesuar seçimini ve montajını da biz yapıyoruz. Pencerenize uygun sistemi keşifte birlikte belirliyoruz. Daha modern bir görünüm için ' + L('/zebra-perde/', 'zebra') + ' veya ' + L('/stor-perde/', 'stor perde') + ' de düşünebilirsiniz.')),
   ('Süreç', STEPS)],
  [('Tül perde için pile oranı nedir?', 'Pile oranı, perde kumaşının pencere genişliğine göre ne kadar bolluk payıyla dikileceğini belirler. Daha dolgun bir görünüm için daha yüksek oran seçilir; uygun oranı kumaşa göre birlikte belirliyoruz.'),
   ('Fon perde odayı karartır mı?', 'Blackout astarlı fon perdeler ışığı büyük ölçüde keser. Yatak odaları için bu seçeneği öneriyoruz.'),
   ('Korniş ve rustik montajı yapıyor musunuz?', 'Evet, korniş ve rustik seçimini, ölçüsünü ve montajını biz yapıyoruz.')],
  service='Tül ve fon perde', swatch='p-tul', wa_text='Merhaba MNZ Perde, tül ve fon perde hakkında bilgi almak istiyorum.'))

urls.append(page('motorlu-perde', 'Motorlu Perde ve Akıllı Ev Buca İzmir | MNZ Perde',
  'Buca\'da motorlu perde: stor, zebra ve diğer sistemler kumanda, telefon ya da sesli komutla; akıllı ev entegrasyonu. MNZ Perde ☎ 0542 306 66 04',
  'Motorlu Perde ve Akıllı Ev', 'Akıllı ev sistemleri', 'Kumanda, telefon ya da sesli komutla çalışan motorlu perdeler. İstenirse sabah güneşle açılan, akşam kendiliğinden kapanan senaryolar kuruyoruz.',
  [('Motorlu perde ne sağlar?', UL('Tek tuşla ya da otomatik açma–kapama', 'Telefon uygulaması ve sesli asistan desteği (sisteme göre)', 'Zamanlama ve senaryolar: güneş doğarken açılsın, akşam kapansın', 'Yüksek ve ulaşılması zor pencerelerde büyük kolaylık')),
   ('Hangi perdeler motorlu olabilir?', P(L('/stor-perde/', 'Stor') + ', ' + L('/zebra-perde/', 'zebra') + ' ve bazı fon perde sistemleri motorlu hale getirilebilir. Uygunluk pencerenin yapısına ve elektrik bağlantısına bağlıdır; keşifte yerinde değerlendiriyoruz.')),
   ('İç mimari ile birlikte', P('Motorlu perdeleri, aydınlatma ve dekorasyonla birlikte planlamak isterseniz ' + L('/ic-mimari/', 'mimari proje ve iç tasarım') + ' hizmetimizle mekânın tamamını tek elden düşünüyoruz.')),
   ('Süreç', STEPS)],
  [('Mevcut perdem motorlu yapılabilir mi?', 'Birçok stor ve zebra sistemi motorlu hale getirilebilir, ancak bu pencerenin yapısına ve elektrik bağlantısına bağlıdır. Keşifte en doğru çözümü öneriyoruz.'),
   ('Motorlu perde telefonla kontrol edilir mi?', 'Seçilen sisteme göre motorlu perdeler kumanda, mobil uygulama veya sesli asistanla kontrol edilebilir.'),
   ('Elektrik tesisatı gerekir mi?', 'Sisteme göre değişir; bazı motorlar prize, bazıları şarjlı bataryaya ihtiyaç duyar. Uygun seçeneği yerinde belirliyoruz.')],
  service='Motorlu perde ve akıllı ev sistemleri', swatch='p-motor', wa_text='Merhaba MNZ Perde, motorlu perde ve akıllı ev hakkında bilgi almak istiyorum.'))

AREAS = [('Buca', 'Mağazamızın bulunduğu ilçe. Menderes, Şirinyer, Kuruçeşme, Adatepe, Yıldız, Dumlupınar, Kaynaklar, Tınaztepe, Çamlık, Hasanağa, Buca Koop, Evka-1 ve diğer tüm mahalleler.'),
         ('Karabağlar', 'Buca\'ya komşu Karabağlar\'ın mahallelerine ölçü ve montaj için geliyoruz.'),
         ('Gaziemir', 'Gaziemir\'deki ev ve iş yerleri için özel ölçü perde ve jaluzi.'),
         ('Bornova', 'Bornova\'daki konut ve ofisler için ölçü, imalat ve montaj.'),
         ('Konak', 'Konak ve çevresindeki daireler ve iş yerleri için perde çözümleri.'),
         ('Diğer İzmir ilçeleri', 'Bayraklı, Karşıyaka, Çiğli ve diğer ilçeler için uygunluğu telefonla ya da WhatsApp\'tan sorabilirsiniz.')]
area_html = ''.join(f'<div class="area-card glass"><h3>{esc(n)}</h3><p>{esc(t)}</p></div>' for n, t in AREAS)
urls.append(page('hizmet-bolgeleri', 'Hizmet Bölgeleri | Buca, Karabağlar, Gaziemir, Bornova Perde – MNZ Perde',
  'MNZ Perde Buca\'dan Karabağlar, Gaziemir, Bornova ve Konak\'a özel ölçü perde, plise, zebra, stor ve jaluzi için ölçü ve montaja geliyor. ☎ 0542 306 66 04',
  'Hizmet Bölgelerimiz', 'Buca ve çevresi', 'Mağazamız Buca Menderes\'te. Buca\'nın tüm mahallelerine ve çevre ilçelere ölçü ve montaj için geliyoruz.',
  [('Nerelere geliyoruz?', f'<div class="areas">{area_html}</div>'),
   ('Tüm hizmetlerimiz', UL(*[L(h, t) for h, t in [('/plise-perde/', 'Plise perde (cam balkon, aynı gün montaj)'), ('/zebra-perde/', 'Zebra perde'), ('/stor-perde/', 'Stor perde'), ('/ahsap-jaluzi/', 'Ahşap jaluzi'), ('/tul-fon-perde/', 'Tül ve fon perde'), ('/motorlu-perde/', 'Motorlu perde ve akıllı ev')]], 'Duvar kağıdı ve döşemelik kumaş', L('/ic-mimari/', 'Mimari proje ve iç tasarım')))],
  [('Buca dışına ölçüye geliyor musunuz?', 'Evet. Buca\'nın yanı sıra Karabağlar, Gaziemir, Bornova ve Konak\'a düzenli olarak geliyoruz. Diğer ilçeler için uygunluğu telefonla sorabilirsiniz.'),
   ('Randevu için ne yapmalıyım?', '0542 306 66 04 numarasını arayabilir, WhatsApp\'tan yazabilir ya da ana sayfadaki ölçü randevusu formunu kullanabilirsiniz.')],
  service='Perde ölçü ve montaj hizmeti', swatch='p-duvar', wa_text='Merhaba MNZ Perde, bulunduğum bölgeye ölçü için gelebilir misiniz?'))
print('\n'.join(urls))
