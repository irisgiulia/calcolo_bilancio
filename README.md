# calcolo_bilancio
app per il calcolo del bilancio annuale e mensile
#
## feat: Complete redesign of annual budget with independent calculations

🎯 **Major Changes:**
- Redesigned annual budget with 2-column layout (compact inputs left, table right)
- Made annual budget completely independent from monthly budget
- Unified table showing all budget items with clear entry/expense indicators
- Added automatic calculation when adding items
- Removed dependency on monthly salary for annual calculations

✨ **UI/UX Improvements:**
- Compact input forms with smaller fields and better organization
- Moved amount field to left, description to right for better workflow
- Added ÷2 buttons only for expenses (shared costs)
- Made category optional with auto-generated defaults
- Removed redundant action buttons section
- Enhanced table visibility with optimized column widths

🧮 **Calculation Enhancements:**
- Independent annual budget calculation based only on annual inputs
- Real-time updates when adding entries
- Clear surplus/deficit indicators with color coding
- Monthly equivalent breakdown for better planning
- Smart validation requiring at least one data entry

📊 **Data Management:**
- Unified table with color-coded rows (green=income, red=expenses)
- Clear frequency indicators (monthly/annual)
- Simplified element removal from unified interface
- Auto-sync between input forms and display table

🎨 **Visual Polish:**
- Professional 2-column layout similar to accounting software
- Prominent calculate button with clear results display
- Compact legend and improved spacing
- Responsive design with proper column weights

---
### Azioni svolte in questa repo:
- Aggiunto il file `bilancio_spese.py` con tutta la logica e la GUI
- Installate automaticamente le dipendenze `pandas` e `matplotlib`
- Aggiornato il README con istruzioni per installazione e avvio
# Gestione Bilancio Spese

Questa applicazione permette di gestire il bilancio mensile e annuale tramite una GUI interattiva.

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

---
Autore: Giulia
