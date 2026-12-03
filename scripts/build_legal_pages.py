"""Erzeugt cerez-politikasi.html und kvkk-aydinlatma-metni.html. Ausführen nach Änderungen an den Rechtstexten:  python3 scripts/build_legal_pages.py"""
import sys
import pathlib
R = str(pathlib.Path(__file__).resolve().parent.parent) + '/'
TBD=lambda t:f'<mark class="tbd">[DOĞRULANMALI: {t}]</mark>'
def page(fname,title,desc,body):
    html=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | MNZ Perde</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="https://mnzperde.com/{fname}">
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/consent.css">
<style>
:root{{--ink:#1E1C1A;--ink-2:#4A4540;--muted:#7A726A;--brass:#A8743A;--brass-d:#8A5D2B;--linen:#F5F0E8;--line:rgba(30,28,26,.12)}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"Manrope",system-ui,sans-serif;color:var(--ink);background:linear-gradient(180deg,#FBF8F3,#F4EDE2) fixed;line-height:1.7;-webkit-font-smoothing:antialiased}}
a{{color:var(--brass-d)}}
header{{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.6);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-bottom:1px solid rgba(255,255,255,.8)}}
.bar{{width:min(920px,92vw);margin:auto;display:flex;justify-content:space-between;align-items:center;height:68px}}
.logo{{font-weight:700;letter-spacing:.2em;color:var(--ink);text-decoration:none}}
.back{{font-size:.9rem;font-weight:600;text-decoration:none}}
main{{width:min(920px,92vw);margin:2.5rem auto 4rem;background:linear-gradient(135deg,rgba(255,255,255,.8),rgba(255,255,255,.55));backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.9);border-radius:24px;padding:clamp(1.4rem,4vw,3rem);box-shadow:0 30px 60px -40px rgba(60,40,20,.4)}}
h1{{font-family:"Fraunces",Georgia,serif;font-weight:500;font-size:clamp(2rem,4.5vw,2.8rem);line-height:1.1;margin:.4rem 0 .6rem}}
h2{{font-family:"Fraunces",Georgia,serif;font-weight:500;font-size:1.45rem;margin:2.2rem 0 .6rem}}
h3{{font-size:1rem;margin:1.4rem 0 .3rem}}
.eyebrow{{font-size:.72rem;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--brass)}}
.meta{{color:var(--muted);font-size:.85rem}}
p,li{{color:var(--ink-2);font-size:.95rem}}
.table-wrap{{overflow-x:auto;margin:1rem 0;border:1px solid var(--line);border-radius:14px;background:#fff}}
table{{border-collapse:collapse;width:100%;min-width:760px;font-size:.83rem}}
th,td{{text-align:left;vertical-align:top;padding:.75rem .85rem;border-bottom:1px solid var(--line)}}
th{{background:var(--linen);font-weight:700}}
tr:last-child td{{border-bottom:0}}
.tbd{{background:#FFE9B8;color:#6B4A12;padding:.05rem .35rem;border-radius:4px;font-weight:600}}
.note{{background:var(--linen);border-left:4px solid var(--brass);padding:1rem 1.2rem;border-radius:0 12px 12px 0;margin:1.2rem 0}}
.btn{{display:inline-flex;align-items:center;gap:.5rem;padding:.8rem 1.3rem;border-radius:999px;background:var(--ink);color:var(--linen);font-weight:700;border:0;cursor:pointer;font:inherit;font-size:.9rem}}
footer{{text-align:center;font-size:.82rem;color:var(--muted);padding:0 1rem 3rem}}
footer a{{margin:0 .6rem}}
:focus-visible{{outline:3px solid var(--brass);outline-offset:3px}}
</style>
</head>
<body>
<header><div class="bar"><a class="logo" href="./" style="display:flex;align-items:center;gap:.6rem"><img src="assets/logo.webp" width="40" height="40" alt="MNZ Perde logosu">MNZ PERDE</a><a class="back" href="./">← Ana sayfaya dön</a></div></header>
<main id="icerik">
{body}
</main>
<footer><a href="cerez-politikasi.html">Çerez Politikası</a>·<a href="kvkk-aydinlatma-metni.html">KVKK Aydınlatma Metni</a>·<a href="#" data-cc-open role="button">Çerez Tercihleri</a></footer>
<script src="assets/consent.js"></script>
</body>
</html>
'''
    open(R+fname,'w').write(html)

VS=f'''<p><strong>MNZ Perde</strong> {TBD("işletmenin tam ticari unvanı / şahıs işletmesi sahibinin adı-soyadı")}<br>
Adres: Menderes Mah., Erdem Cd. No:167/A, 35370 Buca / İzmir<br>
Telefon: 0542 306 66 04 · E-posta: {TBD("KVKK başvuruları için e-posta adresi")}<br>
Vergi dairesi / no: {TBD("vergi dairesi ve numarası")} · MERSİS: {TBD("varsa MERSİS numarası")}</p>'''

cerez=f'''<span class="eyebrow">Yasal bilgilendirme</span>
<h1>Çerez Politikası</h1>
<p class="meta">Sürüm 1.0 · Son güncelleme: 11 Kasım 2026</p>
<p>Bu politika, <strong>mnzperde.com</strong> adresindeki MNZ Perde web sitesinde kullanılan çerezleri ve benzeri teknolojileri, 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) ve Kişisel Verileri Koruma Kurumu'nun Çerez Uygulamaları Hakkında Rehberi dikkate alınarak açıklar.</p>
<p><button type="button" class="btn" data-cc-open>Çerez tercihlerimi yönet</button></p>

<h2>1. Veri sorumlusu</h2>
{VS}

<h2>2. Çerez ve benzeri teknolojiler nedir?</h2>
<p>Çerezler, ziyaret ettiğiniz sitenin tarayıcınıza kaydettiği küçük metin dosyalarıdır. Tarayıcının yerel depolama alanı (localStorage) ve üçüncü taraf sunuculardan içerik yüklenmesi gibi yöntemler de benzer sonuçlar doğurduğu için bu politikada birlikte ele alınır.</p>

<h2>3. Sitemizde kullanılan çerezler ve hizmetler (envanter)</h2>
<p>Sitemiz, aşağıdakiler dışında çerez veya izleme teknolojisi kullanmaz. <strong>Analitik, performans ölçümü, reklam veya pazarlama amaçlı herhangi bir çerez ya da hizmet bulunmamaktadır.</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Ad / hizmet</th><th>Sağlayıcı</th><th>Taraf</th><th>Kategori</th><th>Amaç</th><th>Teknoloji ve süre</th></tr></thead>
<tbody>
<tr><td><code>mnz_cerez_tercihi</code></td><td>MNZ Perde</td><td>Birinci taraf</td><td>Zorunlu</td><td>Çerez tercihinizi, tercih sürümünü ve kayıt zamanını hatırlamak; her sayfada yeniden sormamak.</td><td>localStorage · 365 gün veya tarayıcı verilerini silene kadar</td></tr>
<tr><td>Instagram içerik akışı</td><td>Behold (feeds.behold.so, behold.pictures) {TBD("sağlayıcının unvanı ve bulunduğu ülke")}</td><td>Üçüncü taraf</td><td>İşlevsel (izne bağlı)</td><td>@mnzperde hesabındaki son paylaşımların listesini ve önizleme görsellerini göstermek.</td><td>Sunucu isteği; IP adresi ve tarayıcı bilgisi iletilir. Sağlayıcının çerez kullanımı: {TBD("sağlayıcının çerez/gizlilik politikasından teyit edilmeli")}</td></tr>
<tr><td>Instagram medya sunucuları</td><td>Meta Platforms (cdninstagram.com)</td><td>Üçüncü taraf</td><td>İşlevsel (izne bağlı)</td><td>Profil görselini ve paylaşılan videoları (reels) oynatmak.</td><td>Sunucu isteği; IP adresi ve tarayıcı bilgisi iletilir. Meta'nın kendi politikaları geçerlidir.</td></tr>
</tbody></table></div>
<p>İşlevsel kategoriye izin vermediğiniz sürece Behold ve Instagram sunucularına <strong>hiçbir istek gönderilmez</strong>; bunun yerine içeriği isteğe bağlı olarak etkinleştirebileceğiniz bir önizleme kutusu gösterilir.</p>

<h3>Çerez kullanmayan bileşenler</h3>
<ul>
<li><strong>Yazı tipleri</strong> sitemizin kendi sunucusundan yüklenir; Google Fonts gibi harici bir servise bağlantı kurulmaz.</li>
<li><strong>Arka plan videosu ve görseller</strong> sitemizin kendi sunucusundan yüklenir.</li>
<li><strong>WhatsApp, Google Haritalar, Google yorumları, Instagram profili ve telefon</strong> bağlantıları sıradan bağlantılardır. Sayfada gömülü değildir ve siz tıklamadan ilgili hizmete veri gönderilmez. Tıkladığınızda o hizmetin kendi gizlilik ve çerez politikaları geçerli olur.</li>
</ul>

<h3>Barındırma (hosting)</h3>
<p>Sitemiz GitHub Pages (GitHub, Inc., ABD) üzerinde barındırılmaktadır. GitHub, siteyi sunabilmek ve güvenliği sağlamak için ziyaretçilerin IP adreslerini teknik sunucu kayıtlarında işleyebilir. Bu bir çerez değildir ve tercihlerinizden bağımsızdır. Ayrıntılar GitHub'ın gizlilik bildiriminde yer alır.</p>

<h2>4. Hukuki sebepler</h2>
<ul>
<li><strong>Zorunlu teknolojiler:</strong> Sitenin çalışması ve tercihinizin saklanması için gereklidir; açık rızaya dayanmaz. KVKK m. 5/2-f kapsamında veri sorumlusunun meşru menfaati ve tercihinize uyma yükümlülüğü esas alınır.</li>
<li><strong>İşlevsel içerikler (Instagram):</strong> Yalnızca açık rızanıza (KVKK m. 5/1) dayanır. Rızanızı dilediğiniz zaman geri alabilirsiniz.</li>
</ul>
<p>{TBD("Hukuki sebeplerin ve aşağıdaki yurt dışı aktarım değerlendirmesinin bir KVKK uzmanı/avukat tarafından teyidi önerilir")}</p>

<h2>5. Yurt dışına veri aktarımı</h2>
<p>İşlevsel içeriklere izin vermeniz halinde IP adresiniz ve tarayıcı bilgileriniz, sunucuları yurt dışında bulunabilen Behold ve Meta Platforms hizmetlerine iletilir. Sitemizin barındırıldığı GitHub, Inc. ABD'de yerleşiktir. Bu aktarımlar KVKK m. 9 hükümleri çerçevesinde değerlendirilir. İşlevsel içerikler için aktarım, açık rızanıza bağlı olarak gerçekleşir.</p>

<h2>6. Tercihlerinizi yönetme ve geri alma</h2>
<ul>
<li>Sitenin altındaki <strong>“Çerez Tercihleri”</strong> bağlantısından seçiminizi istediğiniz zaman değiştirebilir veya geri alabilirsiniz. İzninizi geri aldığınızda sayfa yenilenir ve üçüncü taraf içerik yüklenmez.</li>
<li>Tercihiniz 365 gün sonra veya kullandığımız çerez/hizmetler önemli ölçüde değiştiğinde yeniden sorulur.</li>
<li>Tarayıcınızın ayarlarından çerezleri ve site verilerini silebilir veya engelleyebilirsiniz. Bu durumda tercih kutusu yeniden gösterilir.</li>
</ul>

<h2>7. Haklarınız</h2>
<p>KVKK m. 11 kapsamındaki haklarınız ve başvuru yöntemleri için <a href="kvkk-aydinlatma-metni.html">KVKK Aydınlatma Metni</a>'ni inceleyebilirsiniz.</p>
'''

kvkk=f'''<span class="eyebrow">Yasal bilgilendirme</span>
<h1>KVKK Aydınlatma Metni</h1>
<p class="meta">Sürüm 1.0 · Son güncelleme: 11 Kasım 2026</p>
<p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun (KVKK) 10. maddesi ve Aydınlatma Yükümlülüğünün Yerine Getirilmesinde Uyulacak Usul ve Esaslar Hakkında Tebliğ uyarınca, web sitemizi ziyaret eden ve bizimle iletişime geçen kişileri bilgilendirmek amacıyla hazırlanmıştır.</p>

<h2>1. Veri sorumlusu</h2>
{VS}

<h2>2. İşlenen kişisel veriler, amaçları ve hukuki sebepleri</h2>
<div class="table-wrap"><table>
<thead><tr><th>Süreç</th><th>Veriler</th><th>Amaç</th><th>Hukuki sebep</th></tr></thead>
<tbody>
<tr><td>Ölçü randevusu formu (WhatsApp ile gönderim)</td><td>Ad-soyad, telefon, semt/ilçe, ilgilenilen ürün, pencere sayısı, uygun zaman, notlar</td><td>Randevu talebinizi almak, sizinle iletişime geçmek, keşif ve teklif hazırlamak</td><td>KVKK m. 5/2-c: bir sözleşmenin kurulmasıyla doğrudan ilgili olması · m. 5/2-f: meşru menfaat</td></tr>
<tr><td>Telefon ve WhatsApp yazışmaları</td><td>Ad-soyad, telefon, mesaj içerikleri, adres (keşif/montaj için)</td><td>Talebin yanıtlanması, ölçü, imalat, montaj ve satış sonrası destek</td><td>KVKK m. 5/2-c · m. 5/2-ç: hukuki yükümlülük (fatura vb.) · m. 5/2-f</td></tr>
<tr><td>Çerez tercihi</td><td>Tercih seçimleri, sürüm ve kayıt zamanı (yalnızca tarayıcınızda)</td><td>Tercihinize uymak</td><td>KVKK m. 5/2-f</td></tr>
<tr><td>Instagram içeriklerinin gösterilmesi (izne bağlı)</td><td>IP adresi, tarayıcı/cihaz bilgileri</td><td>Paylaşımlarımızı sitede göstermek</td><td>KVKK m. 5/1: açık rıza</td></tr>
<tr><td>Barındırma</td><td>IP adresi, erişim zamanı, tarayıcı bilgisi (sunucu kayıtları)</td><td>Sitenin sunulması ve güvenliği</td><td>KVKK m. 5/2-f</td></tr>
</tbody></table></div>
<div class="note"><strong>Önemli:</strong> Web sitemizdeki form verilerinizi sitemizde veya bir veritabanında <strong>kaydetmez</strong>. “WhatsApp ile gönder” butonu, girdiğiniz bilgilerle kendi WhatsApp uygulamanızda bir mesaj taslağı oluşturur. Mesaj yalnızca siz gönderdiğinizde bize ulaşır. Formdaki onay kutusu bu metni okuduğunuzu teyit içindir; çerez izniyle ilgisi yoktur.</div>

<h2>3. Kişisel verilerin toplanma yöntemi</h2>
<p>Verileriniz; web sitemizdeki form aracılığıyla oluşturduğunuz WhatsApp mesajı, telefon görüşmeleri, WhatsApp/Instagram yazışmaları, mağazamızda yüz yüze görüşmeler ve web sitesinin teknik altyapısı üzerinden, kısmen otomatik ve otomatik olmayan yollarla toplanır.</p>

<h2>4. Kişisel verilerin aktarılması</h2>
<ul>
<li><strong>WhatsApp (Meta Platforms):</strong> Bizimle WhatsApp üzerinden iletişim kurmayı seçtiğinizde mesajlarınız WhatsApp altyapısı üzerinden iletilir. Bu altyapının sunucuları yurt dışında bulunabilir.</li>
<li><strong>GitHub, Inc. (ABD):</strong> Sitenin barındırılması.</li>
<li><strong>Behold ve Meta Platforms:</strong> Yalnızca açık rızanızla, Instagram içeriklerinin gösterilmesi.</li>
<li>Kanunen yetkili kamu kurum ve kuruluşları: talep halinde ve hukuki yükümlülükler kapsamında.</li>
<li>{TBD("varsa muhasebe hizmeti alınan mali müşavir, montaj/kurulum için çalışılan iş ortakları vb.")}</li>
</ul>
<p>Yurt dışına aktarımlar KVKK m. 9 kapsamında değerlendirilir. {TBD("WhatsApp üzerinden iletişimde yurt dışı aktarım için uygun hukuki dayanak bir KVKK uzmanıyla teyit edilmeli")}</p>

<h2>5. Saklama süreleri</h2>
<p>Kişisel verileriniz işleme amacının gerektirdiği süre ve ilgili mevzuattaki zorunlu saklama süreleri (ör. vergi mevzuatı) boyunca saklanır, ardından silinir, yok edilir veya anonim hale getirilir. Randevu talebi sonrası sözleşme kurulmayan iletişim kayıtları için: {TBD("işletmenin uygulayacağı saklama süresi")}.</p>

<h2>6. KVKK m. 11 kapsamındaki haklarınız</h2>
<p>Kişisel verilerinizin işlenip işlenmediğini öğrenme, işlenmişse bilgi talep etme, işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme, yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme, eksik veya yanlış işlenmişse düzeltilmesini, KVKK m. 7 şartları çerçevesinde silinmesini veya yok edilmesini isteme, bu işlemlerin aktarıldığı üçüncü kişilere bildirilmesini isteme, münhasıran otomatik sistemlerle analiz edilmesi sonucu aleyhinize bir sonuç çıkmasına itiraz etme ve kanuna aykırı işleme nedeniyle zarara uğramanız halinde zararın giderilmesini talep etme haklarına sahipsiniz.</p>

<h2>7. Başvuru yöntemi</h2>
<p>Taleplerinizi, Veri Sorumlusuna Başvuru Usul ve Esasları Hakkında Tebliğ'e uygun olarak yazılı şekilde yukarıdaki adresimize iletebilir veya {TBD("KVKK başvuru e-posta adresi / KEP adresi")} adresine gönderebilirsiniz. Başvurularınız en geç 30 gün içinde ücretsiz olarak sonuçlandırılır.</p>

<h2>8. Çerezler</h2>
<p>Sitemizde kullanılan çerez ve benzeri teknolojiler hakkında ayrıntılı bilgi için <a href="cerez-politikasi.html">Çerez Politikası</a>'nı inceleyebilirsiniz.</p>
<p class="meta">VERBİS kayıt durumu: {TBD("işletmenin VERBİS kayıt yükümlülüğü olup olmadığı")}</p>
'''
page('cerez-politikasi.html','Çerez Politikası','MNZ Perde web sitesinde kullanılan çerezler ve benzeri teknolojiler hakkında bilgilendirme.',cerez)
page('kvkk-aydinlatma-metni.html','KVKK Aydınlatma Metni','MNZ Perde KVKK aydınlatma metni: işlenen kişisel veriler, amaçlar, hukuki sebepler ve haklarınız.',kvkk)
print('ok')
