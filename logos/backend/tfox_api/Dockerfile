FROM python:3.12-slim
# usa un'immagine ufficiale Python 3.12 basata su una versione ridotta di Linux

WORKDIR /app
# WORKDIR definisce la directory di lavoro all'interno del container
# Quindi:
#   - /var/www/kerni/logos/backend/tfox_api è la directory sul nostro Ubuntu
#   - /app sarà la directory di lavoro dentro il container

COPY requirements.txt .
# Copia un file dal nostro progetto Ubuntu all'interno dell'immagine Docker.
# - Origine: requirements.txt nella directory di build.
# - Destinazione: . cioè /app, perché abbiamo impostato WORKDIR /app.

RUN pip install --no-cache-dir -r requirements.txt
# Cosa succede?
# 1. RUN esegue un comando durante la costruzione dell'immagine.
# 2. pip install installa i pacchetti Python.
# 3. -r requirements.txt legge il nostro elenco delle dipendenze.
# 4. --no-cache-dir evita di conservare la cache di pip nell'immagine.
# Quindi Docker installerà Flask, Gunicorn e psycopg2-binary nell'ambiente Python dell'immagine.

COPY . .
# Cosa significa?
# Ricordiamo che abbiamo impostato:
# WORKDIR /app
#
# Quindi Docker copierà il contenuto del contesto di build dentro /app.
#
# Per esempio:
# Ubuntu (origine)        Container (destinazione)
# app.py                 /app/app.py
# routes.py              /app/routes.py
# client.py              /app/client.py
# requirements.txt       /app/requirements.txt
#
# Attenzione: COPY . . copia i file presenti nel contesto di build, non necessariamente tutta la directory Ubuntu.
#
# Per questo abbiamo scelto come contesto tfox_api/ e non tfox_api/docker/

CMD ["gunicorn", "--bind", "0.0.0.0:5999", "app:app"]
# CMD: definisce il comando predefinito eseguito quando parte il container.
# gunicorn: avvia il server WSGI.
# --bind: configura l'indirizzo e la porta.
# 0.0.0.0:5999: ascolta su tutte le interfacce IPv4 del container.
# app:app: importa app.py e recupera l'oggetto Flask app.