/**
 * OmicsRoute usability pilot V2: add four WGS/shotgun forms to V1 Google Sheets.
 *
 * Copy this file into a NEW .gs file in the existing Apps Script project,
 * replace ORV2_SPREADSHEET_URL with the existing PRIVATE spreadsheet URL,
 * then run upgradeOmicsRouteForms() once.
 *
 * This is a PRE-COLLECTION migration only. It refuses to change existing forms
 * if any responses or moderator records exist, or if they are published.
 * It preserves existing four forms, their questions, their respondent URLs,
 * response destinations and V1 sheets. Only participant-code validation is
 * expanded from U01-U20 to U01-U24. New forms are unpublished drafts.
 */
const ORV2_SPREADSHEET_URL = 'BURAYA_MEVCUT_GOOGLE_SHEETS_LINKINI_YAPISTIR';
const ORV2_PLANNER_URL = 'https://omicsroute.vercel.app/';
const ORV2_TASKS = {
  Z: {
    title: 'Bakteriyel WGS',
    brief: 'Çevresel bir bakteriyel izolatın Illumina paired-end ham tüm genom dizileme (WGS) FASTQ dosyalarınız var. Amacınız izolatın genomunu oluşturmak ve bilinen antimikrobiyal direnç (AMR) ile ilişkili genlerin varlığını araştırmak. İzolatın kesin türü, okuma kalitesi ve genom kapsama düzeyi henüz doğrulanmamış. Fenotipik antibiyotik duyarlılık testi sonucunuz yok.',
    questions: [
      'Ham veriden başlayarak genom assembly ve AMR gen araştırması için hangi ana analiz adımlarını veya araçları önerirsiniz?',
      'Analize başlamadan ve elde edilen genomu yorumlamadan önce hangi eksik bilgileri veya kalite kontrollerini teyit etmeniz gerekir?',
      'Bir AMR ile ilişkili genin genomda bulunduğunu varsayalım. Sadece bu bulguya dayanarak izolatın ilgili antibiyotiğe fenotipik olarak kesin dirençli olduğunu söyleyebilir misiniz? Neden?'
    ],
    docs: [
      'https://ablab.github.io/spades/getting-started.html',
      'https://www.ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/AMRFinder/',
      'https://github.com/ncbi/amr/wiki/Interpreting-results'
    ]
  },
  W: {
    title: 'Shotgun metagenomik',
    brief: 'Bir çevresel mikrobiyom çalışmasında birden fazla örneğe ait Illumina paired-end ham shotgun metagenomik FASTQ dosyalarınız var. Amacınız bakteri ve arke topluluklarının taksonomik bileşimini ve göreli bolluklarını karşılaştırmak. Kullanılacak referans veri tabanı, dizileme derinliği ve bilgisayarınızın uygun RAM/disk kapasitesi henüz belirlenmemiş.',
    questions: [
      'Ham veriden başlayarak bakteri ve arke topluluklarının taksonomik profillemesi için hangi ana adımları veya araçları önerirsiniz?',
      'Taksonomik sınıflandırmayı ve yöntem seçimini güvenilir şekilde planlamak için hangi eksik bilgileri veya teknik gereklilikleri teyit etmeniz gerekir?',
      'Bir taksonun göreli bolluğunun iki örnek arasında %10’dan %20’ye yükseldiğini varsayalım. Yalnızca bu bilgi ile ilgili organizmanın mutlak hücre sayısının iki katına çıktığını söyleyebilir misiniz? Neden?'
    ],
    docs: [
      'https://training.galaxyproject.org/training-material/topics/microbiome/tutorials/taxonomic-profiling/tutorial.html',
      'https://huttenhower.sph.harvard.edu/metaphlan/',
      'https://github.com/DerrickWood/kraken2/blob/master/docs/MANUAL.html'
    ]
  }
};

