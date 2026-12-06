# Pejona — správa a odovzdanie webu

Statický slovenský web upratovacích služieb pre **https://www.pejona.sk/**.
HTML súbory sú priamo zdroj aj výstup na hosting. Žiadny framework, databáza,
build ani npm balíky nie sú potrebné na prevádzku.

## Začni tu

```bash
# Z koreňa repozitára; vyžaduje Python 3.
python -m http.server 8080 --bind 127.0.0.1
```

Otvoriť http://127.0.0.1:8080/. Server ukončiť Ctrl+C. Kontaktný formulár
používa skutočný externý FormSubmit aj pri lokálnom otvorení — skúšobné
odoslanie preto môže poslať reálny e-mail. Na kontrolu vzhľadu nič neodosielať.

## Mapa projektu

| Súbor / priečinok | Úloha |
| --- | --- |
| `index.html` | Homepage, karty služieb, lokality a jediný kontaktný formulár |
| `tepovanie-kobercov-vo-firmach.html` | Tepovanie firemných kobercov |
| `cistenie-trafostanic-a-vn-rozvodni.html` | Technické priestory vrátane bezpečnostných podmienok |
| `upratovanie-po-stavbe-a-rekonstrukcii.html` | Upratovanie po stavebných prácach |
| `upratovanie-po-akciach-a-eventoch.html` | Upratovanie po podujatiach |
| `vypratavanie-priestorov.html` | Vypratávanie |
| `pravidelne-upratovanie.html` | Pravidelné upratovanie |
| `gdpr.html` | Verejné zásady ochrany osobných údajov |
| `styles.css` | Zdieľané tokeny, komponenty, responzivita a štýly jednotlivých typov stránok |
| `script.js` | Mobilné menu, kontakt/FormSubmit a homepage slideshow |
| `robots.txt`, `sitemap.xml` | Prehľadávanie a zoznam kanonických stránok |
| `llms.txt` | Doplnkový prehľad firmy a služieb; nie náhrada SEO |
| `assets/` | Používané obrázky aj staršie varianty; nepoužívané súbory exportér nebalí |
| `assets/services/*.webp` | Verejné ilustrácie služieb, 1200 × 900 |
| `assets/services/*.svg` | Editovateľné zdroje týchto ilustrácií, nie fotografie realizácií |
| `assets/services/README.md` | Pôvod a spôsob exportu ilustrácií |
| `scripts/package-site.py` | Lokálny export verejného ZIP-u, nie súčasť webu |
| `SEO-NOTES.md` | Interný SEO/deployment checklist a historické overenie |
| `GDPR-IMPLEMENTATION.md` | Interné otvorené právne a prevádzkové otázky |

## Bežné úpravy

### Text alebo obrázok služby

1. Upraviť príslušné HTML: H1, úvod, obsahové sekcie a prípadne zoznam obsahu.
2. Pri zmene názvu/popisu zosúladiť `<title>`, description, Open Graph,
   Twitter a JSON-LD. Canonical musí zostať verejnou adresou tejto stránky.
3. Upraviť zodpovedajúcu kartu na homepage a podľa potreby súvisiace odkazy.
4. Obrázok upraviť v zdrojovom SVG, exportovať WebP 1200 × 900; zachovať
   zhodné rozmery v HTML a OG metadátach. Ilustrácie neoznačovať ako fotografie.
5. Novú stránku pridať do homepage, súvisiacich služieb, `sitemap.xml` a
   `llms.txt`. Existujúce URL nemeníme bez trvalých presmerovaní na hostingu.

### Kontakty, navigácia a firemné údaje

Hlavička a pätička sú úmyselne priamo v HTML, nie načítavané JavaScriptom.
Nie sú generované zo spoločnej šablóny. Zmenu preto urobiť vo všetkých
marketingových HTML stránkach a skontrolovať aj `gdpr.html`, `llms.txt`,
homepage JSON-LD a formulár. Telefón sa nachádza ako viditeľný text, `tel:`
odkaz aj v štruktúrovaných dátach. E-mail je navyše cieľom FormSubmit.

