# Mətn effektləri və teksturalar

### Neon hero rəqəm + sayğac
Status: müşahidə · Mənbə: Dft-V_lqhDR 0.4–1.7 s
Kiçik ağ lead-in ("I left my") + nəhəng condensed yaşıl rəqəm, güclü glow; $0→hədəf ~0.9 s ease-out; sonra üstündən geniş tracking-li ağ söz keçir.
Resept: PIL mask → 2 qat gaussian glow (r=8, r=30) additive; sayğac int(target*easeOutCubic(t/0.9)) format ','.

### Kəsilən söz (split-reveal)
Status: müşahidə · Mənbə: Dft-V_lqhDR 7.0–8.1 s
"PURE" ortadan üfüqi kəsilir, yarılar aralanır, arada qırmızı zolaqda ikinci söz ("burnout").
Resept: söz layer-i h/2-də iki hissə, ±gap ease-out, ortaya rect+mətn.

### 3D extrude emosiya sözü
Status: müşahidə · Mənbə: Dft-V_lqhDR 9.2 s ("TIRED"), 21.7 s ("digital products")
Krem fonda condensed söz, gradient üz + 10–20 px dərinlik (mask-ı 1px addımla aşağı-sağa təkrar), altında yumşaq böyük kölgə; hərflər tək-tək girir. Kiçik lead-in yuxarıda, izah aşağıda.

### Şərh subtitri: açar söz bold italic
Status: müşahidə · Mənbə: Dft-V_lqhDR 6.1, 13.4 s
Kiçik sans, söz-söz fade-in; yalnız açar söz bold italic. Vurğu rəngsiz.

### İkonlu cümlə
Status: müşahidə · Mənbə: Dft-V_lqhDR 17.5 s
Sözün yerinə UI elementi (toggle) qoyulur, o anda açılır və səhnədəki işıqlar da eyni rəngə keçir.

### Ghost əks-səda
Status: müşahidə · Mənbə: DgVaAgkMQIT 0.2–0.9 s
sözün altında 20% opacity surəti, ofset ilə gecikmiş hərəkət.

### Qara pill altyazı
Status: müşahidə · Mənbə: DgiIKLBKxeh 1.35–2.0
pill nöqtədən genişlənir, sonra içində mətn açılır ("for free").

### Sarı şaquli xətli açıqlama
Status: müşahidə · Mənbə: DgKO5tSuAXh 4–18 s
condensed caps 2 sətir, solda 6px sarı xətt; mask reveal soldan sağa ~1 s. Hər səhnənin eyni yeri = sistem.

### Obyektin arxasından çıxan başlıq
Status: müşahidə · Mənbə: DgKO5tSuAXh 19.25–21.5
mətn depth/insan maskasının arxasında yuxarı qalxır, sonda qabağa keçir. Resept: RVM/SAM maska ilə 3 qat.

### Əks-səda böyük söz
Status: müşahidə · Mənbə: DgKO5tSuAXh 1.25 s
başlığın 3× böyük, 25% opacity surəti arxada üfüqi sürüşür.

### Əl ilə çəkilmiş kontur
Status: müşahidə · Mənbə: DgKO5tSuAXh 16–18; Dft-V_lqhDR 18
maskanın kənarı narıncı/ağ xətt, hər 3–4 kadrda yenidən (boil).

### Söz-kəsim + tam fon inversiyası
Status: müşahidə · Mənbə: De9F95tu1vT
hər sözdə hard cut, fon krem↔tünd göy tam çevrilir; kəsimlər sürətlənir (22 → 7 kadr), zərbələrə düşür.

### Expo-out miqyas girişi
Status: müşahidə · Mənbə: De9F95tu1vT
söz 1.19 → 1.0 (hər kadr qalığın ~0.67-si), ilk 2 kadr blur.

### Maye (turbulence) giriş/çıxış
Status: müşahidə · Mənbə: De9F95tu1vT
mətn noise displacement ilə əyilib düzəlir.

### "i" nöqtəsinin düşməsi və hissə-hissə typewriter
Status: müşahidə · Mənbə: De9F95tu1vT
nöqtə yuxarıdan düşüb hərfə oturur; mətn hərf yox, heca/blok ilə yazılır.

### UI davranışı kimi mətn
Status: müşahidə · Mənbə: DfXekYuJMFd
seçim tutacaqları sözü "vurğulayır"; səhv yazı + qırmızı nöqtələr + autocorrect; context menu ilə söz silinib yenidən yazılır; iMessage bubble. Hər biri PIL-də sadə həndəsə ilə qurulur.

### Path üzrə fırlanan konsentrik mətn
Status: müşahidə · Mənbə: DfXekYuJMFd 4.7–5.4
3 halqa, fərqli ölçü/çəki (thin→bold), əks istiqamətdə fırlanır.

### Mötərizədə dəyişən emoji
Status: müşahidə · Mənbə: DfXekYuJMFd 11–13 s
"söz (emoji) söz →": mötərizə sabit, içi hər vuruşda dəyişir.

