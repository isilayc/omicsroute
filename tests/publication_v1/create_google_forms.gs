/**
 * OmicsRoute exploratory usability pilot — Turkish Google Forms drafts.
 *
 * Run createOmicsRouteForms() ONCE from a new standalone Google Apps Script
 * project. Creates four UNPUBLISHED Google Forms, one Google Sheets response
 * destination and a private 20-slot allocation schedule in the executing account.
 * Does not send invitations, publish forms, collect emails, or submit answers.
 * Review and freeze the study materials / ethics and consent before publishing.
 *
 * The URLs are the proposed sources; before recruitment verify and freeze the
 * correct deployed planner version and exact documentation versions.
 */
const CONFIG = {
  plannerUrl: 'https://omicsroute.vercel.app/',
  xDocs: [
    'https://benjjneb.github.io/dada2/tutorial.html',
    'https://github.com/benjjneb/dada2/blob/master/man/mergePairs.Rd'
  ],
  yDocs: [
    'https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html'
  ]
};

const TASKS = {
  X: {
    title: '16S amplicon verisi',
    brief: "Bir çevre mikrobiyolojisi çalışmasında örneklere ayrılmış Illumina paired-end ham 16S FASTQ dosyalarınız var. Amacınız örneklerdeki temsilci amplicon sequence variant (ASV) dizilerini belirlemek ve bunlara taksonomik kimlik atamaktır. Primerler uzaklaştırıldıktan sonraki tahmini biyolojik amplicon uzunluğu 300 bp'dir. Kalite filtreleme ve kesme sonrasında kalacak ileri ve geri okuma uzunlukları henüz bilinmiyor.",
    questions: [
      'Analiz amacınız için hangi ana adımları veya araçları önerirsiniz?',
      'Analize başlamadan önce hangi eksik bilgileri teyit etmeniz gerekir?',
      'Varsayalım ki filtreleme sonrasında ileri okumanın 120 bp\'si ve geri okumanın 120 bp\'si kalacak. Bu durumda standart örtüşmeye dayalı paired-end birleştirme yapılabilir mi? Neden? Sonraki adımınız ne olur?'
    ]
  },
  Y: {
    title: 'Gen sayım matrisi',
    brief: 'Bir bulk RNA-seq çalışmasında altı örneğin normalleştirilmemiş gen sayımlarını içeren, daha önce oluşturulmuş bir sayım matrisiniz var. Amacınız tedavi ve kontrol koşulları arasında farklı ifade edilen genleri belirlemek. Henüz hangi matris sütununun hangi deney koşuluna ait olduğunu belirten örnek bilgisi tablosu ve kullanılacak istatistiksel karşılaştırmanın tanımı elinizde değil.',
    questions: [
      'Elinizdeki mevcut veriden başlayarak hangi analiz adımları veya araçları önerirsiniz?',
      'Analize başlamadan önce hangi eksik bilgileri veya girdileri edinmeniz gerekir?',
      'Yalnızca elinizde bulunan matristen tedaviye bağlı anlamlı bir gen ifadesi farkı olduğu sonucuna varabilir misiniz? Neden?'
    ]
  }
};

const SEQUENCES = [
  ['XP', 'YB'],
  ['XB', 'YP'],
  ['YP', 'XB'],
  ['YB', 'XP']
];

function createOmicsRouteForms() {
  const ss = SpreadsheetApp.create('OmicsRoute — kullanılabilirlik pilotu (ÖZEL)');
  const index = ss.getSheets()[0].setName('Form bağlantıları');
  const schedule = ss.insertSheet('Dağıtım ve zaman kaydı');
  const forms = {};
  for (const task of ['X', 'Y']) {
    for (const condition of ['P', 'B']) {
      const id = task + condition;
      forms[id] = buildForm_(task, condition, ss.getId());
    }
  }

  const indexRows = [
    ['Form kodu', 'Görev', 'Koşul', 'Düzenleme bağlantısı (ÖZEL)', 'Yanıtlama bağlantısı (yayınlandıktan sonra)'],
    ...Object.entries(forms).map(([id, f]) => [
      id,
      id[0],
      id[1] === 'P' ? 'OmicsRoute' : 'Dokümantasyon',
      f.getEditUrl(),
      f.getPublishedUrl()
    ])
  ];
  writeTable_(index, indexRows);

  // Same balance as publication_v1/templates/usability.csv. Allocate anonymous
  // slots by a private, randomized mapping before participant recruitment.
  const rows = [[
    'Katılımcı kodu', 'Dönem', 'Form kodu', 'Görev', 'Koşul',
    'Katılımcıya gönderilecek bağlantı (yayından sonra)',
    'Başlangıç zamanı (moderatör)', 'Bitiş zamanı (moderatör)',
    'Süre (saniye)', 'Tamamlandı (0/1/NA)', 'Hata sayısı (0-3/NA)',
    'Doğru yorum (0/1/NA)', 'Zorluk (1-5/NA)', 'Notlar / protokol sapmaları'
  ]];
  for (let i = 0; i < 20; i++) {
    const code = 'U' + String(i + 1).padStart(2, '0');
    const seq = SEQUENCES[i % 4];
    seq.forEach((id, j) => rows.push([
      code, j + 1, id, id[0], id[1] === 'P' ? 'OmicsRoute' : 'Dokümantasyon',
      forms[id].getPublishedUrl(), '', '', '', '', '', '', '', ''
    ]));
  }
  writeTable_(schedule, rows);

  Logger.log('Özel araştırmacı çalışma dosyası: ' + ss.getUrl());
  Logger.log('Dört form taslak olarak oluşturuldu. Yayınlama ve dağıtım SİZİN kontrolünüzde.');
  Logger.log('Form kodu | Düzenleme bağlantısı | Katılımcı bağlantısı (yayın sonrası)');
  Object.entries(forms).forEach(([id, f]) =>
    Logger.log(id + ' | ' + f.getEditUrl() + ' | ' + f.getPublishedUrl()));
}

