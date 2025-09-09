
# Gestione Bilancio Spese

Applicazione Python per la gestione del bilancio mensile e annuale tramite una GUI interattiva.

---
## Novità principali

🎯 **Major Changes:**
- Redesign annuale con layout a 2 colonne (input compatti a sinistra, tabella a destra)
- Bilancio annuale indipendente dal mensile
- Tabella unica con indicatori chiari e colori per entrate/uscite
- Calcolo automatico e validazioni smart
- Nessuna dipendenza dallo stipendio mensile per il bilancio annuale

✨ **UI/UX Improvements:**
- Input compatti e organizzati
- Campi importo a sinistra, descrizione a destra
- Pulsanti ÷2 solo per spese condivise
- Categoria opzionale con default automatici
- Migliore visibilità della tabella

🧮 **Calculation Enhancements:**
- Calcolo annuale indipendente
- Aggiornamento in tempo reale
- Indicatori surplus/deficit colorati
- Breakdown mensile equivalente
- Validazione smart

📊 **Data Management:**
- Tabella unica colorata (verde=entrate, rosso=uscite)
- Indicatori frequenza (mensile/annuale)
- Rimozione semplificata
- Sincronizzazione automatica input-tabella

🎨 **Visual Polish:**
- Layout professionale a 2 colonne
- Pulsante calcolo prominente
- Legenda compatta
- Design responsivo

---
## Azioni svolte in questa repo
- Aggiunto il file `bilancio_spese.py` con tutta la logica e la GUI
- Installate automaticamente le dipendenze `pandas` e `matplotlib`
- Aggiornato il README con istruzioni per installazione, avvio e creazione eseguibile

---

## Requisiti

- Python 3.7 o superiore
- Le seguenti librerie Python:
  - pandas
  - matplotlib
  - tkinter (incluso in Python standard su Windows)

## Installazione dipendenze

Apri il terminale nella cartella del progetto e lancia:

```
pip install pandas matplotlib
```

## Avvio dell'applicazione

Sempre dal terminale, esegui:

```
python bilancio_spese.py
```

## Funzionalità principali

- Gestione spese mensili e annuali
- Calcolo automatico del bilancio
- Esportazione in Excel
- Visualizzazione grafici


## Creazione dell'eseguibile standalone (Windows)

Per creare un file eseguibile (.exe) che funziona anche su PC senza Python installato:

1. Installa PyInstaller (solo la prima volta):
	```
	pip install pyinstaller
	```
2. Apri il terminale nella cartella PRINCIPALE del progetto (dove si trova `bilancio_spese.py`) e lancia:
	```
	python -m PyInstaller --onefile bilancio_spese.py
	```
	(Se hai problemi di permessi o path lunghi, sposta la cartella in C:\progetti e riprova)

3. Al termine, troverai l'eseguibile in `dist/bilancio_spese.exe`.

4. Per avviare il programma:
	- Apri il terminale nella cartella `dist`
	- Esegui:
	  ```
	  bilancio_spese.exe
	  ```

**Nota:** Se l'eseguibile non viene creato, controlla eventuali errori nel terminale e assicurati che tutte le dipendenze siano installate.

---
Autore: Giulia

## Requisiti

- Python 3.7 o superiore
- Le seguenti librerie Python:
	- pandas
	- matplotlib
	- tkinter (incluso in Python standard su Windows)

## Installazione dipendenze

Apri il terminale nella cartella del progetto e lancia:

```
pip install pandas matplotlib
```

## Avvio dell'applicazione

Sempre dal terminale, esegui:

```
python bilancio_spese.py
```

## Funzionalità principali

- Gestione spese mensili e annuali
- Calcolo automatico del bilancio
- Esportazione in Excel
- Visualizzazione grafici

## Creazione dell'eseguibile standalone (Windows)

Per creare un file eseguibile (.exe) che funziona anche su PC senza Python installato:

1. Installa PyInstaller (solo la prima volta):
	```
	pip install pyinstaller
	```
2. Dalla cartella del progetto, lancia il comando:
	```
	pyinstaller --onefile bilancio_spese.py
	```
	(Se hai problemi di permessi o path lunghi, sposta la cartella in C:\progetti e riprova)

3. Al termine, troverai l'eseguibile in `dist/bilancio_spese.exe`.

4. Per avviare il programma:
	- Apri il terminale nella cartella `dist`
	- Esegui:
	  ```
	  bilancio_spese.exe
	  ```

**Nota:** Se l'eseguibile non viene creato, controlla eventuali errori nel terminale e assicurati che tutte le dipendenze siano installate.

---
Autore: Giulia
