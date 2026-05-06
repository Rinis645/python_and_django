📇 Kontaktu pārvaldības sistēma

Mūsdienīga, responsīva tīmekļa lietotne, kas izstrādāta ar Django, lai pārvaldītu personīgos un profesionālos kontaktus. Projekts izmanto MongoDB datu glabāšanai un Bootstrap 5 tīram, lietotājam draudzīgam interfeisam.

🚀 Funkcijas
✅ Pilnas CRUD darbības (Izveidot, Lasīt, Atjaunināt, Dzēst)
🔍 Meklēšana un filtrēšana pēc vārda vai e-pasta
📱 Pilnībā responsīvs dizains ar Bootstrap 5
🎨 Tīrs dizains ar Font Awesome 6 ikonām
🔐 Droša vides mainīgo izmantošana
🍃 MongoDB integrācija ar Djongo
🛠️ Tehnoloģiju kaudze
Backend: Django (Python)
Datu bāze: MongoDB (izmantojot Djongo)
Frontend: Bootstrap 5 (CDN)
Ikonas: Font Awesome 6
Vides pārvaldība: python-dotenv
📋 Prasības

Pārliecinies, ka tev ir uzstādīts:

Python 3.12+
MongoDB (lokāli vai MongoDB Atlas)
Git
⚙️ Instalācija un uzstādīšana
1. Klonē repozitoriju
git clone <repository-url>
cd python
2. Izveido virtuālo vidi
python -m venv venv

Aktivizē to:
Linux / macOS
source venv/bin/activate

Windows
venv\Scripts\activate

3. Instalē atkarības
pip install django djongo python-dotenv
4. Uzstādi vides mainīgos

Nokopē piemēra failu:

cp .env.example .env

Rediģē .env:

SECRET_KEY=tava_slepena_atslega
DEBUG=True
MONGODB_URI=tavs_mongodb_savienojums
5. Palaid migrācijas
python myproject/manage.py migrate
6. Palaid izstrādes serveri
python myproject/manage.py runserver

Atver pārlūkā:

http://127.0.0.1:8000/
📂 Projekta struktūra
myproject/
│── myproject/        # Django projekta iestatījumi
│── contacts/         # Galvenā lietotne (modeļi, skati, loģika)
│── templates/        # HTML veidnes
│── static/           # CSS, JS, resursi (ja pievienoti)
│── manage.py
│── .env              # Vides mainīgie (netiek pievienoti repozitorijam)
│── .env.example      # Vides mainīgo piemērs

🔍 Lietotnes maršruti
Funkcija	URL	Apraksts
Sākumlapa	/	Parāda visus kontaktus
Pievienot	/add/	Izveidot jaunu kontaktu
Rediģēt	/edit/<id>/	Atjaunināt kontaktu
Dzēst	/delete/<id>/	Dzēst kontaktu
Meklēšana	/search/	Meklēt kontaktus

🧪 Testu palaišana
python myproject/manage.py test

🔒 Drošība
Sensitīvie dati tiek glabāti .env failā
.gitignore izslēdz slepenos datus un virtuālās vides
Produkcijā DEBUG jābūt iestatītam uz False