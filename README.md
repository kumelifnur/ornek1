# Ornek1 — Tedarik zinciri guvenligi

Bu depo sunum icin guvenli bir GitHub Actions demosudur. Gercek anahtar veya parola eklemeyin.

## Akis
1. Dependabot `npm` bagimliliklarini izler.
2. CodeQL Python kaynak kodunu analiz eder.
3. Trivy Docker imajinda HIGH/CRITICAL bulgu varsa PR kontrolunu basarisiz yapar.
4. `main` dalina push edilince GHCR imaji yayinlanir ve Cosign OIDC ile anahtarsiz imzalar.
5. Public depoda GitHub secret scanning desteklenen gizli bilgi kaliplarini tarar; gercek bir secret commit etmeyin.

## PR bloklama demosu
- Baslangicta Dockerfile guncel Alpine imajini kullanir ve Trivy kontrolu gecmelidir.
- Demo dalinda Dockerfile tabanini `alpine:3.12` yapin ve PR acin.
- Actions sekmesinde `Trivy image scan` kontrolunun bulgular nedeniyle basarisiz oldugunu ve PR birlestirmesinin durdugunu gosterin.
- Taban imajini yeniden guncel surume cevirip push edin; kontrol gectiginde PR birlestirilebilir.

## GitHub ayarlari
- Dependabot alerts ve secret scanning durumunu Security and quality bolumunden kontrol edin.
- `main` icin Ruleset'te `Trivy image scan` status check'ini zorunlu yapin.
- CodeQL workflow'u ilk calistiktan sonra gerekiyorsa `CodeQL` kontrolunu da zorunlu yapin.

Bu ornek egitim amaclidir; uretim depolarinda Actions surumlerini commit SHA ile sabitleyin ve imza dogrulamasini yayinlama/onay asamasina ekleyin.