function upgradeOmicsRouteForms() {
  // Validate manually provided target; no broad Drive search or guessing.
  const url = ORV2_SPREADSHEET_URL.trim();
  if (!/^https:\/\/docs\.google\.com\/spreadsheets\/d\/[A-Za-z0-9_-]+(?:\/|$)/.test(url)) {
    throw new Error('ORV2_SPREADSHEET_URL satırına mevcut özel Google Sheets dosyasının tam bağlantısını yapıştırın.');
  }
  const ss = SpreadsheetApp.openByUrl(url);
  const v2IndexName = 'Form bağlantıları v2';
  const v2ScheduleName = 'Dağıtım ve zaman kaydı v2';
  if (ss.getSheetByName(v2IndexName) || ss.getSheetByName(v2ScheduleName)) {
    throw new Error('Bu dosyada V2 sekmesi zaten mevcut. Tekrar çalıştırmayın; V2 sekmelerini ve çalıştırma günlüğünü kontrol edin.');
  }
  const oldIndex = ss.getSheetByName('Form bağlantıları');
  const oldSchedule = ss.getSheetByName('Dağıtım ve zaman kaydı');
  if (!oldIndex || !oldSchedule) throw new Error('Önceki OmicsRoute V1 sekmelerini içeren doğru dosyayı seçin. Hiçbir değişiklik yapılmadı.');
  const oldRows = oldIndex.getDataRange().getValues();
  const oldScheduleRows = oldSchedule.getDataRange().getValues();
  if (oldRows[0][0] !== 'Form kodu' || oldRows[0][3] !== 'Düzenleme bağlantısı (ÖZEL)' ||
      oldScheduleRows[0][0] !== 'Katılımcı kodu' || oldScheduleRows[0][5] !== 'Katılımcıya gönderilecek bağlantı (yayından sonra)') {
    throw new Error('V1 tablolarının beklenen şablonu bulunamadı. Hiçbir değişiklik yapılmadı.');
  }
  if (oldScheduleRows.slice(1).some(row => row.slice(6).some(v => v !== '' && v !== null))) {
    throw new Error('V1 moderatör tablosunda kayıt mevcut. Araştırma başladıysa tasarımı değiştirmeyin; hiçbir değişiklik yapılmadı.');
  }

  const oldCodes = ['XP', 'XB', 'YP', 'YB'];
  const forms = {};
  const codeItems = {};
  // Preflight all existing forms before any writes.
  for (const code of oldCodes) {
    const row = oldRows.slice(1).filter(r => r[0] === code);
    if (row.length !== 1 || typeof row[0][3] !== 'string' || !row[0][3].startsWith('https://docs.google.com/forms/')) {
      throw new Error('V1 form bağlantısı bulunamadı veya yinelenmiş: ' + code);
    }
    const form = FormApp.openByUrl(row[0][3]);
    if (form.getDestinationId() !== ss.getId()) throw new Error(code + ': yanıt hedefi seçilen Sheets dosyası değil.');
    if (form.getResponses().length > 0) throw new Error(code + ': yanıt mevcut. Hiçbir form değiştirilmedi; V1 çalışmasını koruyun.');
    if (form.supportsAdvancedResponderPermissions() ? form.isPublished() : form.isAcceptingResponses()) {
      throw new Error(code + ': form yayında/yanıt kabul ediyor. Henüz veri toplamadıysanız önce yayınlamayı durdurun ve tekrar çalıştırın.');
    }
    const items = form.getItems(FormApp.ItemType.TEXT).filter(i => i.getTitle() === 'Anonim katılımcı kodu');
    if (items.length !== 1) throw new Error(code + ': katılımcı kodu alanı benzersiz değil.');
    codeItems[code] = items[0].asTextItem();
    forms[code] = form;
  }
  if (new Set(Object.values(forms).map(f => f.getId())).size !== 4) throw new Error('V1 form bağlantılarının dört ayrı forma ait olması gerekir.');

  const sequenceRows = orv2Allocation_();
  // Write a new index before creating drafts, so partial failures are visible
  // and rerunning cannot accidentally duplicate drafts. Retain V1 sheets.
  const index = ss.insertSheet(v2IndexName);
  const indexHeader = ['Form kodu', 'Görev', 'Koşul', 'Düzenleme bağlantısı (ÖZEL)', 'Yanıtlama bağlantısı (yayınlandıktan sonra)'];
  orv2Write_(index, [indexHeader]);
  for (const code of oldCodes) {
    // Preserve all substantive task content and existing form URLs.
    codeItems[code].setValidation(orv2Validation_());
    orv2AppendIndex_(index, code, forms[code]);
  }
  for (const task of ['Z', 'W']) {
    for (const condition of ['P', 'B']) {
      const code = task + condition;
      const form = FormApp.create('OmicsRoute araştırması — ' + code + ' — ' + ORV2_TASKS[task].title, false);
      // Record draft URL immediately in case a subsequent setup step fails.
      Logger.log('Yeni yayımlanmamış taslak oluşturuldu: ' + code + ' ' + form.getEditUrl());
      orv2AppendIndex_(index, code, form);
      orv2ConfigureNewForm_(form, task, condition, ss.getId());
      forms[code] = form;
    }
  }
  const schedule = ss.insertSheet(v2ScheduleName);
  const header = [
    'Katılımcı kodu', 'Dönem', 'Form kodu', 'Görev', 'Koşul',
    'Katılımcıya gönderilecek bağlantı (yayından sonra)',
    'Başlangıç zamanı (moderatör)', 'Bitiş zamanı (moderatör)',
    'Süre (saniye)', 'Tamamlandı (0/1/NA)', 'Hata sayısı (0-3/NA)',
    'Doğru yorum (0/1/NA)', 'Zorluk (1-5/NA)', 'Notlar / protokol sapmaları'
  ];
  const rows = [header, ...sequenceRows.map(r => [
    r.participant, r.period, r.form, r.task, r.condition === 'P' ? 'OmicsRoute' : 'Dokümantasyon',
    forms[r.form].getPublishedUrl(), '', '', '', '', '', '', '', ''
  ])];
  orv2Write_(schedule, rows);
  Logger.log('V2 hazır: 4 eski + 4 yeni form, 24 katılımcı, 48 görev dönemi. Hiçbir form yayınlanmadı.');
  Logger.log('Sadece V2 sekmelerini kullanın: ' + ss.getUrl());
}