### Štýly a správanie

- Vizuálne hodnoty začínať meniť v CSS tokenoch `:root`.
- Používať existujúce `.container`, `.btn`, `.text-link` a `.icon`.
- Nové smerové ikony písať ako inline SVG podľa existujúcej hlavičky;
  nepridávať ďalšiu ikonovú knižnicu. Existujúce znakové šípky ostávajú.
- Zachovať klávesnicový focus, mobilné menu a `prefers-reduced-motion`.
- `script.js` je spoločný: úprava jednej funkcie nesmie predpokladať,
  že jej HTML prvky existujú na každej stránke.

## Formátovanie a kontrola

HTML/CSS/JS sú formátované Prettierom. Prettier je voliteľný vývojový nástroj,
nie závislosť hostingu. Ak je nainštalovaný:

```bash
prettier --write '*.html' styles.css script.js
prettier --check '*.html' styles.css script.js
node --check script.js

git diff --check
```

Testovací priečinok bol na žiadosť vlastníka odstránený. Staré výsledky v
SEO poznámkach sú historická evidencia, nie existujúca testovacia sada.
Pred každým odovzdaním manuálne overiť:

- homepage, všetky služby aj GDPR; obrázky a prechody z homepage,
- šírky približne 390 a 1440 px, menu, Escape a navigáciu klávesnicou,
- kontakt a návrat na formulár; reálne doručenie overovať len dohodnutým dopytom,
- canonical, description, JSON-LD, sitemap a dostupnosť robots,
- po nasadení HTTP stavové kódy, presmerovania a neexistujúcu cestu 404.

## Verejný balík na hosting

Z koreňa repozitára (Python 3.9+; bez externých balíkov):

```bash
python scripts/package-site.py --output "$HOME/Downloads/pejona-na-nasadenie.zip"
```

Exportér vytvorí ZIP s koreňovými HTML, CSS, JS, robots, sitemap, llms a
lokálnymi súbormi odkazovanými v HTML/metadátach/JSON-LD a CSS. Pri chýbajúcej
podporovanej lokálnej závislosti skončí chybou. Nezverejňuje web, neprihlasuje
sa na hosting a neoveruje odoslanie formulára. Výstup musí byť mimo repozitára.
Pri zavedení importov JS/CSS alebo `srcset` treba exportér najprv rozšíriť;
súčasný web tieto mechanizmy nepoužíva.

**Na hosting nahrať obsah verejného ZIP-u, nie celý repozitár.**
README, interné Markdown dokumenty, skripty, zdrojové SVG ilustrácií ani
staré nepoužívané varianty obrázkov do verejného ZIP-u nepatria.
Exportér existujúce interné súbory na hostingu nevymaže: ak tam boli predtým
nahraté, odstrániť ich samostatne po overení ich umiestnenia.

Pred prepísaním hostingu urobiť zálohu. Koreň ZIP-u má obsahovať `index.html`,
nie ďalší nadradený priečinok. Nastavenia HTTPS a trvalých presmerovaní patria
hostingu, nie tomuto exportéru. Podrobnosti: `SEO-NOTES.md`.

## Interné odovzdanie vývojárovi

Odovzdať celý repozitár bez `.git` podľa potreby alebo prístup k repozitáru;
README, interné poznámky, exportér a zdrojové ilustrácie zachovať. Prístupové
údaje k hostingu, schránke a Search Console odovzdávať bezpečne mimo Git-u.

Otvorené body: produkčné presmerovania, Search Console, reálne doručenie
FormSubmit a právne/prevádzkové otázky v `GDPR-IMPLEMENTATION.md`.
Tieto veci nemožno vyhlásiť za vyriešené iba kontrolou zdrojového kódu.
