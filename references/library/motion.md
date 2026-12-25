# Animasiya və motion

### Rotoscope giriş: piksel mozaika → neon kontur
Status: müşahidə · Mənbə: Dft-V_lqhDR 0–0.4 s; ağ kontur 18.1–18.5 s
İnsan maskası kənarı: əvvəl iri yaşıl piksel bloklar, sonra glow-lu qırıq kontur, 12 kadrda sönür.
Resept: RVM maska → dilate-erode=kontur; blok effekti: maska zolağını 24 px-ə downsample/upsample nearest.

### Ön plan uçan obyektlər = keçid
Status: müşahidə · Mənbə: Dft-V_lqhDR 0.5–1.75 s
Əskinaslar müxtəlif dərinlikdə uçur (yaxındakılar motion blur), sonuncusu kadrı tam örtür və altında yeni səhnə açılır.

### İşıq nöqtəsi ilə yazılan sətir
Status: müşahidə · Mənbə: Dft-V_lqhDR 1.8–3.0 s
Parlaq nöqtə soldan sağa gedir, arxasında mətn açılır; sətir uzandıqca sola sürüşür.

### Nöqtə-kursor bütün videonu aparır
Status: müşahidə · Mənbə: DgNFIuNMby1
Eyni parlaq nöqtə: mətn yazır → halqa çəkir → dalğanın çuxurunda otrur → son imzanı yazır. Vahid motiv keçidləri bağlayır.

### Motion blur ilə etiket karuseli
Status: müşahidə · Mənbə: DgNFIuNMby1 4–6 s
pill etiket ~0.6 s qalır, növbətiyə üfüqi blur ilə keçir (directional blur 0→40px→0, 6 kadr).

### UI morph zənciri
Status: müşahidə · Mənbə: DgOxp-mMZRJ
Bir element (loqo kvadratı) növbəti UI-yə (axtarış sətri, düymə) forma/rəng dəyişərək keçir; hər mərhələ 1–2 s. Resept: rounded-rect parametrləri (x,y,w,h,r,rəng) lerp + easeInOutCubic; mətn morf bitəndə 4 kadr sonra.

### Kursor aktyoru
Status: müşahidə · Mənbə: DgOxp-mMZRJ 2–6 s; DgVaAgkMQIT 3.5–5.4
Əl ikonlu kursor yaylı yolla gəlir, hər klikdə element 0.94-ə sıxılır və ya rəng dalğası buraxır; hərəkətdə motion blur.

### Sözlərin yuxarıdan düşməsi
Status: müşahidə · Mənbə: DgOxp-mMZRJ 2.0–2.6 s
hər söz ayrıca y ofsetdən düşür, rəng açıqdan tündə, stagger ~4 kadr.

### Sıçrayan hərflər (dönməli)
Status: müşahidə · Mənbə: DgVaAgkMQIT 5.6–6.0 s
hər hərf aşağıdan spring + ±15° dönmə, stagger 2–3 kadr, sonra düzəlir.

### Obyektlərin qovluğa yığılması
Status: müşahidə · Mənbə: DgiIKLBKxeh 4.0–4.6 s
etiketli kartlar orbit edir, sonra bir-bir qovluğa düşür (ease-in, miqyas 1→0.6), qovluqda parıltı.

### Lent (tape) və yol çəkən ox
Status: müşahidə · Mənbə: DdY6Hg3pz-r 2.0–4.4
əyri path trim ilə çəkilən ox; diaqonal təhlükə lenti üzərində sürüşən təkrar mətn.

### Kəsik-kollaj yığılması
Status: müşahidə · Mənbə: DdY6Hg3pz-r 11.3–13
alpha-kəsik obyektlər bir-bir pop, fərqli dərinlik, kamera yavaş dolly-out.

### Təqvim vərəqi sayğacı
Status: müşahidə · Mənbə: DeZ4uvdTtn3 5.4–6.9
vərəq yığını, üst vərəq fırlanıb uçur, rəqəm artır.

### Kart silindri
Status: müşahidə · Mənbə: DhDd8zXzsQ0 0–0.8
8+ şaquli kart insanın ətrafında 3D silindr; arxa kartlar matte ilə insanın arxasında.

### Baxış sayğacı etiketləri
Status: müşahidə · Mənbə: DgyyT4SzbFp 3.1–4
tünd pill-lər yelpik kimi yığılır, rəqəm sayılır.

### Mavi halqa pulsu (vurğu)
Status: müşahidə · Mənbə: DgyyT4SzbFp 4.25, 11.25, 13.0
açar sözdən əvvəl qalın blur halqa böyüyüb sönür, 0.4 s.

### HUD annotasiyası
Status: müşahidə · Mənbə: DLpV3HboBs_ 23.5-28.8
obyektin üstündə nazik xətlər, xaç işarələri və bir qısa etiket; obyekt fırlansa da HUD ekranda sabit qalır.

### Fırlanan durğu işarəsi hərf saçır
Status: sınanıb · Mənbə: Dgeg4WKIAbH 0-3
nöqtə + çubuq ("!") əvvəl gəlir, çubuq nöqtə ətrafında fırlanıb hərfləri orbitə atır, hərflər qövslə sözə yığılır, işarə sözün ilk hərfi ("I") olur.
Resept: `scripts/recipes2.py` → `spin_spit()`.

### Rəng inversiyası zərbədə
Status: müşahidə · Mənbə: Dgeg4WKIAbH
iki rəngli palitrada fon və forma hər 0.5-1 s yer dəyişir; hərəkət davam edir.

### Partlayış → yığılma → partlayış loop-u
Status: müşahidə · Mənbə: DZKm22XKRju
İnqrediyent buludu mərkəzə yığılıb məhsula çevrilir, qapaq kadr kənarından gəlir, sonda yenidən dağılır; ilk və son kadr eynidir. 6-7 s.
