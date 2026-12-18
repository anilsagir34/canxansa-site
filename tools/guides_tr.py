"""Render Turkish route guidance and matching FAQ structured data."""
import json
from html import escape
from pathlib import Path

guides = json.loads(Path(__file__).with_name("guides-tr.json").read_text(encoding="utf-8"))

FAQ = [
    ('Bireysel gönderi ya da ev eşyası taşıyor musunuz?', 'Hayır. Yalnızca firmaların ticari yüklerini taşıyoruz.'),
    ('Fiyat neye göre belirlenir?', 'Fiyat; rotaya, yükün ölçülerine ve ağırlığına, araç ya da konteyner tipine, yükleme tarihine ve teklife eklenen gümrük işlemleri gibi hizmetlere göre değişir. Her teklif yüke göre ayrı hazırlanır.'),
    ('Sayfadaki süreler kesin mi?', 'Hayır, süreler tahminidir. Uçuş süresi gümrük işlemlerini ve kapıya teslimatı kapsamaz. Güncel süre ve sefer bilgisi teklifte netleşir.'),
]
GERMANY_FAQ = ('Almanya’ya ihracatta hangi belgeler gerekir?', 'Ticari fatura ve paketleme listesinin yanında, Türkiye’de serbest dolaşımdaki sanayi ürünlerinin çoğu için A.TR dolaşım belgesi kullanılır. Belgeleri ihracatçıyla ve gümrük müşavirinizle birlikte koordine ederiz.')

EU_QUOTE = """<p>Doğru bir teklif için şu bilgileri paylaşın:</p>
<ul>
  <li>Yükleme ve teslim adresi (şehir ve posta kodu)</li>
  <li>Yükün cinsi ve ambalaj şekli</li>
  <li>Palet ya da koli sayısı, ölçüleri ve brüt ağırlık</li>
  <li>Paletlerin istiflenip istiflenemeyeceği</li>
  <li>Yükün hazır olacağı tarih</li>
  <li>Gümrük işlemlerini kimin üstleneceği</li>
</ul>"""

ROAD = """Komple araç (FTL) ya da parsiyel (LTL) seçimi palet sayısına ve istif durumuna göre yapılır."""

SEA = """Deniz yolunda konteyneri tek başınıza kullanmak için FCL, daha küçük yükler için LCL seçebilirsiniz."""

OVERSEAS_QUOTE = """<ul>
  <li>Yükleme adresi ya da yükün bulunduğu liman, terminal veya havalimanı</li>
  <li>Türkiye’deki teslim adresi (İstanbul, İzmir, Mersin ya da kapı teslimi)</li>
  <li>Yükün cinsi, koli ya da palet sayısı, ölçüleri ve brüt ağırlık</li>
  <li>Tedarikçiyle anlaştığınız teslim şekli. Çıkış ülkesindeki iç taşımanın teklife dahil olup olmadığını bu belirler.</li>
  <li>Yükün hazır olacağı tarih ve son teslim tarihi</li>
</ul>
<h3>Deniz mi, hava mı?</h3>
<p>Deniz yolunda konteyneri tek başınıza kullanmak için FCL, daha küçük yükleri diğer gönderilerle birleştirmek için LCL seçebilirsiniz. Deniz navlununun yanında liman masraflarını da karşılaştırın. Acil yüklerde uçuşu, havalimanı işlemlerini ve son teslimatı birlikte planlıyoruz.</p>"""

MENA_QUOTE = """<ul>
  <li>Yükleme ve teslim adresi</li>
  <li>Yükün cinsi, ölçüleri ve brüt ağırlık</li>
  <li>Yükün hazır olacağı tarih</li>
  <li>İthalat belgelerinin durumu</li>
  <li>Gümrük işlemlerini kimin üstleneceği</li>
</ul>"""

EU_CUSTOMS = """<h3>Gümrük ve evrak</h3>
<p>AB–Türkiye Gümrük Birliği kapsamında, Türkiye’de serbest dolaşımdaki sanayi ürünlerinin çoğu A.TR dolaşım belgesiyle taşınır. Belgeyi ihracatçıyla birlikte koordine ederiz. İhracat ya da ithalat gümrük işlemleri rotaya göre teklife eklenebilir. Kendi gümrük müşavirinizle çalışıyorsanız taşıma evrakını onunla birlikte hazırlarız.</p>
<p>CANXANSA, Estonya’da kayıtlı bir AB şirketidir. Avrupa’daki alıcılar AB KDV kurallarına uygun fatura alır.</p>"""

NON_EU_CUSTOMS = """<h3>Gümrük ve evrak</h3>
<p>{name} AB–Türkiye Gümrük Birliği’nin dışında olduğu için sınır işlemleri ve gümrük beyanları ayrıca planlanır. Teklif aşamasında ihracat ve ithalat işlemlerini kimin üstleneceğini ve gümrük işlemlerinin hangi noktada yapılacağını netleştiririz. İhracat ya da ithalat gümrük işlemleri rotaya göre teklife eklenebilir. Kendi gümrük müşavirinizle çalışıyorsanız evrakı onunla birlikte hazırlarız.</p>"""

OVERSEAS_CUSTOMS = """<h3>Gümrük ve evrak</h3>
<p>Türkiye’deki ithalat gümrük işlemlerini kendi gümrük müşavirinizle yürütüyorsanız varış evrakını onunla koordine ederiz. Çıkıştaki ihracat ya da varıştaki ithalat işlemleri rotaya göre teklife eklenebilir.</p>"""

BORDER = """Kara yolu bağlantılarında sınır geçişinin durumu ve teslim noktası yükleme öncesinde teyit edilir."""

SCHEDULE = """Deniz ve hava seçeneklerinde sefer bilgisi ve süre teklifte netleşir."""

