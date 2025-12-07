# Meme Generator

Preprost Flask "Meme Generator", dockerizirana aplikacija za predmet **Razvoj programske opreme**.

Aplikacija omogoča nalaganje slike, vnos zgornjega in spodnjega besedila in generiranje mema v klasičnem formatu z belim pasom in črnim besedilom.

---

## Funkcionalnosti

- Nalaganje slike preko HTML obrazca
- Vnos zgornjega in spodnjega teksta
- Generiranje nove slike z bele pasove nad in pod sliko
- Prikaz generiranega mema v brskalniku

---

## Tehnologije

- Python
- Flask
- Pillow
- Docker

---

## Zagon lokalno (brez Dockerja)

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py

## Zagon z dockerjem

docker build -t meme-generator .
docker run -p 5000:5000 meme-generator

