"""Regenerate the crawlable /tr/ homepage from the English source with data-tr translations."""
from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
s = (root/'index.html').read_text()
s = s.replace('<html lang="en">','<html lang="tr">').replace('id="lang">EN','id="lang">TR')
s = s.replace('CANXANSA Logistics | Turkey, Europe &amp; Middle East Freight','CANXANSA Lojistik | Türkiye, Avrupa ve Orta Doğu Taşımacılığı')
s = s.replace('European freight forwarder based in Estonia. Road, sea and air freight between Turkey, Europe and the Middle East, in both directions. Request a quote.', 'Estonya merkezli Canxansa ile Türkiye, Avrupa ve Orta Doğu arasında çift yönlü kara, deniz ve hava taşımacılığı. Ticari yükünüz için teklif alın.')
s = s.replace('rel="canonical" href="https://canxansa.com/"','rel="canonical" href="https://canxansa.com/tr/"').replace('property="og:url" content="https://canxansa.com/"','property="og:url" content="https://canxansa.com/tr/"')
s = s.replace('en_GB','TEMP_LOCALE').replace('tr_TR','en_GB').replace('TEMP_LOCALE','tr_TR')
s = re.sub(r' data-tr="([^"]*)">([^<]*)<',r' data-en="\2">\1<',s)
s = re.sub(r'aria-label="[^"]+" data-tr-label="([^"]+)"',r'aria-label="\1"',s)
extra = {
 'Box trailer':'Kapalı kasa','Can the Cargo Be Stacked?':'Yük istiflenebilir mi?', 'Cargo Ready Date':'Yükün hazır olacağı tarih',
 'Container Quantity &amp; Type':'Konteyner adedi ve tipi','Curtainsider':'Tenteli araç','Dangerous goods / batteries':'Tehlikeli maddeler / piller',
 'FCL — Full container':'FCL — Tam konteyner','FTL — Full truck load':'FTL — Komple araç','LCL — Shared container':'LCL — Parsiyel konteyner','LTL — Part load':'LTL — Parsiyel yük',
 'No':'Hayır','Yes':'Evet','Not sure yet':'Henüz belli değil','Number of Boxes or Pallets':'Koli veya palet adedi','Number of Vehicles':'Araç adedi',
 'Other':'Diğer','Other or multiple requirements':'Diğer veya birden fazla gereksinim','Package Dimensions (L × W × H, cm)':'Paket ölçüleri (boy × en × yükseklik, cm)',
 'Package Dimensions (cm, optional)':'Paket ölçüleri (cm, isteğe bağlı)','Refrigerated':'Frigorifik','Road Freight Load Type':'Kara yolu yük tipi','Sea Freight Load Type':'Deniz yolu yük tipi',
 'Special Handling Needed?':'Özel taşıma gerekiyor mu?', 'Special Handling Notes':'Özel taşıma notları','Special Handling Type':'Özel taşıma türü','Temperature-controlled':'Sıcaklık kontrollü',
 'Total Gross Weight (kg)':'Toplam brüt ağırlık (kg)','Total Gross Weight (kg, optional)':'Toplam brüt ağırlık (kg, isteğe bağlı)','Vehicle Type':'Araç tipi'}
for en,tr in extra.items():
    s=s.replace('>'+en+'<','>'+tr+'<').replace('>'+en+' (optional)<','>'+tr+' (isteğe bağlı)<')
s=s.replace('placeholder="Loading city or address"','placeholder="Yükleme şehri veya adresi"')
s=s.replace('placeholder="Unloading city or address"','placeholder="Boşaltma şehri veya adresi"')
s=s.replace('e.g. required temperature or handling instructions','Örn. sıcaklık veya taşıma talimatları').replace('e.g.','Örn.')
for en,tr in [('Sea freight','Deniz yolu'),('Air freight','Hava yolu'),('Road freight','Kara yolu'),('LCL shipment','LCL'),('FCL shipment','FCL'),('FTL shipment','FTL'),('LTL shipment','LTL'),('Special handling','Özel taşıma')]:
    s=s.replace('aria-label="'+en+' details"', 'aria-label="'+tr+' bilgileri"')
s=s.replace('Special transport requirements','Özel taşıma koşulları')
(root/'tr').mkdir(exist_ok=True)
(root/'tr/index.html').write_text(s)
