# Predaja projekta: sajt Ognjena Radakovića

Stanje na dan 19. 11. 2026. Novi vlasnik: Ognjen. Od sada ga on objavljuje i održava.

## Šta sajt radi
Jedna stranica na tri jezika (engleski, norveški, srpski). Norveškim firmama nudi pregled onoga što redovno kupuju, uz honorar koji se plaća samo iz uštede. Manji deo stranice nudi Ognjena kao prodavca na norveškom za druge firme.

Postoji samo jedna stranica, `index.html`, sa ovim delovima:

| Deo | Adresa | Šta je tu |
|---|---|---|
| Početak | `#top` | Naslov, glavno dugme i primer poređenja cena (izmišljene cifre, tako i piše) |
| Dogovor | `#deal` | Tri stvari koje kupac dobija: ništa unapred, sam odlučuje, plaća iz uštede |
| Kako funkcioniše | `#how` | Četiri koraka |
| Pitanja | `#questions` | Šest pitanja i odgovora |
| O meni | `#about` | Fotografija, priča, tri razloga za poverenje, put kroz godine |
| Prodaja u Norveškoj | `#sales` | Ponuda firmama koje žele prodavca na norveškom |
| Kontakt | `#contact` | Telefoni, LinkedIn, jezici |

## Tehnologija i verzije
- Čist HTML, CSS i JavaScript u jednom fajlu. **Nema frameworka, nema Node-a, nema `package.json`, nema biblioteka.**
- Fontovi Newsreader, IBM Plex Sans i IBM Plex Mono učitavaju se sa Google Fonts.
- `check.py` je provera pre objave. Treba joj samo Python 3 (probano na 3.12), bez dodatnih paketa. Sajt radi i bez nje.

## Komande
| Šta | Komanda |
|---|---|
| Install | nema |
| Dev | dupli klik na `index.html`, ili `python3 -m http.server 8000` pa http://localhost:8000 |
| Build | nema |
| Output folder | root repozitorijuma (fajlovi se objavljuju takvi kakvi jesu) |
| Provera pre objave | `python3 check.py` |

Jedan jezik se gleda dodavanjem `?lang=no`, `?lang=sr` ili `?lang=en` na adresu.

## Podešavanja za Vercel
| Polje | Vrednost |
|---|---|
| Framework Preset | **Other** |
| Root Directory | `./` |
| Build Command | prazno (uključi Override i ostavi prazno) |
| Output Directory | prazno (podrazumevano; Vercel služi root) |
| Install Command | prazno (uključi Override i ostavi prazno) |
| Environment Variables | nijedna |
| Node.js verzija | nebitna, ništa se ne pokreće |

Fajl `.vercelignore` drži `README.md`, `HANDOFF.md`, `check.py` i `.env.example` van objavljenog sajta.

Kako do svog projekta:
1. Na GitHubu otvori https://github.com/Cicaca1/ognjen-radakovic i klikni **Fork** (ili skini ZIP i napravi svoj repo).
2. U Vercelu: **Add New → Project**, izaberi svoj repo i unesi podešavanja iz tabele.
3. Ili u postojećem projektu (ognjen-radakovic.vercel.app) zameni stare fajlove sa `index.html` i `ognjen.jpg`.

Objava na Vercelu **nije isprobana** pri predaji, jer je Vercel nalog tvoj. Isprobano je da sajt radi iz sveže skinutog repoa, lokalno i na GitHub Pages.

## Spoljni servisi
| Vrsta | Stanje | Šta ti treba |
|---|---|---|
| Baza, auth, plaćanje | nema | ništa |
| Email, kontakt forma | nema. Kontakt su telefonski linkovi i LinkedIn | ništa |
| Analitika, CMS | nema | ništa |
| Slike / storage | nema. Jedina slika je `ognjen.jpg` u repou | ništa |
| Fontovi | Google Fonts, bez naloga | ništa |
| GitHub repo | `Cicaca1/ognjen-radakovic`, na nalogu onoga ko ti je sajt napravio | forkuj ga na svoj nalog, ili mu javi svoje GitHub ime pa će ti preneti repo |
| Pregled na GitHub Pages | https://cicaca1.github.io/ognjen-radakovic/ , na istom nalogu, privremeno | ništa. Gasi se kad sajt bude na tvom hostingu |
| Vercel | tvoj nalog, tamo je sadašnji sajt | ništa novo |

## Tajne i environment varijable
**Nema nijedne.** Pregledan je ceo kod i cela git istorija: nema API ključeva, lozinki ni tokena, pa nema šta da se rotira ni šalje privatno. Telefoni i LinkedIn na stranici su javni kontakt podaci. `.env.example` postoji samo da kaže da varijabli nema i gde bi išle.

## Domen i DNS
Sopstvenog domena nema.
- Sadašnji sajt: https://ognjen-radakovic.vercel.app/ (Vercel poddomen na tvom nalogu).
- Pregled nove verzije: https://cicaca1.github.io/ognjen-radakovic/ (privremeno).
- Ako kupiš domen: Vercel → Project → Settings → Domains, pa DNS zapise koje ti Vercel tamo ispiše.