### Sözün içindən keçən kamera
Status: müşahidə · Mənbə: DfXekYuJMFd 10.5–10.9
tək nəhəng əyri söz, hərflər fərqli miqyasda (3D perspektiv), yaxınlaşır.

### Ransom-note hərflər
Status: müşahidə · Mənbə: DdY6Hg3pz-r 3.0 s
hər hərf ayrı düzbucaqlı kəsikdə, fərqli şrift/rəng/dönmə; bir-bir yapışır.

### Blok-highlight ilə yazılan mətn
Status: müşahidə · Mənbə: DdY6Hg3pz-r 5.0–5.75
növbəti sözün yeri ağ düzbucaqlı kimi görünür, sonra söz açılır.

### Komiks bubble typewriter
Status: müşahidə · Mənbə: DdY6Hg3pz-r 13.25–14.5
oval bubble, hərf-hərf (son hərf yarı şəffaf), "WTF!" partlayış etiketi.

### Aktiv sözü rənglənən mono altyazı
Status: müşahidə · Mənbə: DdY6Hg3pz-r, DfXekYuJMFd
kadrın aşağısında çox kiçik mono, oxunan söz sarı.

### Rəngli lent blokları yığını
Status: müşahidə · Mənbə: DI1XhkFSfs9 7.2–8.8
hər ifadə öz rəngli düzbucaqlısında, ±3° əyik, yeni blok yuxarıdan üstə oturur.

### Poster tipli rəng-sətir yığılması
Status: müşahidə · Mənbə: DI1XhkFSfs9 2.9–3.9
condensed caps, sətir başına fərqli ölçü/rəng + tünd kontur; hərflər soldan açılır.

### Personajın arxasındakı nəhəng söz
Status: müşahidə · Mənbə: DI1XhkFSfs9 0–1, DTnpxJEif1a 4.5
cutout ön qat, söz arxada.

### Nəhəng sözün fırlanaraq oxunması
Status: müşahidə · Mənbə: DTnpxJEif1a 5.2–6.6
şaquli "TAKE" 90° fırlanıb davam sözünə ("ME..") yer açır.

### Bədən ətrafında qövs mətni
Status: müşahidə · Mənbə: Dbvg-nZT6XL
baş/çiyin formasına uyğun Bezier path, hərflər tək-tək (son hərf 40% çəhrayı); ağ sətir + qırmızı caps açar söz altda paralel qövs.

### Mühit səthinə yazı (döşəmə, masa)
Status: müşahidə · Mənbə: Dbvg-nZT6XL 11.75–14.5
perspektiv homography ilə döşəmə/masa müstəvisinə yatırılmış nəhəng söz, insan üstündən örtür.

### Seçmə-rəngli video kart + 3 səviyyəli başlıq
Status: müşahidə · Mənbə: Dbvg-nZT6XL 14.6–16.7
qara fonda rounded kart, küncdə kiçik script + nəhəng condensed + incə sans; footage dəyişir, başlıq sabit.

### Adın sütuna uzanması
Status: müşahidə · Mənbə: Dbvg-nZT6XL 20.6–20.8
brend adı şaquli 4× stretch olur (arxada), sonra kəsim.

### Güzgü yarığı başlıq
Status: müşahidə · Mənbə: DeZ4uvdTtn3 13.3–14.1
nəhəng condensed söz üfüqi ikiyə ayrılır (alt-üst güzgü), aradan kiçik italik sətir.

### Obyektləşmiş söz
Status: müşahidə · Mənbə: DcCIAkTTdJ1
söz mənasının obyekti ilə: Hook qarmaq xəttində, BILL ilə uçan pul, Files ilə parçalanan qovluq, "Marketing" qayaya emboss.

### Baş ətrafında fırlanan sözlər (ağ siluet)
Status: müşahidə · Mənbə: DeZ4uvdTtn3 8.7–11.7
high-key ağ fon + qara profil; hər söz qövs boyunca girir, əvvəlki sönür.

### Kəsimlər boyu yığılan əl yazısı
Status: müşahidə · Mənbə: DfaHdixTWUY 23.5–26.5
cümlə hər B-roll kəsimində 1–2 söz uzanır, mövqe sabit.

### Kadr-hündürlüyündə tək söz sütunu
Status: müşahidə · Mənbə: DfaHdixTWUY 13.1, Dbvg-nZT6XL 2.6
ultra-condensed söz kadrın yuxarısından beldək, insan öndə; ağ flash ilə girir.

### 3D yazı tuneli
Status: müşahidə · Mənbə: DgfrbSrzLdW 0.4–1.1
nəhəng condensed sözlər perspektivdə iki yan divar, insan ortada.

### Qradiyent nəhəng açar söz (ağ fon)
Status: müşahidə · Mənbə: DgyyT4SzbFp 2.2
tünd mavi→firuzəyi, hərflər tək-tək, yumşaq eyni rəng glow.

### Glow söz-söz altyazı
Status: sınanıb (scripts/recipes.py `glow_words`, 2026-12-25) · Mənbə: Df4lMkoKEId 17.9–20, 56.25–58, 62.9–64.25
hər yeni söz bir az aşağıdan/yuxarıdan sarı və ya bənövşəyi glow ilə düşür, 2–3 kadrda yerinə oturub ağ (ağ fonda qara) olur. Split sərhədində durur.

