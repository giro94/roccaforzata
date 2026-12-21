# Roccaforzata

Giochino per telefono: cammina e guida per le vie di Roccaforzata (TA). WebGL puro, nessuna libreria.

- `index.html`: il gioco
- `map.json`: la mappa del paese, da OpenStreetMap
- `frasi.txt`: le battute dei passanti, modificabili a mano
- `aggiorna_mappa.py`: rigenera `map.json` con i dati più recenti

Strade, edifici e nomi delle vie vengono da OpenStreetMap. Se un edificio non ha l'altezza nei dati, il gioco la sceglie da solo; colori e finestre sono di fantasia, e il terreno è piatto.

Il castello è modellato a mano (funzione `castle`) da fotografie, dalla descrizione del Comune e dalla vista satellitare. Le altezze e la posizione della torre sono stimate.

Per provarlo in locale: `python3 -m http.server`, poi apri `http://localhost:8000`.

Dati mappa © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licenza ODbL.