## Struktura foldera
| Fajl | Čemu služi |
|---|---|
| `index.html` | Ceo sajt: sadržaj, stil i skripta |
| `ognjen.jpg` | Fotografija (870 × 1087, odnos 4:5) |
| `check.py` | Provera pre objave |
| `README.md`, `HANDOFF.md` | Uputstva |
| `.env.example`, `.gitignore`, `.vercelignore` | Podešavanja opisana gore |
| `.nojekyll` | Treba samo za GitHub Pages pregled. Na Vercelu ne smeta |

Gde se šta menja, sve u `index.html`:
- **Tekst.** Engleski je napisan direktno u HTML-u. Norveški i srpski su u listi `T` u skripti na dnu fajla. Svaki tekst ima ključ (`data-i18n="..."`). Kad menjaš ili dodaješ tekst, uradi to u sva tri jezika pod istim ključem. `check.py` javlja ako neki prevod fali.
- **Naslov kartice i opis za Google.** `<title>` i `<meta name="description">` na vrhu (engleski), i `title:` u listi `T` (norveški, srpski).
- **Boje.** Promenljive u `:root` na vrhu `<style>`: `--paper` (pozadina), `--ink` (tekst), `--pen` (plavi akcenat), `--mark` (žuti marker), `--rule` (linije).
- **Fontovi.** `<link>` ka Google Fonts u `<head>`, i `--serif`, `--sans`, `--mono` u `:root`.
- **Kontakt.** Telefoni su u delu `#contact`, na tri mesta: lista, dugme za poziv (`href="tel:..."`) i tekst dugmeta `cta_call` u sva tri jezika. `EMAIL` i `LINKEDIN` su na vrhu skripte. `EMAIL` je prazan po tvojoj želji; kad ga upišeš, red i dugme za email se sami pojave.
- **Fotografija.** Zameni `ognjen.jpg` drugim portretom (viši nego širi, 4:5). Ako fajla nema, stranica zatvori prazninu.
- **Primer poređenja cena.** `<aside class="sheet">`. Ako promeniš cifru, promeni i ostale da zbir ostane tačan, i iste brojeve na vrhu dela 2 u `check.py`.
- **Jezik pri otvaranju.** Na dnu skripte: prvo `?lang=`, zatim prethodni izbor posetioca, zatim jezik browsera (norveški ili srpski), inače engleski.

Sopstveni spisak reči koje ne smeju na sajt: napravi `check-private.txt` pored `check.py`, po jedan red u obliku `obrazac => razlog`. Ne stavljaj ga u javni repo ako su same reči poverljive.

## Poznati problemi i šta nije završeno
1. **Jedna linija skriva sajt od Google-a.** Na vrhu `index.html` je `<meta name="robots" content="noindex">`, jer je ovo pregled. Obriši je kad sajt postane pravi, inače te niko neće naći.
2. **Norveški i srpski tekst pisala je i proverila AI**, ne izvorni govornik. Pročitaj ih sam.
3. **Stranica obećava u tvoje ime:** pregled i ponuda su besplatni; nema obaveze; deo uštede se dogovara pre početka; posle prve godine se ne duguje ništa; ono što kupac pošalje koristi se samo da mu se nađe bolja ponuda; otvoren si za prodajni posao za druge firme. Izmeni sve što ne odgovara načinu na koji želiš da radiš. Proveri i da li tvoj poslodavac ima nešto protiv ove stranice.
4. **Namerno izostavljeno:** visina tvog dela uštede, imena firmi sa kojima radiš, rezultati i brojke kojih još nema.
5. **Nema emaila ni kontakt forme.** Glavno dugme kaže „Počnite od jedne fakture“, a faktura se trenutno može poslati samo porukom na telefon ili preko LinkedIna.
6. **Google i pregledi linkova vide engleski.** Norveški i srpski postoje samo u skripti, a opis stranice je samo na engleskom. Ako su norveški kupci najvažniji, norveški treba da bude tekst upisan u samu stranicu.
7. **Fontovi se učitavaju sa Google-a.** U Evropi na to postoje primedbe zbog privatnosti. Rešenje je da fontovi stoje uz sajt.
8. **Isprobano samo u Chrome-u,** na širini računara i telefona. Nije isprobano u Safariju i Firefoxu, ni sa čitačem ekrana.
9. **Fotografija** je tvoja LinkedIn slika bez „open to work“ prstena, sastavljena od pravih piksela. Lice je oštro, odeća pri dnu je mekša jer dolazi iz male originalne slike.
10. **Godina u dnu stranice** (2026) upisana je ručno.
11. **Nema pravog primera.** Primer poređenja je izmišljen. Prvi stvarni posao sa stvarnim brojkama vredeće više od svega ostalog na stranici.
