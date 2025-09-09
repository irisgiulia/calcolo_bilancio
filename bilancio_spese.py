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
        
    def crea_interfaccia_mensile(self):
        main_frame = self.frame_mensile
        
        # Configurazione grid con più spazio
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(5, weight=1)  # Fai espandere la tabella
        
        # Sezione Stipendio con design migliorato
        stipendio_frame = ttk.LabelFrame(main_frame, text="💰 STIPENDIO MENSILE", padding="20")
        stipendio_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        stipendio_frame.columnconfigure(1, weight=1)
        
        ttk.Label(stipendio_frame, text="Stipendio (€):", font=('Arial', 11, 'bold')).grid(row=0, column=0, sticky=tk.W, padx=(0, 15))
        self.entry_stipendio = ttk.Entry(stipendio_frame, width=25, font=('Arial', 12))
        self.entry_stipendio.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 15))
        self.entry_stipendio.bind('<KeyRelease>', self.aggiorna_stipendio_automatico)
        self.label_stipendio_status = ttk.Label(stipendio_frame, text="", foreground="green", font=('Arial', 11, 'bold'))
        self.label_stipendio_status.grid(row=0, column=2, padx=(10, 0))
        
        # Sezione Spese con design migliorato
        spese_frame = ttk.LabelFrame(main_frame, text="🛒 GESTIONE SPESE", padding="20")
        spese_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        spese_frame.columnconfigure(1, weight=1)
        
        # Prima riga - Importo e controlli principali
        ttk.Label(spese_frame, text="Importo (€):", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, padx=(0, 10), pady=(0, 8))
        
        # Frame per importo e pulsanti principali
        importo_frame = ttk.Frame(spese_frame)
        importo_frame.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 20), pady=(0, 8))
        importo_frame.columnconfigure(0, weight=1)
        
        self.entry_importo = ttk.Entry(importo_frame, width=20, font=('Arial', 12))
        self.entry_importo.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        self.entry_importo.bind('<Return>', lambda event: self.aggiungi_spesa())
        
        ttk.Button(importo_frame, text="÷2", command=self.dividi_per_due, width=4).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(importo_frame, text="➕ Aggiungi", command=self.aggiungi_spesa).grid(row=0, column=2)
        
        # Seconda riga - Categoria opzionale
        ttk.Label(spese_frame, text="Categoria (opzionale):", font=('Arial', 10)).grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(8, 0))
        self.combo_categoria = ttk.Combobox(spese_frame, values=["Affitto", "Spesa", "Trasporti", "Svago", "Bollette", "Altro"], width=25, font=('Arial', 11))
        self.combo_categoria.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 20), pady=(8, 0))
        self.combo_categoria.bind('<Return>', self.aggiungi_categoria_custom)
        
        # Istruzioni
        ttk.Label(spese_frame, text="💡 L'importo è obbligatorio, la categoria è opzionale. Puoi creare categorie personalizzate.", 
                 font=('Arial', 9), foreground="gray").grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        
        # Tabella spese con design migliorato
        table_frame = ttk.LabelFrame(main_frame, text="📋 ELENCO SPESE", padding="15")
        table_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Frame per la tabella e scrollbar
        tree_frame = ttk.Frame(table_frame)
        tree_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        columns = ('Categoria', 'Importo')
        self.tree_spese = ttk.Treeview(tree_frame, columns=columns, show='headings', height=10)
        self.tree_spese.heading('Categoria', text='Categoria')
        self.tree_spese.heading('Importo', text='Importo (€)')
        self.tree_spese.column('Categoria', width=300, anchor='w')
        self.tree_spese.column('Importo', width=150, anchor='e')
        self.tree_spese.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar migliorata
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree_spese.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tree_spese.configure(yscrollcommand=scrollbar.set)
        
    def crea_interfaccia_annuale(self):
        main_frame = self.frame_annuale
        main_frame.columnconfigure(0, weight=0)  
        main_frame.columnconfigure(1, weight=1)  
        main_frame.rowconfigure(1, weight=1)     

        # Titolo
        ttk.Label(main_frame, text="RIEPILOGO BILANCIO ANNUALE", font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Frame principale diviso in due colonne
        left_frame = ttk.Frame(main_frame, padding="10")
        left_frame.grid(row=1, column=0, sticky=(tk.W, tk.N), padx=(0, 10))

        right_frame = ttk.Frame(main_frame, padding="10")
        right_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)

        # === SEZIONE SINISTRA - INPUT ===
        
        # Frame per entrate mensili fisse
        entrate_mens_frame = ttk.LabelFrame(left_frame, text="💰 Entrate Mensili", padding="8")
        entrate_mens_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        importo_entrata_frame = ttk.Frame(entrate_mens_frame)
        importo_entrata_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Label(importo_entrata_frame, text="€/mese:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_entrata_mens = ttk.Entry(importo_entrata_frame, width=8, font=('Arial', 9))
        self.entry_importo_entrata_mens.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_entrata_mens.bind('<Return>', lambda event: self.aggiungi_entrata_mensile())
        
        ttk.Button(importo_entrata_frame, text="÷2", command=lambda: self.dividi_per_due_annuale('entrata_mens'), width=3).grid(row=0, column=2)
        
        ttk.Label(entrate_mens_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_desc_entrata_mens = ttk.Entry(entrate_mens_frame, width=18, font=('Arial', 9))
        self.entry_desc_entrata_mens.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(entrate_mens_frame, text="+ Aggiungi", command=self.aggiungi_entrata_mensile, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))

        # Frame per spese fisse mensili - compatto
        spese_fisse_frame = ttk.LabelFrame(left_frame, text="🏠 Spese Fisse", padding="8")
        spese_fisse_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        importo_frame = ttk.Frame(spese_fisse_frame)
        importo_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Label(importo_frame, text="€/mese:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_spesa_fissa = ttk.Entry(importo_frame, width=8, font=('Arial', 9))
        self.entry_importo_spesa_fissa.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_spesa_fissa.bind('<Return>', lambda event: self.aggiungi_spesa_fissa())
        
        ttk.Button(importo_frame, text="÷2", command=lambda: self.dividi_per_due_annuale('spesa_fissa'), width=3).grid(row=0, column=2)
        
        ttk.Label(spese_fisse_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_desc_spesa_fissa = ttk.Entry(spese_fisse_frame, width=18, font=('Arial', 9))
        self.entry_desc_spesa_fissa.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(spese_fisse_frame, text="+ Aggiungi", command=self.aggiungi_spesa_fissa, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))
        
        # Frame per le entrate annuali - compatto
        entrate_frame = ttk.LabelFrame(left_frame, text="🎁 Entrate Extra", padding="8")
        entrate_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        ttk.Label(entrate_frame, text="€/anno:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_entrata = ttk.Entry(entrate_frame, width=12, font=('Arial', 9))
        self.entry_importo_entrata.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_entrata.bind('<Return>', lambda event: self.aggiungi_entrata_extra())
        
        ttk.Label(entrate_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_descrizione_entrata = ttk.Entry(entrate_frame, width=18, font=('Arial', 9))
        self.entry_descrizione_entrata.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(entrate_frame, text="+ Aggiungi", command=self.aggiungi_entrata_extra, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))
        
        # Frame per le spese annuali - compatto
        spese_ann_frame = ttk.LabelFrame(left_frame, text="📅 Spese Annuali", padding="8")
        spese_ann_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        importo_ann_frame = ttk.Frame(spese_ann_frame)
        importo_ann_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Label(importo_ann_frame, text="€/anno:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_spesa_ann = ttk.Entry(importo_ann_frame, width=8, font=('Arial', 9))
        self.entry_importo_spesa_ann.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_spesa_ann.bind('<Return>', lambda event: self.aggiungi_spesa_annuale())
        
        ttk.Button(importo_ann_frame, text="÷2", command=lambda: self.dividi_per_due_annuale('spesa_annuale'), width=3).grid(row=0, column=2)
        
        ttk.Label(spese_ann_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_descrizione_spesa_ann = ttk.Entry(spese_ann_frame, width=18, font=('Arial', 9))
        self.entry_descrizione_spesa_ann.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(spese_ann_frame, text="+ Aggiungi", command=self.aggiungi_spesa_annuale, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))

        # === SEZIONE DESTRA - TABELLA ===
        
        # Tabella unificata per visualizzare tutto il bilancio
        display_frame = ttk.LabelFrame(right_frame, text="📋 RIEPILOGO COMPLETO", padding="10")
        display_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        
        # Frame per la tabella e scrollbar
        tree_frame = ttk.Frame(display_frame)
        tree_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        # Tabella unificata
        columns = ('Tipo', 'Descrizione', 'Frequenza', 'Importo', 'Movimento')
        self.tree_bilancio_completo = ttk.Treeview(tree_frame, columns=columns, show='headings', height=25)
        
        # Configurazione delle intestazioni
        self.tree_bilancio_completo.heading('Tipo', text='Categoria')
        self.tree_bilancio_completo.heading('Descrizione', text='Descrizione')
        self.tree_bilancio_completo.heading('Frequenza', text='Frequenza')
        self.tree_bilancio_completo.heading('Importo', text='Importo (€)')
        self.tree_bilancio_completo.heading('Movimento', text='Tipo')
        
        # Configurazione delle colonne ottimizzate per il layout a due colonne
        self.tree_bilancio_completo.column('Tipo', width=120, anchor='w')
        self.tree_bilancio_completo.column('Descrizione', width=180, anchor='w')
        self.tree_bilancio_completo.column('Frequenza', width=80, anchor='center')
        self.tree_bilancio_completo.column('Importo', width=100, anchor='e')
        self.tree_bilancio_completo.column('Movimento', width=60, anchor='center')
        
        # Configurazione generale per migliorare la visibilità
        self.tree_bilancio_completo.configure(selectmode='extended')
        
        self.tree_bilancio_completo.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        
        # Scrollbar per la tabella unificata
        scrollbar_bilancio = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree_bilancio_completo.yview)
        scrollbar_bilancio.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tree_bilancio_completo.configure(yscrollcommand=scrollbar_bilancio.set)
        
        # Legenda compatta sotto la tabella
        legenda_frame = ttk.Frame(display_frame)
        legenda_frame.grid(row=1, column=0, pady=(10, 0), sticky=(tk.W, tk.E))
        
        ttk.Label(legenda_frame, text="✅ Entrata", foreground="green", font=('Arial', 9, 'bold')).pack(side=tk.LEFT, padx=(0, 15))
        ttk.Label(legenda_frame, text="❌ Uscita", foreground="red", font=('Arial', 9, 'bold')).pack(side=tk.LEFT, padx=(0, 15))
        ttk.Label(legenda_frame, text="📅 = €/mese", foreground="blue", font=('Arial', 9)).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Label(legenda_frame, text="📆 = €/anno", foreground="purple", font=('Arial', 9)).pack(side=tk.LEFT)

        # Sezioni risultati sotto la tabella con layout migliorato
        results_frame = ttk.Frame(right_frame)
        results_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        results_frame.columnconfigure(0, weight=1)

        # Pulsante di calcolo prominente e azioni tabella
        calc_button_frame = ttk.Frame(results_frame)
        calc_button_frame.grid(row=0, column=0, pady=(0, 10))
        btn_frame = ttk.Frame(calc_button_frame)
        btn_frame.pack(side=tk.TOP, pady=(0, 5))
        ttk.Button(btn_frame, text="❌ Elimina selezione", command=self.rimuovi_elemento_selezionato, width=20).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="🧹 Svuota tabella", command=self.clear_tabella_annuale, width=20).pack(side=tk.LEFT)
        ttk.Button(calc_button_frame, text="🧮 CALCOLA BILANCIO ANNUALE COMPLETO", 
                  command=self.calcola_bilancio_annuale, 
                  style='Accent.TButton',
                  width=40).pack(side=tk.TOP, pady=(5, 0))

        # Frame per risultati principali
        main_results_frame = ttk.LabelFrame(results_frame, text="💰 RISULTATI BILANCIO ANNUALE", padding="10")
        main_results_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        self.label_risultato_annuale = ttk.Label(main_results_frame, text="Clicca 'CALCOLA BILANCIO' per vedere i risultati", 
                                               font=('Arial', 10), justify=tk.LEFT, foreground="gray")
        self.label_risultato_annuale.pack(fill='x')

        # Sezione Riepilogo Mensile in formato compatto
        riepilogo_frame = ttk.LabelFrame(results_frame, text="📊 RIEPILOGO MENSILE EQUIVALENTE", padding="10")
        riepilogo_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))
        self.label_riepilogo_mensile = ttk.Label(riepilogo_frame, text="", font=('Arial', 9), justify=tk.LEFT)
        self.label_riepilogo_mensile.pack(fill='x')

        # Configurazione del ridimensionamento
        main_frame.rowconfigure(1, weight=1)
        # Frame per spese fisse mensili - compatto
        spese_fisse_frame = ttk.LabelFrame(left_frame, text="🏠 Spese Fisse", padding="8")
        spese_fisse_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        importo_frame = ttk.Frame(spese_fisse_frame)
        importo_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Label(importo_frame, text="€/mese:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_spesa_fissa = ttk.Entry(importo_frame, width=8, font=('Arial', 9))
        self.entry_importo_spesa_fissa.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_spesa_fissa.bind('<Return>', lambda event: self.aggiungi_spesa_fissa())
        
        ttk.Button(importo_frame, text="÷2", command=lambda: self.dividi_per_due_annuale('spesa_fissa'), width=3).grid(row=0, column=2)
        
        ttk.Label(spese_fisse_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_desc_spesa_fissa = ttk.Entry(spese_fisse_frame, width=18, font=('Arial', 9))
        self.entry_desc_spesa_fissa.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(spese_fisse_frame, text="+ Aggiungi", command=self.aggiungi_spesa_fissa, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))
        
        # Frame per le entrate annuali - compatto
        entrate_frame = ttk.LabelFrame(left_frame, text="🎁 Entrate Extra", padding="8")
        entrate_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        ttk.Label(entrate_frame, text="€/anno:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_entrata = ttk.Entry(entrate_frame, width=12, font=('Arial', 9))
        self.entry_importo_entrata.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_entrata.bind('<Return>', lambda event: self.aggiungi_entrata_extra())
        
        ttk.Label(entrate_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_descrizione_entrata = ttk.Entry(entrate_frame, width=18, font=('Arial', 9))
        self.entry_descrizione_entrata.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(entrate_frame, text="+ Aggiungi", command=self.aggiungi_entrata_extra, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))
        
        # Frame per le spese annuali - compatto
        spese_ann_frame = ttk.LabelFrame(left_frame, text="📅 Spese Annuali", padding="8")
        spese_ann_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 8))
        
        importo_ann_frame = ttk.Frame(spese_ann_frame)
        importo_ann_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Label(importo_ann_frame, text="€/anno:", font=('Arial', 9)).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.entry_importo_spesa_ann = ttk.Entry(importo_ann_frame, width=8, font=('Arial', 9))
        self.entry_importo_spesa_ann.grid(row=0, column=1, padx=(0, 5))
        self.entry_importo_spesa_ann.bind('<Return>', lambda event: self.aggiungi_spesa_annuale())
        
        ttk.Button(importo_ann_frame, text="÷2", command=lambda: self.dividi_per_due_annuale('spesa_annuale'), width=3).grid(row=0, column=2)
        
        ttk.Label(spese_ann_frame, text="Nome:", font=('Arial', 9)).grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.entry_descrizione_spesa_ann = ttk.Entry(spese_ann_frame, width=18, font=('Arial', 9))
        self.entry_descrizione_spesa_ann.grid(row=1, column=1, pady=(5, 0))
        
        ttk.Button(spese_ann_frame, text="+ Aggiungi", command=self.aggiungi_spesa_annuale, width=12).grid(row=2, column=0, columnspan=2, pady=(5, 0))
        
        # === SEZIONE DESTRA - TABELLA ===
        
        # Tabella unificata per visualizzare tutto il bilancio
        display_frame = ttk.LabelFrame(right_frame, text="📋 RIEPILOGO COMPLETO", padding="10")
        display_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        
        # Frame per la tabella e scrollbar
        tree_frame = ttk.Frame(display_frame)
        tree_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        # Tabella unificata
        columns = ('Tipo', 'Descrizione', 'Frequenza', 'Importo', 'Movimento')
        self.tree_bilancio_completo = ttk.Treeview(tree_frame, columns=columns, show='headings', height=25)
        
        # Configurazione delle intestazioni
        self.tree_bilancio_completo.heading('Tipo', text='Categoria')
        self.tree_bilancio_completo.heading('Descrizione', text='Descrizione')
        self.tree_bilancio_completo.heading('Frequenza', text='Frequenza')
        self.tree_bilancio_completo.heading('Importo', text='Importo (€)')
        self.tree_bilancio_completo.heading('Movimento', text='Tipo')
        
        # Configurazione delle colonne ottimizzate per il layout a due colonne
        self.tree_bilancio_completo.column('Tipo', width=120, anchor='w')
        self.tree_bilancio_completo.column('Descrizione', width=180, anchor='w')
        self.tree_bilancio_completo.column('Frequenza', width=80, anchor='center')
        self.tree_bilancio_completo.column('Importo', width=100, anchor='e')
        self.tree_bilancio_completo.column('Movimento', width=60, anchor='center')
        
        # Configurazione generale per migliorare la visibilità
        self.tree_bilancio_completo.configure(selectmode='extended')
        
        self.tree_bilancio_completo.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        
        # Scrollbar per la tabella unificata
        scrollbar_bilancio = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree_bilancio_completo.yview)
        scrollbar_bilancio.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tree_bilancio_completo.configure(yscrollcommand=scrollbar_bilancio.set)
        
        # Legenda compatta sotto la tabella
        legenda_frame = ttk.Frame(display_frame)
        legenda_frame.grid(row=1, column=0, pady=(10, 0), sticky=(tk.W, tk.E))
        
        ttk.Label(legenda_frame, text="✅ Entrata", foreground="green", font=('Arial', 9, 'bold')).pack(side=tk.LEFT, padx=(0, 15))
        ttk.Label(legenda_frame, text="❌ Uscita", foreground="red", font=('Arial', 9, 'bold')).pack(side=tk.LEFT, padx=(0, 15))
        ttk.Label(legenda_frame, text="📅 = €/mese", foreground="blue", font=('Arial', 9)).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Label(legenda_frame, text="📆 = €/anno", foreground="purple", font=('Arial', 9)).pack(side=tk.LEFT)
        
        # Sezioni risultati sotto la tabella con layout migliorato
        results_frame = ttk.Frame(right_frame)
        results_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        results_frame.columnconfigure(0, weight=1)

        # Pulsante di calcolo prominente e azioni tabella
        calc_button_frame = ttk.Frame(results_frame)
        calc_button_frame.grid(row=0, column=0, pady=(0, 10))
        btn_frame = ttk.Frame(calc_button_frame)
        btn_frame.pack(side=tk.TOP, pady=(0, 5))
        ttk.Button(btn_frame, text="❌ Elimina selezione", command=self.rimuovi_elemento_selezionato, width=20).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="🧹 Svuota tabella", command=self.clear_tabella_annuale, width=20).pack(side=tk.LEFT)
        ttk.Button(calc_button_frame, text="🧮 CALCOLA BILANCIO ANNUALE COMPLETO", 
                  command=self.calcola_bilancio_annuale, 
                  style='Accent.TButton',
                  width=40).pack(side=tk.TOP, pady=(5, 0))

        # Frame per risultati principali
        main_results_frame = ttk.LabelFrame(results_frame, text="💰 RISULTATI BILANCIO ANNUALE", padding="10")
        main_results_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        self.label_risultato_annuale = ttk.Label(main_results_frame, text="Clicca 'CALCOLA BILANCIO' per vedere i risultati", 
                               font=('Arial', 10), justify=tk.LEFT, foreground="gray")
        self.label_risultato_annuale.pack(fill='x')

        # Sezione Riepilogo Mensile in formato compatto
        riepilogo_frame = ttk.LabelFrame(results_frame, text="📊 RIEPILOGO MENSILE EQUIVALENTE", padding="10")
        riepilogo_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))

        self.label_riepilogo_mensile = ttk.Label(riepilogo_frame, text="", font=('Arial', 9), justify=tk.LEFT)
        self.label_riepilogo_mensile.pack(fill='x')

        # Configurazione del ridimensionamento
        main_frame.rowconfigure(1, weight=1)

    def clear_tabella_annuale(self):
        """Svuota completamente la tabella annuale e le relative liste dati."""
        for key in self.bilancio_annuale:
            self.bilancio_annuale[key] = []
        self.aggiorna_tabella_completa()
        self.label_risultato_annuale.config(text="Tabella svuotata", foreground="gray")
        self.label_riepilogo_mensile.config(text="", foreground="gray")

    def dividi_per_due(self):
        """Divide l'importo inserito per 2"""
        try:
            importo_attuale = float(self.entry_importo.get())
            importo_diviso = importo_attuale / 2
            self.entry_importo.delete(0, tk.END)
            self.entry_importo.insert(0, f"{importo_diviso:.2f}")
        except ValueError:
            messagebox.showerror("Errore", "Inserire prima un valore numerico valido")
    
    def dividi_per_due_annuale(self, tipo):
        """Divide l'importo inserito per 2 nelle sezioni del bilancio annuale"""
        try:
            if tipo == 'entrata_mens':
                entry = self.entry_importo_entrata_mens
            elif tipo == 'spesa_fissa':
                entry = self.entry_importo_spesa_fissa
            elif tipo == 'entrata_extra':
                entry = self.entry_importo_entrata
            elif tipo == 'spesa_annuale':
                entry = self.entry_importo_spesa_ann
            else:
                return
                
            importo_attuale = float(entry.get())
            importo_diviso = importo_attuale / 2
            entry.delete(0, tk.END)
            entry.insert(0, f"{importo_diviso:.2f}")
        except ValueError:
            messagebox.showerror("Errore", "Inserire prima un valore numerico valido")
    
    def aggiorna_stipendio_automatico(self, event):
        """Aggiorna automaticamente lo stipendio mentre l'utente digita"""
        try:
            valore = self.entry_stipendio.get()
            if valore:  # Se c'è del testo
                self.stipendio_mensile = float(valore)
                self.label_stipendio_status.config(text=f"✓ €{self.stipendio_mensile:.2f}", foreground="green")
                # Aggiorna anche la tabella unificata se esiste
                if hasattr(self, 'tree_bilancio_completo'):
                    self.aggiorna_tabella_completa()
            else:
                self.stipendio_mensile = 0.0
                self.label_stipendio_status.config(text="", foreground="green")
                if hasattr(self, 'tree_bilancio_completo'):
                    self.aggiorna_tabella_completa()
        except ValueError:
            self.label_stipendio_status.config(text="Valore non valido", foreground="red")
    
    def aggiungi_categoria_custom(self, event):
        """Aggiunge una nuova categoria personalizzata alla lista"""
        nuova_categoria = self.combo_categoria.get().strip()
        if nuova_categoria and nuova_categoria not in self.combo_categoria['values']:
            valori_attuali = list(self.combo_categoria['values'])
            # Inserisci la nuova categoria prima di "Altro"
            if "Altro" in valori_attuali:
                indice_altro = valori_attuali.index("Altro")
                valori_attuali.insert(indice_altro, nuova_categoria)
            else:
                valori_attuali.append(nuova_categoria)
            self.combo_categoria['values'] = valori_attuali
            messagebox.showinfo("Successo", f"Categoria '{nuova_categoria}' aggiunta!")
    
    def imposta_stipendio(self):
        try:
            self.stipendio_mensile = float(self.entry_stipendio.get())
            messagebox.showinfo("Successo", f"Stipendio impostato: €{self.stipendio_mensile:.2f}")
        except ValueError:
            messagebox.showerror("Errore", "Inserire un valore numerico valido per lo stipendio")
    
    def aggiungi_spesa(self):
        categoria = self.combo_categoria.get().strip()
        if not categoria:  # Se la categoria è vuota, usa "Spesa Generica"
            categoria = "Spesa Generica"
        
        try:
            importo = float(self.entry_importo.get())
            if importo > 0:
                self.spese.append({'Categoria': categoria, 'Importo': importo})
                self.tree_spese.insert('', 'end', values=(categoria, f"{importo:.2f}"))
                
                # Pulisci i campi
                self.combo_categoria.set('')
                self.entry_importo.delete(0, tk.END)
                
                # Aggiorna automaticamente il bilancio se lo stipendio è impostato
                if self.stipendio_mensile > 0:
                    self.calcola_bilancio()
                
                # Aggiorna anche la tabella unificata se esiste
                if hasattr(self, 'tree_bilancio_completo'):
                    self.aggiorna_tabella_completa()
            else:
                messagebox.showerror("Errore", "Inserire un importo valido maggiore di zero")
        except ValueError:
            messagebox.showerror("Errore", "Inserire un valore numerico valido per l'importo")
    
    def rimuovi_spesa(self):
        selected_item = self.tree_spese.selection()
        if selected_item:
            index = self.tree_spese.index(selected_item[0])
            self.tree_spese.delete(selected_item[0])
            del self.spese[index]
            messagebox.showinfo("Successo", "Spesa rimossa")
        else:
            messagebox.showwarning("Attenzione", "Selezionare una spesa da rimuovere")
    
    def calcola_bilancio(self):
        if self.stipendio_mensile == 0:
            self.label_risultato.config(text="⚠️ Impostare prima lo stipendio mensile", foreground="orange", font=('Arial', 11, 'bold'))
            return
        
        totale_spese = sum(spesa['Importo'] for spesa in self.spese)
        bilancio = self.stipendio_mensile - totale_spese
        
        if bilancio >= 0:
            testo = f"💰 Stipendio: €{self.stipendio_mensile:,.2f} | 💸 Spese: €{totale_spese:,.2f} | ✅ Rimangono: €{bilancio:,.2f}"
            self.label_risultato.config(text=testo, foreground="green", font=('Arial', 11, 'bold'))
        else:
            testo = f"💰 Stipendio: €{self.stipendio_mensile:,.2f} | 💸 Spese: €{totale_spese:,.2f} | ⚠️ DEFICIT: €{abs(bilancio):,.2f}"
            self.label_risultato.config(text=testo, foreground="red", font=('Arial', 11, 'bold'))
    
    def mostra_grafico(self):
        if not self.spese:
            messagebox.showwarning("Attenzione", "Nessuna spesa da visualizzare")
            return
        
        # Raggruppa le spese per categoria
        df = pd.DataFrame(self.spese)
        spese_per_categoria = df.groupby('Categoria')['Importo'].sum()
        
        # Crea il grafico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Grafico a torta
        ax1.pie(spese_per_categoria.values, labels=spese_per_categoria.index, autopct='%1.1f%%')
        ax1.set_title('Distribuzione Spese per Categoria')
        
        # Grafico a barre
        ax2.bar(spese_per_categoria.index, spese_per_categoria.values)
        ax2.set_title('Spese per Categoria')
        ax2.set_ylabel('Importo (€)')
        plt.setp(ax2.get_xticklabels(), rotation=45, ha="right")
        
        plt.tight_layout()
        plt.show()
    
    def esporta_excel(self):
        if not self.spese:
            messagebox.showwarning("Attenzione", "Nessuna spesa da esportare")
            return
        
        try:
            df = pd.DataFrame(self.spese)
            totale_spese = df['Importo'].sum()
            bilancio = self.stipendio_mensile - totale_spese
            
            # Aggiungi riga riassuntiva
            summary_data = {
                'Categoria': ['TOTALE SPESE', 'STIPENDIO', 'BILANCIO'],
                'Importo': [totale_spese, self.stipendio_mensile, bilancio]
            }
            
            summary_df = pd.DataFrame(summary_data)
            final_df = pd.concat([df, summary_df], ignore_index=True)
            
            filename = "bilancio_spese.xlsx"
            final_df.to_excel(filename, index=False)
            messagebox.showinfo("Successo", f"Dati esportati in {filename}")
        except Exception as e:
            messagebox.showerror("Errore", f"Errore durante l'esportazione: {str(e)}")

    def aggiungi_entrata_mensile(self):
        descrizione = self.entry_desc_entrata_mens.get().strip()
        try:
            importo = float(self.entry_importo_entrata_mens.get())
            if importo > 0:
                if not descrizione:
                    descrizione = "Entrata mensile"
                self.bilancio_annuale['entrate_mensili'].append({'Descrizione': descrizione, 'Importo': importo})
                self.aggiorna_tabella_completa()
                
                # Pulisci i campi
                self.entry_desc_entrata_mens.delete(0, tk.END)
                self.entry_importo_entrata_mens.delete(0, tk.END)
                
                # Calcolo automatico
                self.calcola_bilancio_annuale()
            else:
                messagebox.showerror("Errore", "Inserire un importo valido maggiore di zero")
        except ValueError:
            messagebox.showerror("Errore", "Inserire un valore numerico valido per l'importo")

    def aggiungi_spesa_fissa(self):
        descrizione = self.entry_desc_spesa_fissa.get().strip()
        try:
            importo = float(self.entry_importo_spesa_fissa.get())
            if importo > 0:
                if not descrizione:
                    descrizione = "Spesa fissa"
                self.bilancio_annuale['spese_fisse_mensili'].append({'Descrizione': descrizione, 'Importo': importo})
                self.aggiorna_tabella_completa()
                
                # Pulisci i campi
                self.entry_desc_spesa_fissa.delete(0, tk.END)
                self.entry_importo_spesa_fissa.delete(0, tk.END)
                
                # Calcolo automatico
                self.calcola_bilancio_annuale()
            else:
                messagebox.showerror("Errore", "Inserire un importo valido maggiore di zero")
        except ValueError:
            messagebox.showerror("Errore", "Inserire un valore numerico valido per l'importo")

    def aggiungi_entrata_extra(self):
        descrizione = self.entry_descrizione_entrata.get().strip()
        try:
            importo = float(self.entry_importo_entrata.get())
            if importo > 0:
                if not descrizione:
                    descrizione = "Entrata extra"
                self.bilancio_annuale['entrate_extra'].append({'Descrizione': descrizione, 'Importo': importo})
                self.aggiorna_tabella_completa()
                
                # Pulisci i campi
                self.entry_descrizione_entrata.delete(0, tk.END)
                self.entry_importo_entrata.delete(0, tk.END)
                
                # Calcolo automatico
                self.calcola_bilancio_annuale()
            else:
                messagebox.showerror("Errore", "Inserire un importo valido maggiore di zero")
        except ValueError:
            messagebox.showerror("Errore", "Inserire un valore numerico valido per l'importo")

    def aggiungi_spesa_annuale(self):
        descrizione = self.entry_descrizione_spesa_ann.get().strip()
        try:
            importo = float(self.entry_importo_spesa_ann.get())
            if importo > 0:
                if not descrizione:
                    descrizione = "Spesa annuale"
                self.bilancio_annuale['spese_annuali'].append({'Descrizione': descrizione, 'Importo': importo})
                self.aggiorna_tabella_completa()
                
                # Pulisci i campi
                self.entry_descrizione_spesa_ann.delete(0, tk.END)
                self.entry_importo_spesa_ann.delete(0, tk.END)
                
                # Calcolo automatico
                self.calcola_bilancio_annuale()
            else:
                messagebox.showerror("Errore", "Inserire un importo valido maggiore di zero")
        except ValueError:
            messagebox.showerror("Errore", "Inserire un valore numerico valido per l'importo")

    def aggiorna_tabella_completa(self):
        """Aggiorna la tabella unificata con tutti i dati"""
        # Pulisci la tabella
        for item in self.tree_bilancio_completo.get_children():
            self.tree_bilancio_completo.delete(item)
        
        # Aggiungi entrate mensili
        for entrata in self.bilancio_annuale['entrate_mensili']:
            self.tree_bilancio_completo.insert('', 'end', values=(
                'Entrata Mensile', 
                entrata['Descrizione'], 
                'Mensile', 
                f"{entrata['Importo']:,.2f}", 
                '✅'
            ), tags=('entrata',))
        
        # Aggiungi spese fisse mensili
        for spesa in self.bilancio_annuale['spese_fisse_mensili']:
            self.tree_bilancio_completo.insert('', 'end', values=(
                'Spesa Fissa', 
                spesa['Descrizione'], 
                'Mensile', 
                f"{spesa['Importo']:,.2f}", 
                '❌'
            ), tags=('spesa',))
        
        # Aggiungi entrate extra annuali
        for entrata in self.bilancio_annuale['entrate_extra']:
            self.tree_bilancio_completo.insert('', 'end', values=(
                'Entrata Extra', 
                entrata['Descrizione'], 
                'Annuale', 
                f"{entrata['Importo']:,.2f}", 
                '✅'
            ), tags=('entrata',))
        
        # Aggiungi spese annuali
        for spesa in self.bilancio_annuale['spese_annuali']:
            self.tree_bilancio_completo.insert('', 'end', values=(
                'Spesa Annuale', 
                spesa['Descrizione'], 
                'Annuale', 
                f"{spesa['Importo']:,.2f}", 
                '❌'
            ), tags=('spesa',))
        
        # Configurazione dei colori per le righe - più visibili
        self.tree_bilancio_completo.tag_configure('entrata', background='#d4f6d4', foreground='#0d5016')
        self.tree_bilancio_completo.tag_configure('spesa', background='#fdd4d4', foreground='#7a1a1a')

    def rimuovi_elemento_selezionato(self):
        """Rimuove l'elemento selezionato dalla tabella e dalle liste"""
        selected_items = self.tree_bilancio_completo.selection()
        if not selected_items:
            messagebox.showwarning("Attenzione", "Selezionare un elemento da rimuovere")
            return
        
        for selected_item in selected_items:
            item_values = self.tree_bilancio_completo.item(selected_item)['values']
            if not item_values:
                continue
                
            tipo_categoria = item_values[0]
            descrizione = item_values[1]
            
            # Trova e rimuovi l'elemento dalle liste appropriate
            if tipo_categoria == 'Entrata Mensile':
                self.bilancio_annuale['entrate_mensili'] = [
                    e for e in self.bilancio_annuale['entrate_mensili'] 
                    if e['Descrizione'] != descrizione
                ]
            elif tipo_categoria == 'Spesa Fissa':
                self.bilancio_annuale['spese_fisse_mensili'] = [
                    s for s in self.bilancio_annuale['spese_fisse_mensili'] 
                    if s['Descrizione'] != descrizione
                ]
            elif tipo_categoria == 'Entrata Extra':
                self.bilancio_annuale['entrate_extra'] = [
                    e for e in self.bilancio_annuale['entrate_extra'] 
                    if e['Descrizione'] != descrizione
                ]
            elif tipo_categoria == 'Spesa Annuale':
                self.bilancio_annuale['spese_annuali'] = [
                    s for s in self.bilancio_annuale['spese_annuali'] 
                    if s['Descrizione'] != descrizione
                ]
        
        # Aggiorna la tabella
        self.aggiorna_tabella_completa()
        messagebox.showinfo("Successo", "Elementi rimossi")

    def calcola_bilancio_annuale(self):
        # Controllo che ci siano almeno alcuni dati nel bilancio annuale
        has_data = (len(self.bilancio_annuale['entrate_mensili']) > 0 or 
                   len(self.bilancio_annuale['entrate_extra']) > 0 or
                   len(self.bilancio_annuale['spese_fisse_mensili']) > 0 or
                   len(self.bilancio_annuale['spese_annuali']) > 0)
        
        if not has_data:
            messagebox.showinfo("Info", "Aggiungi almeno una entrata o spesa per calcolare il bilancio annuale")
            return

        # Calcolo entrate annuali (SOLO dai dati del bilancio annuale)
        entrate_mensili_extra = sum(entrata['Importo'] for entrata in self.bilancio_annuale['entrate_mensili']) * 12
        entrate_extra_totali = sum(entrata['Importo'] for entrata in self.bilancio_annuale['entrate_extra'])
        totale_entrate_annuali = entrate_mensili_extra + entrate_extra_totali

        # Calcolo spese annuali (SOLO dai dati del bilancio annuale)
        spese_fisse_annuali = sum(spesa['Importo'] for spesa in self.bilancio_annuale['spese_fisse_mensili']) * 12
        spese_annuali_extra = sum(spesa['Importo'] for spesa in self.bilancio_annuale['spese_annuali'])
        totale_spese_annuali = spese_fisse_annuali + spese_annuali_extra

        # Bilancio finale
        bilancio_finale = totale_entrate_annuali - totale_spese_annuali

        # Formato risultato più compatto e leggibile
        risultato = f"""📈 ENTRATE ANNUALI: €{totale_entrate_annuali:,.2f}
   • Entrate mensili ricorrenti: €{entrate_mensili_extra:,.2f}
   • Entrate annuali extra: €{entrate_extra_totali:,.2f}

📉 SPESE ANNUALI: €{totale_spese_annuali:,.2f}
   • Spese fisse mensili x12: €{spese_fisse_annuali:,.2f}
   • Spese annuali extra: €{spese_annuali_extra:,.2f}

💰 BILANCIO FINALE: €{bilancio_finale:,.2f}"""

        if bilancio_finale >= 0:
            risultato += f"\n✅ SURPLUS: Risparmio di €{bilancio_finale:,.2f} all'anno"
            self.label_risultato_annuale.config(text=risultato, foreground="green")
        else:
            risultato += f"\n❌ DEFICIT: Mancano €{abs(bilancio_finale):,.2f} all'anno"
            self.label_risultato_annuale.config(text=risultato, foreground="red")

        # Calcolo del riepilogo mensile equivalente (SOLO bilancio annuale)
        entrate_mensili_totali = sum(entrata['Importo'] for entrata in self.bilancio_annuale['entrate_mensili'])
        spese_mensili_totali = sum(spesa['Importo'] for spesa in self.bilancio_annuale['spese_fisse_mensili'])
        bilancio_mensile_base = entrate_mensili_totali - spese_mensili_totali
        
        # Calcolo del risparmio mensile effettivo
        risparmio_mensile_effettivo = bilancio_finale / 12

        # Riepilogo mensile più compatto
        riepilogo_mensile = f"""� Entrate mensili fisse: €{entrate_mensili_totali:,.2f}
� Spese mensili fisse: €{spese_mensili_totali:,.2f}
� Bilancio mensile base: €{bilancio_mensile_base:,.2f}

🎯 RISULTATO MENSILE REALE: €{risparmio_mensile_effettivo:,.2f}"""

        if risparmio_mensile_effettivo >= 0:
            if risparmio_mensile_effettivo >= 500:
                riepilogo_mensile += "\n🎉 Ottimo! Considera investimenti!"
            elif risparmio_mensile_effettivo >= 200:
                riepilogo_mensile += "\n👍 Buon risparmio mensile!"
            else:
                riepilogo_mensile += "\n⚠️ Risparmio limitato"
            self.label_riepilogo_mensile.config(text=riepilogo_mensile, foreground="green")
        else:
            riepilogo_mensile += f"\n🚨 DEFICIT di €{abs(risparmio_mensile_effettivo):,.2f}/mese"
            self.label_riepilogo_mensile.config(text=riepilogo_mensile, foreground="red")
        
        # Aggiorna anche la tabella per essere sicuri
        self.aggiorna_tabella_completa()

    def mostra_grafico_annuale(self):
        if self.stipendio_mensile == 0:
            messagebox.showerror("Errore", "Impostare prima lo stipendio mensile")
            return

        # Preparazione dati
        stipendio_annuale = self.stipendio_mensile * 12
        entrate_mensili_extra = sum(entrata['Importo'] for entrata in self.bilancio_annuale['entrate_mensili']) * 12
        entrate_extra_totali = sum(entrata['Importo'] for entrata in self.bilancio_annuale['entrate_extra'])
        
        spese_variabili_annuali = sum(spesa['Importo'] for spesa in self.spese) * 12
        spese_fisse_annuali = sum(spesa['Importo'] for spesa in self.bilancio_annuale['spese_fisse_mensili']) * 12
        spese_annuali_extra = sum(spesa['Importo'] for spesa in self.bilancio_annuale['spese_annuali'])

        # Creazione grafici
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

        # Grafico 1: Entrate vs Spese
        categorie = ['Entrate Totali', 'Spese Totali']
        entrate_totali = stipendio_annuale + entrate_mensili_extra + entrate_extra_totali
        spese_totali = spese_variabili_annuali + spese_fisse_annuali + spese_annuali_extra
        valori = [entrate_totali, spese_totali]
        colori = ['green', 'red']
        ax1.bar(categorie, valori, color=colori, alpha=0.7)
        ax1.set_title('Confronto Entrate vs Spese Annuali')
        ax1.set_ylabel('Importo (€)')

        # Grafico 2: Dettaglio Entrate
        entrate_labels = []
        entrate_values = []
        if stipendio_annuale > 0:
            entrate_labels.append('Stipendio')
            entrate_values.append(stipendio_annuale)
        if entrate_mensili_extra > 0:
            entrate_labels.append('Entrate Mensili Extra')
            entrate_values.append(entrate_mensili_extra)
        if entrate_extra_totali > 0:
            entrate_labels.append('Entrate Annuali Extra')
            entrate_values.append(entrate_extra_totali)
        
        if entrate_values:
            ax2.pie(entrate_values, labels=entrate_labels, autopct='%1.1f%%', startangle=90)
        ax2.set_title('Composizione Entrate Annuali')

        # Grafico 3: Dettaglio Spese
        spese_labels = []
        spese_values = []
        if spese_variabili_annuali > 0:
            spese_labels.append('Spese Variabili x12')
            spese_values.append(spese_variabili_annuali)
        if spese_fisse_annuali > 0:
            spese_labels.append('Spese Fisse x12')
            spese_values.append(spese_fisse_annuali)
        if spese_annuali_extra > 0:
            spese_labels.append('Spese Annuali Extra')
            spese_values.append(spese_annuali_extra)
        
        if spese_values:
            ax3.pie(spese_values, labels=spese_labels, autopct='%1.1f%%', startangle=90)
        ax3.set_title('Composizione Spese Annuali')

        # Grafico 4: Andamento mensile dettagliato
        mesi = list(range(1, 13))
        entrate_mensili_tot = self.stipendio_mensile + sum(entrata['Importo'] for entrata in self.bilancio_annuale['entrate_mensili'])
        spese_mensili_tot = sum(spesa['Importo'] for spesa in self.spese) + sum(spesa['Importo'] for spesa in self.bilancio_annuale['spese_fisse_mensili'])
        
        entrate_mens_line = [entrate_mensili_tot] * 12
        spese_mens_line = [spese_mensili_tot] * 12
        
        ax4.plot(mesi, entrate_mens_line, 'g-', label='Entrate Mensili Totali', linewidth=2)
        ax4.plot(mesi, spese_mens_line, 'r-', label='Spese Mensili Totali', linewidth=2)
        ax4.fill_between(mesi, entrate_mens_line, spese_mens_line, alpha=0.3, 
                        color='green' if entrate_mensili_tot > spese_mensili_tot else 'red')
        ax4.set_title('Andamento Mensile (Entrate vs Spese Ricorrenti)')
        ax4.set_xlabel('Mese')
        ax4.set_ylabel('Importo (€)')
        ax4.legend()
        ax4.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()

    def test_tabella(self):
        """Metodo per testare se la tabella funziona correttamente"""
        # Aggiungi dati di test
        self.tree_bilancio_completo.insert('', 'end', values=(
            'Test', 'Elemento di prova', 'Mensile', '100.00', '✅'
        ), tags=('entrata',))
        
        count = len(self.tree_bilancio_completo.get_children())
        messagebox.showinfo("Test Tabella", f"Tabella funzionante! Elementi visibili: {count}")
        
        # Mostra anche i dati reali
        print("DEBUG - Dati bilancio_annuale:")
        print(f"Entrate mensili: {len(self.bilancio_annuale['entrate_mensili'])}")
        print(f"Spese fisse: {len(self.bilancio_annuale['spese_fisse_mensili'])}")
        print(f"Entrate extra: {len(self.bilancio_annuale['entrate_extra'])}")
        print(f"Spese annuali: {len(self.bilancio_annuale['spese_annuali'])}")
        print(f"Spese variabili: {len(self.spese)}")
        print(f"Stipendio: {self.stipendio_mensile}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BilancioSpese(root)
    root.mainloop()