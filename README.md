# JobDash - Paneli Inteligjent për Kërkim Pune dhe Tregun e Punës

Një aplikacion ueb i plotë (full-stack) i ndërtuar me Python, Flask dhe SQLite që grumbullon njoftime pune në kohë reale, vizualizon trendet e tregut dhe ofron ndjekje të personalizuar të punëve për përdoruesit.

---

## 🚀 Si ta ekzekutoni projektin

1. Instaloni varësitë (dependencies):

```bash
pip install flask flask-login requests beautifulsoup4 pandas matplotlib werkzeug
```

2. Ekzekutoni aplikacionin:

```bash
python app.py
```

3. Hapni shfletuesin dhe vizitoni:

```
http://127.0.0.1:5000/
```

---

## 🛠 Struktura e Projektit

- `app.py` – Aplikacioni kryesor Flask.
- `config.py` – Konfigurimet.
- `database.py` – Lidhja me SQLite.
- `models/` – Klasat e orientuara nga objektet (`User`, `Job`, `SavedJob`).
- `routes/` – Rrugët për Autentikimin, Panelin, Punët, Punët e Ruajtura, Profilin dhe API-n.
- `services/` – Shërbimet e gërryerjes së uebit (web scraper) dhe analizave.
- `templates/` – Shabolonet HTML.
- `static/` – Grafikët dhe asetet statike.

---

## ✅ Mbulimi i Kritereve të Vlerësimit

### Variablat (Variables)
Variablat përdoren në të gjithë projektin për të ruajtur të dhënat e përdoruesit, informacionin e punës, statistikat dhe gjendjen e aplikacionit.

### Ciklet (Loops)
Ciklet `for` në Jinja përdoren për shfaqjen e listave të punëve, punëve të ruajtura dhe historikut të kërkimit. Ciklet në Python përpunojnë përgjigjet nga API dhe të dhënat analitike.

### Kushtet (Conditionals)
Deklaratat kushtore validojnë kredencialet e hyrjes, filtrojnë punët, shfaqin gjendjet e ruajtura dhe kontrollojnë pamjen e shablloneve.

### Funksionet (Functions)
Projekti është i ndarë në funksione të ripërdorshme si ndihmësit e bazës së të dhënave, metodat e kërkimit dhe gjenerimi i analizave.

### Strukturat e të Dhënave (Data Structures)
Listat, fjalorët (dictionaries), setet dhe tufa (tuples) përdoren për ruajtjen dhe përpunimin efikas të të dhënave.

### Programimi i Orientuar nga Objektet (OOP)
Aplikacioni përdor klasa si `User`, `Job`, `SavedJob` dhe `AnalyticsService`.

### Trajtimi i Gabimeve (Error Handling)
Trajtimi i përjashtimeve (exceptions) është zbatuar rreth kërkesave API dhe veprimeve me bazën e të dhënave për të parandaluar mbylljen e papritur të programit.

### Manipulimi i të Dhënave dhe Vizualizimi
Pandas përpunon të dhënat e punës, ndërsa Matplotlib gjeneron:
- Punët sipas Kategorisë
- Shpërndarja e Llojeve të Punës
- Kronologjia e Aktivitetit të Gërryerjes (Scraping)

### Zhvillimi i API-ve
Pikat fundore (endpoints) REST API kthejnë të dhëna në formatin JSON përmes Flask.

### Gërryerja e Uebit (Web Scraping)
Aplikacioni merr njoftime pune live përmes një API të jashtme dhe i ruan ato në SQLite.

### Menaxhimi i Bazës së të Dhënave
SQLite ruan përdoruesit, punët, punët e ruajtura dhe historikun e kërkimit duke përdorur tabela relacionale.

### Autentikimi dhe Autorizimi
Përdoruesit regjistrohen dhe hyjnë në mënyrë të sigurt duke përdorur Flask-Login dhe fjalëkalime të enkriptuara.

### Ndërfaqja e Përdoruesit dhe Funksionaliteti
Karakteristikat përfshijnë:
- Ndërfaqe Bootstrap adaptive (responsive)
- Mundësia për të ndryshuar temën (Dark/Light mode)
- Karta dhe tranzicione me animacion
- Spinner ngarkimi gjatë scraping
- Historiku i kërkimit dhe filtrimi
- Ruajtja/Heqja e punëve

---

## 📋 Navigimi

1. Regjistroni një llogari të re.
2. Identifikohuni (Log in).
3. Përdorni Panelin (Dashboard) për të parë analizat.
4. Klikoni **Scrape New Jobs** për të importuar njoftime të reja.
5. Kërkoni dhe filtroni punët te "Browse Jobs".
6. Ruani punët që ju interesojnë.
7. Menaxhoni punët e ruajtura.

---

## 💻 Teknologjitë e Përdorura

- Python
- Flask
- SQLite
- Pandas
- Matplotlib
- Bootstrap 5
- JavaScript
- Jinja2

---

## 👨‍💻 Autori

Zhvilluar si projekt kursit për Zhvillimin e Uebit me Python, duke demonstruar punën me Flask, bazat e të dhënave, API-të, analizat e të dhënave dhe programimin e orientuar nga objektet.