STEPS = """<h3>Süreç</h3>
<ol>
  <li>Yükü tanımlayın: Çıkış ve varış şehirlerini, ölçüleri, brüt ağırlığı ve yükleme tarihini iletin.</li>
  <li>Teklifi inceleyin: Önerilen taşıma yöntemini, teslim süresini ve fiyata dahil hizmetleri kontrol edin.</li>
  <li>Yüklemeyi onaylayın: Yükleme adresi ve gümrük işlemlerini kimin üstleneceği netleşir.</li>
  <li>Yükü takip edin: Taşıma onayınızdaki referans numarasıyla gönderinin durumunu görün.</li>
</ol>
<p>Yük sigortası istiyorsanız bunu rezervasyondan önce belirtin. Aksi halde taşıma, CANXANSA tarafından düzenlenmiş bir sigorta olmadan yapılır.</p>"""

TURKEY = """<h3>Birden fazla tedarikçiden gelen yükler</h3>
<p>Farklı tedarikçilerden gelen yükler Türkiye’de birleştirilerek tek sevkiyat halinde planlanabilir. Tedarikçiler mallarını İstanbul ya da Kocaeli’deki depoya teslim eder; her teslimat kontrol edilip kayda geçirilir ve yükler Avrupa’ya ya da Körfez’e tek bir komple veya parsiyel yük olarak çıkar. Böylece birkaç küçük gönderi yerine tek sevkiyat ve tek evrak seti ile çalışırsınız. Ayrıntılar: <a href="/warehousing/" hreflang="en">Depolama sayfası</a>.</p>
<h3>AB’ye ihracatta evrak</h3>
<p>Türkiye’de serbest dolaşımdaki sanayi ürünlerinin çoğu AB’ye A.TR dolaşım belgesiyle gider. Belgeyi ihracatçıyla birlikte koordine ederiz. Taşıma evrakı, araç Kapıkule’ye ulaşmadan hazırlanır. İhracat gümrük işlemleri teklife eklenebilir; kendi gümrük müşavirinizle de çalışabiliriz.</p>
<h3>Neden Estonya merkezli bir şirket?</h3>
<p>CANXANSA Tallinn’de kayıtlı bir AB şirketidir ve Türkiye’de bir operasyon ağıyla çalışır. Avrupa’daki alıcılarınız AB KDV kurallarına uygun fatura alır. Yükün teslim alınmasından varışına kadar tüm süreci tek bir muhatap üzerinden koordine ederiz.</p>"""

GERMANY = """<h3>Kara yolu: komple mi, parsiyel mi?</h3>
<p>Komple araçta (FTL) dorse yalnızca sizin yükünüze ayrılır; parsiyel taşımada (LTL) yükünüz diğer gönderilerle aynı aracı paylaşır. Seçim palet sayısına, istif durumuna ve teslim tarihine göre yapılır. Araç yükleme tarihiniz için ayarlanır, yük kapınızdan alınır ve dorse yola çıkmadan önce mühürlenir. Ayrıntılar: <a href="/road-freight-turkey-europe/" hreflang="en">Türkiye–Avrupa kara yolu sayfası</a>.</p>"""

CENTRAL_ASIA = """<p>Yükleme şehri, Avrupa’daki teslim adresi, yükün cinsi, ölçüleri ve brüt ağırlığı, yükleme tarihi ve transit gümrük işlemlerini kimin üstleneceği.</p>
<p>Ayrıntılı rota açıklaması için İngilizce <a href="/blog/middle-corridor-china-to-europe/" hreflang="en">Orta Koridor rehberine</a> bakabilirsiniz.</p>"""

def render_guide(code, name):
    route = guides[code]
    region = route.get("region")
    title = route.get("heading", f"{name} ile Türkiye arasında taşıma seçenekleri")
    intro = escape(route["intro"])
    if code == "cn":
        intro = intro.replace("Orta Koridor rehberine",
                              '<a href="/blog/middle-corridor-china-to-europe/" hreflang="en">Orta Koridor rehberine</a>')

    overview = [f"<h2>{escape(title)}</h2>", f"<p>{intro}</p>"]
    if code == "de":
        overview.append(GERMANY)
    if code == "tr":
        overview.append(TURKEY)
    elif region == "eu":
        overview.append(EU_CUSTOMS)
    elif region == "non_eu":
        overview.append(NON_EU_CUSTOMS.format(name=escape(name)))
    elif region == "overseas":
        overview.append(OVERSEAS_CUSTOMS)
    elif region == "mena":
        conditions = BORDER if code == "sy" else f"{BORDER} {SCHEDULE}"
        overview.append(f"<h3>Rota ve geçiş koşulları</h3>\n<p>{conditions}</p>")

    quote = ["<h3>Teklif için gereken bilgiler</h3>"]
    if code == "kz":
        quote.append(CENTRAL_ASIA)
    elif region == "overseas":
        quote.append(OVERSEAS_QUOTE)
    elif region == "mena":
        quote.append(MENA_QUOTE)
    else:
        quote.append(EU_QUOTE)
        modes = ROAD if code == "rs" else f"{ROAD} {SEA}"
        quote.append(f"<p>{modes}</p>")
    if code != "kz":
        quote.append(STEPS)

    questions = FAQ + ([GERMANY_FAQ] if code == "de" else [])
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in questions
        ],
    }
    return "\n".join([
        '<section class="route-guide">',
        '<div class="route-overview">', *overview, '</div>',
        '<div class="route-quote">', *quote, '</div>',
        '<div class="route-faq">',
        '<h2>Sık sorulan sorular</h2>',
        *(f'<details><summary>{escape(q)}<i data-icon="down"></i></summary><p>{escape(a)}</p></details>'
          for q, a in questions),
        '</div>',
        '</section>',
        '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>',
    ])