### Şüşə/xrom 3D hərflərin yığılması
Status: sınanıb, qismən (scripts/recipes.py `assemble_letters`: hərəkət alınır, material yastı ekstruziyadır; şüşə/xrom üçün Blender) · Mənbə: Df4lMkoKEId 3.4–4.8, 10.9–12.4, 49.5–50.9
hərflər 3D-də dağınıq və fırlanmış gəlir, ~0.6 s-də sətrə oturur; material səhnə rənginə uyğun (şəffaf, qırmızı).

### Kamera ilə birgə maşınka yazısı
Status: müşahidə · Mənbə: Df4lMkoKEId 58.2–59.9
italik mətn nəhəng başlayır, hərf-hərf yazılır və kamera geri çəkildikcə obyektin (puf) üstündə kiçilib "yapışır".

### Söz = video pəncərəsi
Status: müşahidə · Mənbə: Dfph8HIJt_d 1.1–19
kadr mərkəzində nəhəng heavy sans söz; hərflərin içi bir klip, xarici başqa klip (və ya tərs rəng); hər nitq sözündə dəyişir.

### Hərf uzadılması
Status: müşahidə · Mənbə: Dfph8HIJt_d 3.9–7.6
danışanın uzatdığı saitlər yazıda təkrarlanır ("REAAAAL").

### Grotesk + script üst-üstə
Status: müşahidə · Mənbə: Deb1itnJjwq, DhGEUAeNW1B
qalın birinci sözün sağ-altına aksent rəngli əl yazısı ikinci söz minir.

### Rəqəm obyektin arxasında (yubiley kartı)
Status: müşahidə · Mənbə: Dg97qnetvMU 75–81
nəhəng metal rəqəm heykəlin arxasında böyüyüb dayanır; rəqəmlər arasında obyekt; dövri işıq süpürməsi.

### Sıx üst-üstə yığın (hərf-hərf blur giriş)
Status: müşahidə · Mənbə: DehkOI3qX6d 0.5–1, 22–24
qrotesk sətirlər interlinyaj <1; ağ/sarı növbə; hərflər soldan blur ilə; bitmiş yığın kiçilib yerini yeni cümləyə verir.

### Sətir ucları serif + ağır caps
Status: müşahidə · Mənbə: DehkOI3qX6d 11–13, 25–31
köməkçi sözlər incə serif və sətrin iki kənarında, açar söz aralarında/altında ağır caps.

### Qövs boyu mətn
Status: sınanıb · Mənbə: Dehjq7QqHeo 4.5–6.5, 17.3–18.6
mətn dairəvi obyektin kənarı boyu hərf-hərf yazılır, ağ glow.
Resept: `scripts/recipes2.py` → `arc_text()`.

### Ransom-note hərflər
Status: müşahidə · Mənbə: Dehjq7QqHeo 1–1.5, 10.5–11.4
hər hərf ayrı font/rəng/kağız parçası, 0.2 s-dən bir dəyişir.

### Səhnə səthinə yazı (döşəmə, masa üzü, su)
Status: müşahidə · Mənbə: DgivLJRMhw5 7.6, 5.0, 27.6
Söz homografiya ilə səthə yatırılır, əksi/dalğası qalır, kamera ilə birlikdə hərəkət edir.

### Səpələnmiş cümlə
Status: müşahidə · Mənbə: DgivLJRMhw5 2.3-4.6
Cümlənin hər sözü danışıqla ayrı yerdə çıxır və qalır; göz kadrı gəzir. Sonda nəhəng açar söz.

### Sözün mənasını geyinən vurğu
Status: müşahidə · Mənbə: DhA2f0Ehgth
GOLD qızıl gradient, SUNSET isti glow, CITY LIGHTS bənövşəyi + kontur, SHADOW əks tekstura. Qalan mətn neytral ağ qalır, ona görə hər biri hadisə olur.

### Seçim tutacaqlı mətn (selection handles)
Status: müşahidə · Mənbə: DhA2f0Ehgth 12.6-14, 25-27
Cümlə yazılır, kənarlarında telefon mətn-seçmə tutacaqları, mis rəng.

### 3 səviyyəli üst-üstə söz (kiçik sans + nəhəng sans + rəngli italic serif)
Status: müşahidə · Mənbə: DhNlAX-xp0h, Dg5E4GxRsCW
Serif yalnız emosional sözdə; rəng mövsümə görə (tünd yaşıl; yeni ildə krem). Giriş-çıxış istiqamətli smear ilə.

### Qalıcı CTA başlığı
Status: müşahidə · Mənbə: DhNlAX-xp0h 26.7+, Dg5E4GxRsCW 11.7+
"comment \"söz\"" yuxarıda qalır, altında addımlar dəyişir.

### Seçim çərçivəli vurğu sözü
Status: müşahidə · Mənbə: DhSvo_ZxDs_ 17.8-19
İri söz qırmızı punktir çərçivə + 4 künc kvadratı içində; hərflər qarışıq sıra ilə açılır.
