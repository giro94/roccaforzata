# Roccaforzata

Giochino per telefono: cammina e guida per le vie di Roccaforzata (TA). WebGL puro, nessuna libreria.

- `index.html`: il gioco
- `map.json`: la mappa del paese, da OpenStreetMap
- `rilievo.json`: le quote reali del terreno (10 m di passo in paese, 100 m intorno)
- `frasi.txt`: le battute dei passanti, modificabili a mano
- `aggiorna_mappa.py`: rigenera `map.json` con i dati più recenti

## Quanto è fedele

- **Dai dati:** strade, nomi, sagome degli edifici e quote del terreno.
- **Modellati a mano da fotografie:** castello, piazza, facciate attorno alla piazza e in Via Roma, chiesa con i campanili, casa di Via delle Magnolie 19. Misure e dettagli sono stimati.
- **Parco Madonna della Camera:** pini, vialetti, cancelli, recinzione, pizzeria con portico e tettoia, tavoli e lampioni da foto della strada e satellite; giochi, lato sud e interni sono stimati. La pizzica è un'invenzione.
- **Inventati ma verosimili:** le facciate di tutte le altre case.
- Attorno alla piazza il rilievo è stato ritoccato di circa un metro per ottenere la terrazza che si vede nelle foto.

Per aggiungere facciate reali: elenco `CUSTOM` in `index.html`.

Per provarlo in locale: `python3 -m http.server`, poi apri `http://localhost:8000`.

Dati mappa © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licenza ODbL.
Quote: [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) (Mapzen, AWS Open Data), che includono SRTM (USGS/NASA) ed EU-DEM, prodotto con finanziamento dell'Unione europea nell'ambito di Copernicus.

Musica: [Pizzica di Cosimino](https://archive.org/details/jamendo-282058), Piccola Orchestra Popolare Cantodinizio, licenza [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.it), riprodotta in streaming da Internet Archive.
