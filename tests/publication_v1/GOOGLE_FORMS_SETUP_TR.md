# Google Forms ile OmicsRoute kullanıcı çalışması

**Durum:** Google Apps Script kurulum taslağı hazır. Google hesabında henüz form veya gerçek katılımcı kaydı oluşturulmadı. Komut dosyası yerel JavaScript sözdizimi ve taklit servislerle kontrol edildi; Google hesabında canlı çalıştırılmadı.

## Tek seferde dört taslak oluşturma

1. Google hesabınızla [Google Apps Script](https://script.google.com/) sayfasında yeni bir proje açın.
2. [create_google_forms.gs](create_google_forms.gs) içeriğini kopyalayıp varsayılan Code.gs içeriğinin yerine yapıştırın.
3. Dosyayı kaydedin. Fonksiyon listesinden `createOmicsRouteForms` seçin ve **Run / Çalıştır** düğmesine basın. Yalnızca uygun hesabın Google Forms ve Sheets izinlerini inceleyip yetkilendirin.
4. Çalıştırma günlüğünde dört düzenleme bağlantısı ve özel araştırmacı Google Sheets bağlantısı görünür. Script her çalıştırıldığında yeni taslaklar üretir; aynı ihtiyacınız için tekrar çalıştırmayın.
5. Sheets dosyasında dört formun bağlantısı ve U01–U20 için 40 dönemlik dağıtım ve zaman kayıt satırı hazır olur. Google Forms yanıtları aynı çalışma dosyasındaki forma özgü yanıt sekmelerine aktarılacak şekilde bağlanır.
6. **Taslaklar yayınlanmaz.** Kurumunuzun uygun etik/onam değerlendirmesi, veri saklama ve Google hesabının uygunluğu, protokol/pilot, bağlantılar ve düzeltmeleri içeren dondurulmuş OmicsRoute sürümü doğrulandıktan sonra her formu açıp yayınlayın. Yanıt özetlerinin katılımcılara açık olmadığını, e-posta toplanmadığını ve uygun katılımcı erişimini kontrol edin. Kurum hesabınızın erişim politikaları farklılık gösterebilir. Başka bir hesapla/gizli pencerede katılımcı erişimini kontrol edin; sorun varsa kurum ayarlarına göre uygun paylaşım yapılmadan linkleri göndermeyin.
7. Katılımcıya **düzenleme linki veya Sheets linki değil**, yalnızca kendi anketi için yanıt bağlantısı ve anonim kod gönderin. Yayın sonrasında yanıt bağlantılarını tekrar kontrol edin ve gerekirse özel planlama tablosunda güncelleyin.

## Dağıtım

| Form | İçerik |
|---|---|
| XP | 16S görevi – OmicsRoute ile |
| XB | 16S görevi – yalnızca resmî dokümantasyonla |
| YP | RNA-seq sayım matrisi görevi – OmicsRoute ile |
| YB | RNA-seq sayım matrisi görevi – yalnızca resmî dokümantasyonla |

| Atanan anonim kodlar (örnek dengeleme) | 1. dönem | 2. dönem |
|---|---|---|
| U01, U05, U09, U13, U17 | XP | YB |
| U02, U06, U10, U14, U18 | XB | YP |
| U03, U07, U11, U15, U19 | YP | XB |
| U04, U08, U12, U16, U20 | YB | XP |

Önceden rastgele katılımcı-kod eşleştirmesi yapın. Atanan kişiye ilk linki gönderip görevi tamamlamasını bekleyin; kısa aradan sonra ikinci linki iletin. Her dönem en fazla 10 dakika. Google Forms'un gönderim zaman damgası, görevin ne zaman başladığını ölçmez; moderatör başlangıç/bitişi ve tamamlanma durumunu özel çizelgede kaydeder. Bir formu doldurup geri dönerek düzeltme yapmasına veya cevap anahtarını görmesine izin vermeyin. Bir katılımcının iki görevi aynı kodla eşleştirilir.

**Örnek davet mesajı (etik/onam ve yayın doğrulandıktan sonra):**

> Merhaba, geliştirdiğimiz OmicsRoute biyoinformatik analiz planlama sisteminin kullanılabilirliğini değerlendirmek için kısa bir araştırma yürütüyoruz. İki ayrı varsayımsal görev yer alıyor; her biri en fazla 10 dakika sürüyor. Kod veya ham veri analizi gerekmiyor. Katılım gönüllüdür. Katılımcı kodunuz: [UXX]. Uygun olduğunuzda çalışmayı birlikte gerçekleştirebiliriz. İlk görev bağlantınız: [yalnızca atanan ilk formun yanıt bağlantısı].

## Veri yönetimi

Kodlar anonim/pseudonim çalışma tanımlayıcısıdır. Doldurulan cevaplar, katılımcı koduyla ilişkilendirilebilir; e-posta/ad-soyad istenmez. Google Sheets çalışma dosyası ve düzenleme bağlantıları **özel tutulmalıdır**. Google hesabının kendi altyapı ve erişim koşulları nedeniyle bunu mutlak anonimlik olarak tanımlamayın. Onam ve kimlik-kod bağlantısı gerekiyorsa ayrı kurum-onaylı şekilde saklanmalıdır. Gerçek yanıtları GitHub'a yüklemeyin. Katılımcıların formdaki üç açık yanıt alanını boş bırakabilmesine izin verilir; bu durum protokol kapsamında eksik/başarısız bileşen olarak kaydedilebilir. Zorluk sorusu isteğe bağlıdır; gerçek değer yoksa NA. Sonuç analizi [kilitlenmiş protokol](USABILITY_STUDY_PROTOCOL.md) ile yapılır.

## Resmî teknik dokümantasyon

- [Google Forms — paylaşma ve yayınlama](https://support.google.com/docs/answer/2839588)
- [Apps Script — FormApp.create(title, isPublished)](https://developers.google.com/apps-script/reference/forms/form-app)
- [Apps Script — Form sınıfı ve yanıt hedefi](https://developers.google.com/apps-script/reference/forms/form)

Formlar yayına alınmadan önce düzeltilmiş canlı uygulama ve dondurulmuş doküman bağlantıları mutlaka doğrulanmalıdır.
