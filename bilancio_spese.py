import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class BilancioSpese:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestione Bilancio Spese")
        self.root.geometry("800x600")
        
        # Inizializzazione dati
        self.stipendio_mensile = 0.0
        self.spese = []
        self.bilancio_annuale = {
            'entrate_extra': [],  # Bonus, regali, etc.
            'spese_annuali': [],   # Assicurazione, vacanze, etc.
            'spese_fisse_mensili': [],  # Affitto, bollette, abbonamenti
            'entrate_mensili': []  # Altre entrate ricorrenti mensili
        }
        
        self.crea_interfaccia()
        
    def crea_interfaccia(self):
        # Notebook per le schede
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scheda Bilancio Mensile
        self.frame_mensile = ttk.Frame(notebook, padding="10")
        notebook.add(self.frame_mensile, text="Bilancio Mensile")
        
        # Scheda Bilancio Annuale
        self.frame_annuale = ttk.Frame(notebook, padding="10")
        notebook.add(self.frame_annuale, text="Bilancio Annuale")
        
        self.crea_interfaccia_mensile()
        self.crea_interfaccia_annuale()
        
        # Aggiorna la tabella unificata al primo avvio
        if hasattr(self, 'tree_bilancio_completo'):
            self.aggiorna_tabella_completa()
    
    # ...existing code...
    # The rest of the class is unchanged, as provided by the user
    # ...existing code...

if __name__ == "__main__":
    root = tk.Tk()
    app = BilancioSpese(root)
    root.mainloop()