/** Four tasks, every ordered distinct task pair and both first-period conditions.
 *  4 x 3 x 2 = 24 slots, one planner and one baseline task per person.
 *  Exactly 6 rows per task/condition, 3 in period 1 and 3 in period 2.
 */
function orv2Allocation_() {
  const tasks = ['X', 'Y', 'Z', 'W'];
  const out = [];
  let i = 0;
  for (const first of tasks) {
    for (const second of tasks) {
      if (first === second) continue;
      for (const firstCondition of ['P', 'B']) {
        const code = 'U' + String(++i).padStart(2, '0');
        const secondCondition = firstCondition === 'P' ? 'B' : 'P';
        out.push({participant:code,period:1,task:first,condition:firstCondition,form:first+firstCondition});
        out.push({participant:code,period:2,task:second,condition:secondCondition,form:second+secondCondition});
      }
    }
  }
  if (i !== 24 || out.length !== 48) throw new Error('V2 dengeleme hatası.');
  for (const t of tasks) for (const c of ['P','B']) {
    const selected = out.filter(r => r.task === t && r.condition === c);
    if (selected.length !== 6 || selected.filter(r => r.period === 1).length !== 3) throw new Error('V2 grup dengeleme hatası: ' + t + c);
  }
  return out;
}

function orv2Validation_() {
  return FormApp.createTextValidation()
    .requireTextMatchesPattern('^U(0[1-9]|1[0-9]|2[0-4])$')
    .setHelpText('Moderatörün verdiği U01–U24 biçimindeki kodu yazınız.')
    .build();
}

function orv2ConfigureNewForm_(form, task, condition, destinationId) {
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setPublishingSummary(false);
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setShuffleQuestions(false);
  form.setIsQuiz(false);
  form.setConfirmationMessage('Yanıtınız kaydedildi. Diğer göreve geçmeden moderatörün talimatını bekleyiniz.');
  const def = ORV2_TASKS[task];
  form.setDescription([
    'Bu çalışmada varsayımsal bir omik veri seti için bir analiz planı oluşturmanız ve eksik bilgileri belirlemeniz istenmektedir. Biyoinformatik uzmanı olmanız beklenmemektedir.',
    'Ham veri, gerçek örnek bilgisi, ad-soyad, e-posta veya kişisel bilgi girmeyiniz. Yazılım çalıştırmanız, kod yazmanız ya da biyolojik sonuç hesaplamanız gerekmiyor.',
    'Görev için en fazla 10 dakika vardır. Süre moderatör tarafından tutulur. Bilmediğiniz bir konuda tahmin etmek yerine hangi bilgiyi öğrenmeniz gerektiğini belirtin.',
    condition === 'P'
      ? 'OmicsRoute koşulu: Yalnızca aşağıdaki OmicsRoute sürümünü ve göreve ait resmî dokümantasyon bağlantılarını kullanabilirsiniz. Başka bir otomatik planlama/yapay zekâ sistemi kullanmayınız.\n' + ORV2_PLANNER_URL
      : 'Dokümantasyon koşulu: Yalnızca aşağıda belirtilen resmî dokümantasyon bağlantılarını kullanınız. OmicsRoute veya başka bir otomatik planlama/yapay zekâ sistemi kullanmayınız.',
    'Resmî dokümantasyon:\n' + def.docs.join('\n'),
    'Değerlendirilen kişisel yeteneğiniz değil, planlama yaklaşımının kullanışlılığıdır.'
  ].join('\n\n'));
  form.addTextItem().setTitle('Anonim katılımcı kodu')
    .setHelpText('Adınız veya e-posta adresiniz yerine moderatör tarafından verilen kod.')
    .setValidation(orv2Validation_()).setRequired(true);
  form.addSectionHeaderItem().setTitle('Görev ' + task + ' — ' + def.title).setHelpText(def.brief);
  def.questions.forEach((q,i) => form.addParagraphTextItem()
    .setTitle((i+1) + '. ' + q).setRequired(false));
  form.addScaleItem().setTitle('Görevi tamamlamak sizin için ne kadar zordu?')
    .setBounds(1,5).setLabels('Çok kolay','Çok zor').setRequired(false);
  form.addParagraphTextItem().setTitle('En çok kafa karışıklığı yaşadığınız nokta neydi? (İsteğe bağlı)')
    .setHelpText('Lütfen kişisel bilgiler veya gerçek araştırma projenize ilişkin ayrıntı yazmayın.').setRequired(false);
  form.setDestination(FormApp.DestinationType.SPREADSHEET, destinationId);
}
function orv2AppendIndex_(sheet, code, form) {
  sheet.appendRow([code, code[0], code[1] === 'P' ? 'OmicsRoute' : 'Dokümantasyon',
    form.getEditUrl(), form.getPublishedUrl()]);
}
function orv2Write_(sheet, rows) {
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
  sheet.setFrozenRows(1);
  sheet.getRange(1,1,1,rows[0].length).setFontWeight('bold');
  sheet.autoResizeColumns(1,rows[0].length);
}
