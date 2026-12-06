# SEO: vykonané zmeny a nasadenie

## Rozsah
Lokálne zmeny, nie nasadenie. Preferovaná doména: https://www.pejona.sk/ (zhodná s pôvodnými firemnými údajmi a návratovou URL formulára).

- Index a GDPR majú vlastné title/description, canonical a Open Graph metadáta.
- Šesť samostatných slovenských stránok služieb má vlastné title, description, canonical, Open Graph a Twitter metadáta; WebPage, Service a BreadcrumbList odkazujú na existujúce stabilné ID firmy. Každá obsahuje všetky dodané texty služby z Pejona_texty_podstranok.docx vrátane kvalifikácií rozsahu a bezpečnosti. Dokumentový obal (názov dokumentu, pokyn k štýlu a číslovanie kapitol) nie je obsah služby.
- Každá zo šiestich kariet na homepage odkazuje na príslušnú stránku. Pôvodná všeobecná šiesta CTA karta bola nahradená pravidelným upratovaním. Samostatné stránky obsahujú navigáciu, drobkovú navigáciu, obsah, súvisiace služby a kontakt na homepage formulár, telefón a e-mail.
- H1 pomenúva upratovanie v Žiline; opravený preload na prvý skutočne zobrazený hero obrázok.
- Existujúci LocalBusiness rozšírený o stabilné ID, URL, logo a prepojenie na WebSite/WebPage. LocalBusiness je podtyp Organization; duplicitnú organizáciu netreba.
- robots.txt odkazuje na sitemap.xml. Sitemap obsahuje presne osem kanonických stránok (homepage, GDPR a šesť služieb), nie fragmenty ani parametre. robots.txt povoľuje ich prehľadávanie; povolenie nie je zárukou indexácie.
- llms.txt je doplnkový opis, nie riešenie Google indexácie.
- Bez pridávania analytics, cookies, vymyslených recenzií, otváracích hodín alebo cien.

## Živý web pri kontrole
https://www.pejona.sk/, https://pejona.sk/ a https://www.pejona.sk/index.html vracali 200 bez zjednotenia hosta/cesty. HTTP bez www sa presmerovalo na HTTPS bez www. Pri novej kontrole 6. 12. 2026 robots.txt a sitemap.xml už vracajú 200; živá sitemap zatiaľ obsahuje iba homepage a GDPR. Náhodná neexistujúca cesta správne vracala 404. Homepage obsahovala title, description a LocalBusiness; nebol zistený zákaz indexovania v jej HTML ani X-Robots-Tag odpovedi. Toto nie je dôkaz zaradenia do Google indexu.

## Nasadenie
1. Nahrať všetkých osem koreňových HTML stránok, styles.css, script.js, robots.txt, sitemap.xml, llms.txt a všetky používané assets. Súčasťou balíka je šesť vytvorených a vizuálne overených tematických ilustrácií 1200 × 900: assets/services/{tepovanie,trafostanice,po-stavbe,eventy,vypratavanie,pravidelne}.webp. Ide o originálne vektorové ilustrácie exportované do WebP, nie fotografie realizácií. Zdrojové SVG a pôvod sú v assets/services/README.md. Fotogenerátor v tejto relácii nebol dostupný.
2. U poskytovateľa ProfiWeb nastaviť trvalé presmerovanie non-www → https://www.pejona.sk/ so zachovaním cesty a query a /index.html → /. Canonical je signál, nie presmerovanie. Nepridávali sme naslepo .htaccess: HTTPS ukončuje proxy a existujúcu konfiguráciu hostingu nemáme.
3. Overiť cez HTTP: canonical URL 200, aliasy 301/308 na canonical, robots a sitemap 200 so správnym obsahom a neexistujúca cesta 404. Overiť bez slučiek aj http://www.pejona.sk/ a URL s parametrami.
4. V Google Search Console overiť vlastníctvo domény (DNS token musí pochádzať zo skutočného účtu), odoslať https://www.pejona.sk/sitemap.xml a skontrolovať homepage cez URL Inspection / Live test. Pozrieť konkrétny dôvod neindexácie, Google-selected canonical, posledný crawl a prípadné manuálne zásahy; potom požiadať o indexovanie. Neodosielať bezhlavo všetky aliasy.
5. Pre lokálne vyhľadávanie overiť Google Business Profile, správnu kategóriu, obsluhované územie, zhodné kontakty, reálne fotografie a skutočné recenzie. Neoznačovať sídlo ako verejnú prevádzku, pokiaľ zákazníkov neprijíma.
6. Šesť stránok služieb je pripravených lokálne podľa dodaných textov; pred publikovaním nechať prevádzkovateľa potvrdiť aktuálny rozsah služieb a ilustrácie. Negenerovať zameniteľné mestské doorway stránky. FAQ doplniť iba s reálnymi odpoveďami viditeľnými návštevníkom; nie ako povinný SEO checkbox.

## Dôležitý existujúci nesúlad mimo SEO
Na žiadosť prevádzkovateľa boli doplnené informácie o aktívnom FormSubmit do GDPR a priamo k formuláru. Pôvodné tvrdenie o neexistencii formulára bolo odstránené. Spôsob odosielania zostal zachovaný. Zmluvné zabezpečenie, identita dodávateľa, retencia a prípadné prenosy sa musia ešte overiť; pozri GDPR-IMPLEMENTATION.md. Úprava textu sama nepotvrdzuje úplný súlad služby s GDPR.

## Overenie
Spustiť `python -m unittest discover -s tests -v` a `git diff --check`. Testy overujú metadáta, lokálne existujúci OG obrázok, kanonické URL, XML sitemap, priechodnosť robots a prepojené JSON-LD. Finálne lokálne overenie: 7 testov prešlo bez výnimiek; node --check script.js a git diff --check prešli. Nezávislé porovnanie s DOCX potvrdilo všetkých 105 obsahových odsekov. Homepage a šesť služieb boli skontrolované v prehliadači pri 390 a 1440 px bez horizontálneho pretečenia; mobilné menu a Escape fungujú. Všetky obrázky na šiestich službách sa načítali; každý WebP má 1200 × 900. Po nasadení zopakovať HTTP a produkčné overenie. Aktuálne automatické testy kontrolujú všetky koreňové HTML odkazy, assets a fragmenty, úplnosť dodaného textu, šesť metadátových sád a JSON-LD grafy. Test zlyhá pri chýbajúcom obrázku; dočasná výnimka pre nedodané obrázky bola odstránená. Odoslanie formulára do reálnej schránky ani jeho aktivácia u FormSubmit sa pri tejto kontrole netestovali. Indexovanie ani rozšírené výsledky nemožno garantovať. Toto nenahrádza produkčné testy presmerovaní, Rich Results Test ani Search Console.

## Referencie
- Google: technické podmienky indexácie — https://developers.google.com/search/docs/essentials/technical
- Google: sitemap — https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- Google: AI features, bez požiadavky na špeciálne AI súbory — https://developers.google.com/search/docs/appearance/ai-features
- Google: lokálne poradie — https://support.google.com/business/answer/7091
