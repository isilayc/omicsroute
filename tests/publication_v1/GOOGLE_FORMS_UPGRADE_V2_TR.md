# OmicsRoute Google Forms V2 — WGS ve shotgun görevlerini ekleme

**Bu yükseltme yalnızca veri toplamaya başlamadan önce kullanılır.** V1 formlarında gerçek katılımcı yanıtı veya özel moderatör çizelgesinde kayıt varsa çalıştırmayın. Mevcut çalışmayı değiştirmek yerine araştırma ekibinizle ayrı bir genişletme planlayın.

## 1. Mevcut Google Sheets dosyasını aç

Google Drive'daki **OmicsRoute — kullanılabilirlik pilotu (ÖZEL)** dosyasını aç. Tarayıcının adres çubuğundaki Google Sheets bağlantısını kopyala; bunu bana göndermen gerekmez.

## 2. Kodu ekle

1. Daha önce dört formu oluşturduğun [Google Apps Script](https://script.google.com/) projesini aç.
2. Sol tarafta **+ → Komut dosyası / Script** seç. Yeni dosyanın adını `UpgradeV2` yap. Önceki Code.gs dosyasına dokunma.
3. [upgrade_google_forms_v2.gs](upgrade_google_forms_v2.gs) dosyasındaki kodun tamamını kopyalayıp yeni dosyaya yapıştır.
4. Kodun başındaki `ORV2_SPREADSHEET_URL` satırında tırnaklar arasındaki yer tutucuyu mevcut Sheets bağlantınla değiştir.
5. Kaydet. Üstteki fonksiyon listesinden **upgradeOmicsRouteForms** seç ve bir kez çalıştır. Önceki `createOmicsRouteForms` fonksiyonunu yeniden çalıştırma; bu yeni dört V1 kopyası yaratır.

## 3. Sonuçları Google Sheets'te incele

Başarılı bir çalıştırma şu iki yeni sekmeyi oluşturur:

- **Form bağlantıları v2** — XP, XB, YP, YB, ZP, ZB, WP, WB için düzenleme ve yanıt bağlantıları.
- **Dağıtım ve zaman kaydı v2** — 24 katılımcı (U01–U24), her biri iki görev olmak üzere 48 boş kayıt satırı.

İlk dört form, soruları, bağlantıları ve mevcut yanıt hedefleriyle korunur. Bunların sadece kod doğrulama aralığı U01–U24 olarak genişler. Dört yeni form aynı özel Sheets dosyasına bağlanır ve yayımlanmamış taslak olarak oluşturulur. Orijinal V1 sekmeleri silinmez; yalnız V2 sekmelerini kullan.

| Kod | Görev | Kullanılacak kaynak |
|---|---|---|
| XP | 16S | OmicsRoute + belirtilen dokümantasyon |
| XB | 16S | Belirtilen dokümantasyon |
| YP | RNA-seq sayım matrisi | OmicsRoute + belirtilen dokümantasyon |
| YB | RNA-seq sayım matrisi | Belirtilen dokümantasyon |
| ZP | Bakteriyel WGS/AMR | OmicsRoute + belirtilen dokümantasyon |
| ZB | Bakteriyel WGS/AMR | Belirtilen dokümantasyon |
| WP | Shotgun metagenomik | OmicsRoute + belirtilen dokümantasyon |
| WB | Shotgun metagenomik | Belirtilen dokümantasyon |

Her form altı kez kullanılacak ve her katılımcı iki **farklı görev**, iki **farklı koşul** alacak. Katılımcı kodlarını dengeli çizelgedeki slotlara önceden rastgele ata.

## 4. Araştırmayı başlatmadan önce

Formlar yanıt toplamaya otomatik başlamaz ve kimseye davet gönderilmez. Önce [V2 protokolünü](USABILITY_STUDY_PROTOCOL_V2.md), ilgili etik/onam gerekliliklerini, son düzeltilmiş OmicsRoute dağıtımını, kaynak dokümantasyon sürümlerini ve erişim ayarlarını doğrula. Sonra formları yayınlayıp kontrollü biçimde katılımcıların **yanıt bağlantılarını** gönder. Düzenleme linkini veya özel Google Sheets dosyasını göndermemelisin.

Form gönderim zamanı başlangıç zamanını ölçmez; görev süresi moderatör tarafından alınır. Katılımcılardan e-posta/ad-soyad istenmez. Yanıtlar ve kod eşleştirmeleri yalnızca yetkilendirilmiş özel veride saklanır.

## Sorun çıkarsa

- "Yanıt mevcut" veya "moderatör tablosunda kayıt mevcut": script V1'i değiştirmeyi reddeder. Gerçek veri varsa protokolü geriye dönük değiştirme.
- "Form yayında": henüz yanıt yoksa kendi Form düzenleyicinde yayınlamayı durdur, sonra tekrar dene. Gerçek katılım başladıysa yükseltmeyi uygulama.
- "V2 sekmesi zaten mevcut": tekrar çalıştırma. Durumu ve önceki çalıştırma günlüğünü kontrol et. Yarım kalan kurulumda mevcut taslakları ve veri hedeflerini incelemeden sekmeleri/formları silme; yeni kopyalar oluşturma.
- Yetki hatası: doğru Google hesabı ve özel Sheets dosyası olduğundan emin ol. Script URL'deki dosyaya erişir, Drive dosyalarını aramaz.

## Doğrulama durumu

Kod Google Apps Script'in belgelenmiş Forms ve Sheets servisleri kullanılarak hazırlandı; sözdizimi ve taklit servislerle test edildi. Testte dört eski form korundu, dört yeni yayımlanmamış form oluşturuldu, U24 kabul edildi, 24 katılımcı/48 satır dengelendi ve yinelenen çalıştırma, mevcut yanıt, yayımlanmış form veya moderatör kaydı bulunan durumlarda mutasyon öncesi koruma doğrulandı. Google hesabında bu yükseltme henüz canlı olarak çalıştırılmadı; oluşan sekmeleri ve dört yeni formu çalıştırdıktan sonra kontrol et.

[Google Apps Script Form sınıfı](https://developers.google.com/apps-script/reference/forms/form) · [SpreadsheetApp](https://developers.google.com/apps-script/reference/spreadsheet/spreadsheet-app)
