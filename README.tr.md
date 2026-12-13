# saas-motion-kit (Türkçe)

**Yazılım ürünleri için tanıtım ve motion videolarını [HyperFrames](https://github.com/heygen-com/hyperframes) ve Claude Code ile üretme kiti.**

Kit üç şeyden oluşuyor: aşamalı bir süreç, bir bileşen stratejisi ve **110 görsel tema**. Amaç, "bir lansman videosuna ihtiyacımız var" noktasından render alınmış bir MP4'e, sonuç yapay zekâ işi gibi görünmeden ulaşmak.

[English README →](README.md) · [Tema galerisi →](https://tugrawork-creator.github.io/saas-motion-kit/) · [Geçiş atlası →](https://tugrawork-creator.github.io/saas-motion-kit/transitions/) · [Yaratıcı kas →](creative) · [Altı film →](examples/six-films) · [Örnek proje →](examples/acme-suite-loop) · [Katkı →](CONTRIBUTING.md)

> Bu repodaki bütün örneklerde **Acme** adında hayali bir şirket ve onun hayali ürünleri kullanılıyor. Gösterilen tüm rakamlar uydurmadır.

> **Tek kural: hiçbir video bir öncekinin kopyası gibi hissettirmemeli.** Efektleri, geçişleri ve bileşenleri tekrar etmeyin. Her videoda yeni bir bileşen icat edin. Tek bir efekt seçmeden önce mesajı ve tonu belirleyin.

**Yeni: [gerçek bir prompt ile başlayın](examples/prompts).** Bitmiş, 35 saniyelik maskotlu bir tanıtım videosunu üreten prompt'un kendisi, doldurulabilir şablonu ve her kapıda neler olduğu.

## v2.0'da neler yeni: sizin filmleriniz ve on donanım reklamı

![Donanım reklamı ailesi: yazılıma çevrilmiş on ürün reklamı fikri](docs/hardware-ad-family.jpg)

- **Kit artık sizin filmlerinize açık.** [`examples/community/`](examples/community), kitle gerçek ürünler için yapılmış filmlerin yeri. Her film brief'i, hareket defteriyle storyboard'u ve kompozisyonuyla duruyor; sonraki kişi nasıl yapıldığını görebiliyor. [CONTRIBUTING.md](CONTRIBUTING.md) neleri ekleyebileceğinizi (film, tema, geçiş, araç, ders) ve işi dürüst tutan kuralları anlatıyor: yalnızca göstermeye hakkınız olanı gösterin, yalnızca doğru olanı söyleyin, ödünç aldığınızı anın. Sadece videoyu paylaşmak isterseniz bir [Show your film](../../issues/new?template=show-your-film.yml) issue'su açmanız yeterli.
- **`tools/preflight.py`**, CI'ın pull request'te çalıştırdığı kontrolleri kendi bilgisayarınızda çalıştırıyor: gerekli dosyalar, tekrar denetimi, git'e girmemesi gereken render'lar ve büyük dosyalar, her font ve ses için lisans. GitHub ilk kez katkı yapanların kontrollerini bir bakımcı onaylayana kadar beklettiği için sonucu saniyeler içinde böyle öğreniyorsunuz.
  ```bash
  python tools/preflight.py examples/community/filmim
  ```
- **Donanım reklamı dili artık tam bir aile: on tema.** [101 Noise Cancelling](https://tugrawork-creator.github.io/saas-motion-kit/themes/101-noise-cancelling.html)'e dokuz yeni ürün reklamı fikri eklendi; her biri yazılım filmine çevrildi: [102 Exploded View](https://tugrawork-creator.github.io/saas-motion-kit/themes/102-exploded-view.html), [103 Edge Light](https://tugrawork-creator.github.io/saas-motion-kit/themes/103-edge-light.html), [104 Chip Reveal](https://tugrawork-creator.github.io/saas-motion-kit/themes/104-chip-reveal.html), [105 Colourways](https://tugrawork-creator.github.io/saas-motion-kit/themes/105-colourways.html), [106 Drop Test](https://tugrawork-creator.github.io/saas-motion-kit/themes/106-drop-test.html), [107 Unboxing](https://tugrawork-creator.github.io/saas-motion-kit/themes/107-unboxing.html), [108 Handoff](https://tugrawork-creator.github.io/saas-motion-kit/themes/108-handoff.html), [109 Fast Charge](https://tugrawork-creator.github.io/saas-motion-kit/themes/109-fast-charge.html), [110 Homing Arrow](https://tugrawork-creator.github.io/saas-motion-kit/themes/110-homing-arrow.html). Galeride **110 tema** var.
- **HyperFrames 0.10 ile denendi.** Örnekler HyperFrames 0.10.40 ile lint'ten geçirildi. [Build aşaması](playbook/05-build.md) artık güncel lint'in istediği "her sahne ayrı dosya" düzenini ve eklenti olarak kurulumu anlatıyor.
- **Düzeltmeler:** Acme Suite döngüsü artık fontlarının lisansını da içeriyor.

<details>
<summary><b>v1.4'te neler yeniydi: gerçek filmlerden öğren, yapanları an</b></summary>

- **[Referanslar](creative/references.md).** Sevdiğin gerçek videoları referans olarak getirebilirsin: herkesin paylaştığı lansman filmi, üç kez izlediğin reklam. Onlardan açıkça öğren. **Kural: her referans adı ve linkiyle anılır ve yalnızca dil ödünç alınır** (ritim, yapı, geçiş türü, kamera fikri). Görüntü, müzik, karakter, logo ya da metin asla alınmaz.
- **`tools/breakdown.py`** bir referansı çekimlerine ayırıyor. Sert kesimleri buluyor, ritmi ölçüyor (10 saniyedeki kesim sayısı, çekim süreleri, ilk 3 saniyenin hızı), her çekimden bir kareyle bir kontak sayfası hazırlıyor ve storyboard formatında taslak bir ledger yazıyor. Her analiz bir kredi başlığıyla açılıyor. Çıktı git'e girmeyen `.references/` klasörüne yazılıyor; başkasının emeği repona düşmüyor.
- **Unutulamayan kredi.** Bir referanstan ödünç alan çekimin notuna `ref:01` yaz ve referansı storyboard'un yanındaki [`REFERENCES.md`](templates/REFERENCES.md)'ye ekle. `variety_audit.py` ve GitHub Action, yaratıcısı ve linki olmayan bir `ref:` gördüğünde artık hata veriyor. `/saas-motion-video` skill'i de brief aşamasında referans videoları soruyor.
- **Düzeltmeler:** tema sayfaları artık "all 100 themes" demiyor. `history_report.py` sayı olarak yazılmış tema numaralarını kabul ediyor, `variety_audit.py` okunamayan bir süreyi çökmeden bildiriyor, `loop_check.py` ve `deliver.sh` hata yerine kullanım bilgisini gösteriyor.

</details>

<details>
<summary><b>v1.3'te neler yeniydi: donanım reklamları, yazılım için</b></summary>

![101 Noise Cancelling teması: hook, reveal, kanıt ve CTA kareleri](docs/theme-101.jpg)

- **Yeni tema ailesi: donanım reklamı dili (hardware-ad grammar).** Apple'ın ünlendirdiği sade donanım reklamlarının dilini yazılım filmlerine çeviriyor. İlk tema **[101 Noise Cancelling](https://tugrawork-creator.github.io/saas-motion-kit/themes/101-noise-cancelling.html)**: 38 dashboard ince dalga çizgileri hâlinde uğulduyor, ürün çevresinde sessiz bir alan açıyor ve sessizliği yalnızca tek bir sinyal bozuyor. Film tek bir ses tasarımı anına dayanıyor: drop'ta tam sessizliğe kesme.
- **[İnsan katmanı](creative/human-layer.md): üçgenden çıkmadan filmde insan.** Üretilmiş, kurgusal insanlar artık filmlere girebiliyor. Ama insan olan her çekim yine bir 3D hareket ve bir ürün adımı taşıyor. Beş format var: omuz üstü dalış, portal kartlar, elden arayüze, diorama sunucu, gözdeki metrik. Doğruluk kuralı da şu: üretilmiş insanlar oyuncudur, asla müşteri ya da referans değildir. Üretim fal hattıyla yapılıyor: Nano Banana 2 ile karakter kartı, Seedance 2.0 ve Kling O3 ile klipler, Bria ile matte. Pilot film **[Omuz Üstü Dalış](examples/human-layer-ots)**: gerçek Pulse arayüzü üretilmiş plate'in yeşil ekranına kare kare oturtuluyor, kamera ekrana dalıp 3D, üç adımlı bir tutorial'a giriyor, gerçek bir parmak Roll back'e basıyor ve yüze geri dönülüyor. İki yeni araç geldi: `tools/fal_shots.py` bir filmin `shots.json`'unu fal'da çalıştırıyor, `tools/screen_track.py` arayüz değiştirme için yeşil ekranı takip ediyor. Görüntüler git'e girmiyor; `placeholders.py` sayesinde kurgu görüntüsüz de izlenebiliyor.
- **Küçük düzeltmeler:** galeri artık tema sayısını "100" diye sabit yazmıyor, kendisi sayıyor. `tools/make_thumbs.py --only 101` de yalnızca değiştirdiğiniz temanın küçük resmini üretiyor.

</details>

<details>
<summary><b>v1.2'de neler yeniydi: aynı hikâye, altı film</b></summary>

![Aynı 12 saniyelik senaryo altı temada, altısı birlikte oynuyor](docs/six-films.gif)

- **[Aynı hikâye, altı film](examples/six-films).** Tek bir 12 saniyelik Acme Pulse senaryosu, galeriden altı tema ve hikâye dışında hiçbir şeyi ortak olmayan altı film. Her storyboard tekrar denetiminden geçti, her film kendi bileşenini icat etti: nota çizgisine yazılmış metrik (⌘K Keyboard Symphony), geri alan oklava (Clay Studio), canlı çizen kalem sismografı (Hand-Drawn Marker), sahne ışığı işareti (Dark Keynote), P1 oyun kolu (8-Bit Sidekick) ve yarım ton grafik (Pop-Art Ben-Day). Ortak [brief](examples/six-films/BRIEF.md) de klasörde; yedinci bir tema numarasıyla ajanınıza verebilirsiniz. Filmler [v1.2 release](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v1.2) sayfasında.
- **`tools/pick_themes.py`** ton ve hedef kitleye göre galeriden tema önerir, son beş videonuzda kullandığınız temaları atlar:
  ```bash
  python tools/pick_themes.py --tone playful --audience "developers" --history ~/.motion-ledger.json
  ```
- **`tools/history_report.py`** video geçmişinizi tek sayfalık bir rapora çevirir: sürekli başvurduğunuz geçiş, giriş ve ease'ler ile hiç denemediğiniz atlas geçişleri ve temalar. `variety_audit.py --append` artık `--theme NNN` de alıyor, böylece geçmiş hangi videoda hangi temanın kullanıldığını biliyor.
- **GitHub Action** ([`variety-audit.yml`](.github/workflows/variety-audit.yml)) her push ve pull request'te bütün `STORYBOARD.md` dosyalarını denetler. Kendini tekrar eden bir storyboard kontrolden geçemez.
- **Şablon repo.** ### Eklenti olarak kurun (klonlamadan)

Kiti kendi proje klasörünüzün içinden kullanın:

```bash
claude plugin marketplace add tugrawork-creator/saas-motion-kit
claude plugin install saas-motion-kit@saas-motion-kit

# videoyu kuran HyperFrames skill'leri
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

Ardından Claude Code'da, kendi projenizde:

```
/saas-motion-kit:saas-motion-video  https://urununuz.com için 45 sn'lik LinkedIn tanıtımı yapalım. Tema 055 (Bento Grid), müzikli, seslendirmesiz.
```

Eklenti playbook'u, yaratıcı rehberleri, şablonları, araçları ve tema verisini beraberinde getirir; brief, storyboard ve kompozisyon sizin projenize yazılır. Güncellemek için: `claude plugin update saas-motion-kit@saas-motion-kit`. Python 3 ve ffmpeg gerekir.

### Ya da klonlayın

GitHub'da **Use this template** ile denetim Action'ı hazır kendi reponuzu açabilir ya da kiti klonlayabilirsiniz:

```bash
git clone https://github.com/tugrawork-creator/saas-motion-kit && cd saas-motion-kit
npx skills add heygen-com/hyperframes
cd examples/acme-suite-loop && npx hyperframes preview
```

Ardından repo kökünde Claude Code'u açın ve şunu yazın:

```
/saas-motion-video  https://urununuz.com için 45 sn'lik LinkedIn tanıtımı yapalım. Tema 055 (Bento Grid), müzikli, seslendirmesiz.
```

## Katkı

Kitle bir film mi yaptınız? [`examples/community/`](examples/community) altına ekleyin ya da yalnızca [gösterin](../../issues/new?template=show-your-film.yml). Yeni temalar, geçişler, araçlar ve zor öğrenilmiş dersler de memnuniyetle kabul edilir. Kurallar ve ilk pull request'ten önce çalıştırabileceğiniz ön kontrol [CONTRIBUTING.md](CONTRIBUTING.md) dosyasında (İngilizce).

## Deneyimden çıkan dersler

- **4K render alın, küçülterek teslim edin.** Doğrudan 1080p render'a göre çok daha temiz sonuç verir.
- **Türkçe karakterler:** fontların `latin-ext` alt kümelerini yerel olarak ekleyin, yoksa ş, ğ ve İ harfleri bozulur.
- **Büyük harf:** CSS `uppercase` Türkçede "i" harfini "İ" yapar. Bu yüzden büyük harfli metni doğrudan büyük harfle yazın ve İngilizce kelimelere `lang="en"` ekleyin.
- **Döngüler:** her ortam hareketi, döngü süresine tam sayıda tur sığacak şekilde periyodik olmalı. Birleşim noktasını `tools/loop_check.py` ile doğrulayın.
- **Ses:** saf sinüs efektleri ürkütücü duyulur; marimba ya da tahta blok gibi sıcak tınılar kullanın.
- **Az yazı:** izleyici hikâyeyi okumadan anlamalı. İlerleme çubuğu da kullanmayın.
- **MusicGen:** modelin ağırlıkları ticari olmayan kullanım lisanslıdır (CC-BY-NC). Ticari işlerde lisanslı müzik kullanın.

## Lisans

Kod ve dokümanlar MIT lisanslıdır; fontlar SIL OFL 1.1 ile dağıtılır. Acme ve ürünleri hayalidir.