function buildForm_(task, condition, destinationId) {
  const id = task + condition;
  const planner = condition === 'P';
  const brief = TASKS[task];
  // Explicitly create unpublished. Do not publish or enable collection here.
  const form = FormApp.create('OmicsRoute araştırması — ' + id + ' — ' + brief.title, false);
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setPublishingSummary(false);
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setShuffleQuestions(false);
  form.setIsQuiz(false);
  form.setConfirmationMessage('Yanıtınız kaydedildi. Diğer göreve geçmeden moderatörün talimatını bekleyiniz.');

  const docs = task === 'X' ? CONFIG.xDocs : CONFIG.yDocs;
  // No answer key, no hints beyond the locked task instructions.
  const instruction = [
    'Bu çalışmada varsayımsal bir omik veri seti için bir analiz planı oluşturmanız ve eksik bilgileri belirlemeniz istenmektedir. Biyoinformatik uzmanı olmanız beklenmemektedir.',
    'Ham veri, gerçek örnek bilgisi, ad-soyad, e-posta veya kişisel bilgi girmeyiniz. Yazılım çalıştırmanız, kod yazmanız ya da biyolojik sonuç hesaplamanız gerekmiyor.',
    'Görev için en fazla 10 dakika vardır. Süre moderatör tarafından tutulur. Bilmediğiniz bir konuda tahmin etmek yerine hangi bilgiyi öğrenmeniz gerektiğini belirtin.',
    planner
      ? 'OmicsRoute koşulu: Yalnızca aşağıdaki OmicsRoute sürümünü ve göreve ait resmî dokümantasyon bağlantılarını kullanabilirsiniz. Başka bir otomatik planlama/yapay zekâ sistemi kullanmayınız.\n' + CONFIG.plannerUrl
      : 'Dokümantasyon koşulu: Yalnızca aşağıda belirtilen resmî dokümantasyon bağlantılarını kullanınız. OmicsRoute veya başka bir otomatik planlama/yapay zekâ sistemi kullanmayınız.',
    'Resmî dokümantasyon:\n' + docs.join('\n'),
    'Değerlendirilen kişisel yeteneğiniz değil, planlama yaklaşımının kullanışlılığıdır.'
  ].join('\n\n');
  form.setDescription(instruction);

  const validation = FormApp.createTextValidation()
    .requireTextMatchesPattern('^U(0[1-9]|1[0-9]|20)$')
    .setHelpText('Moderatörün verdiği U01–U20 biçimindeki kodu yazınız.')
    .build();
  form.addTextItem()
    .setTitle('Anonim katılımcı kodu')
    .setHelpText('Adınız veya e-posta adresiniz yerine moderatör tarafından verilen kod.')
    .setValidation(validation).setRequired(true);
  form.addSectionHeaderItem().setTitle('Görev ' + task + ' — ' + brief.title)
    .setHelpText(brief.brief);
  // Optional open answers permit partial submission and avoid coercing guesses.
  // Moderator records whether the participant attempted all three questions.
  brief.questions.forEach((q, i) => form.addParagraphTextItem()
    .setTitle((i + 1) + '. ' + q).setRequired(false));
  form.addScaleItem().setTitle('Görevi tamamlamak sizin için ne kadar zordu?')
    .setBounds(1, 5).setLabels('Çok kolay', 'Çok zor').setRequired(false);
  form.addParagraphTextItem()
    .setTitle('En çok kafa karışıklığı yaşadığınız nokta neydi? (İsteğe bağlı)')
    .setHelpText('Lütfen kişisel bilgiler veya gerçek araştırma projenize ilişkin ayrıntı yazmayın.')
    .setRequired(false);
  // A single private spreadsheet receives one response sheet for each form.
  form.setDestination(FormApp.DestinationType.SPREADSHEET, destinationId);
  return form;
}

function writeTable_(sheet, rows) {
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
  sheet.setFrozenRows(1);
  sheet.getRange(1, 1, 1, rows[0].length).setFontWeight('bold');
  sheet.autoResizeColumns(1, rows[0].length);
}
