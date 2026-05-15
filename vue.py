"""
BNH BANQUE - VUE
Interface graphique avec design 3D masculin
Couleurs : Bleu nuit, anthracite, or, argent
Effets : ombres, dégradés, reliefs
Monnaie : Ariary (Ar)
"""

import tkinter as tk
from tkinter import ttk, messagebox
import datetime

class Vue:
    
    COULEURS = {
        "primaire": "#0A1628",
        "primaire_clair": "#1B2F4F",
        "secondaire": "#2C3E50",
        "accent": "#D4AF37",
        "accent_clair": "#F3D572",
        "succes": "#1B5E20",
        "danger": "#C62828",
        "fond": "#121212",
        "fond_secondaire": "#1E1E1E",
        "card": "#252525",
        "texte": "#E8E8E8",
        "texte_secondaire": "#AAAAAA",
        "border": "#333333",
        "or": "#D4AF37",
        "argent": "#C0C0C0",
    }
    
    def __init__(self, controleur):
        self.controleur = controleur
        self.root = tk.Tk()
        self.root.title("BNH BANQUE - Système Bancaire Professionnel")
        self.root.geometry("1200x750")
        self.root.configure(bg=self.COULEURS["fond"])
        self.root.minsize(1000, 700)
        
        self.configurer_styles()
        
        self.entry_numero = None
        self.entry_nom = None
        self.entry_solde = None
        self.entry_source = None
        self.entry_dest = None
        self.entry_montant = None
        self.tree_comptes = None
        self.tree_logs = None
        self.tree_historique = None
        self.message_virement_label = None
        self.label_heure = None
        self.label_date = None
        
        self.construire_interface()
        self.root.after(100, self.charger_toutes_les_donnees)
    
    def configurer_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("Modern.Treeview",
                       font=("Segoe UI", 10),
                       rowheight=32,
                       background=self.COULEURS["card"],
                       fieldbackground=self.COULEURS["card"],
                       foreground=self.COULEURS["texte"],
                       borderwidth=0,
                       highlightthickness=0)
        
        style.configure("Modern.Treeview.Heading",
                       font=("Segoe UI", 10, "bold"),
                       background=self.COULEURS["primaire"],
                       foreground=self.COULEURS["or"],
                       borderwidth=0,
                       relief="flat")
        
        style.map("Modern.Treeview.Heading",
                 background=[("active", self.COULEURS["primaire_clair"])])
        
        style.configure("Card.TLabelframe",
                       background=self.COULEURS["card"],
                       borderwidth=2,
                       relief="ridge",
                       bordercolor=self.COULEURS["or"])
        
        style.configure("Card.TLabelframe.Label",
                       font=("Segoe UI", 12, "bold"),
                       foreground=self.COULEURS["or"],
                       background=self.COULEURS["card"])
        
        style.configure("Modern.TEntry",
                       font=("Segoe UI", 11),
                       fieldbackground=self.COULEURS["fond_secondaire"],
                       foreground=self.COULEURS["texte"],
                       borderwidth=2,
                       relief="sunken")
    
    def construire_interface(self):
        self.construire_en_tete_3d()
        
        main_container = tk.Frame(self.root, bg=self.COULEURS["fond"])
        main_container.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        sidebar = self.construire_sidebar_3d(main_container)
        sidebar.pack(side="left", fill="y", padx=(0, 15))
        
        self.content_frame = tk.Frame(main_container, bg=self.COULEURS["fond"])
        self.content_frame.pack(side="left", fill="both", expand=True)
        
        self.afficher_comptes()
        self.construire_statut_bar_3d()
    
    def construire_en_tete_3d(self):
        header = tk.Frame(self.root, bg=self.COULEURS["primaire"], height=85)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        gold_line = tk.Frame(header, bg=self.COULEURS["or"], height=3)
        gold_line.pack(side="bottom", fill="x")
        
        shadow = tk.Frame(header, bg="#000000", height=2)
        shadow.pack(side="top", fill="x")
        
        left_frame = tk.Frame(header, bg=self.COULEURS["primaire"])
        left_frame.pack(side="left", padx=30, pady=15)
        
        logo_frame = tk.Frame(left_frame, bg=self.COULEURS["primaire"])
        logo_frame.pack(side="left")
        
        logo_bg = tk.Frame(logo_frame, bg=self.COULEURS["or"], width=50, height=50, relief="ridge", bd=2)
        logo_bg.pack()
        logo_bg.pack_propagate(False)
        
        tk.Label(logo_bg, text="🏦", font=("Segoe UI", 28), bg=self.COULEURS["or"], fg=self.COULEURS["primaire"]).pack(expand=True)
        
        title_frame = tk.Frame(left_frame, bg=self.COULEURS["primaire"])
        title_frame.pack(side="left", padx=(15, 0))
        
        tk.Label(title_frame, text="BNH BANQUE", 
                font=("Segoe UI", 22, "bold"),
                bg=self.COULEURS["primaire"], fg=self.COULEURS["or"]).pack(anchor="w")
        
        tk.Label(title_frame, text="Solutions bancaires professionnelles | Madagascar", 
                font=("Segoe UI", 9),
                bg=self.COULEURS["primaire"], fg=self.COULEURS["argent"]).pack(anchor="w")
        
        right_frame = tk.Frame(header, bg=self.COULEURS["primaire"])
        right_frame.pack(side="right", padx=30, pady=15)
        
        datetime_frame = tk.Frame(right_frame, bg=self.COULEURS["primaire_clair"], relief="ridge", bd=2)
        datetime_frame.pack()
        
        self.label_date = tk.Label(datetime_frame, font=("Segoe UI", 11, "bold"),
                                   bg=self.COULEURS["primaire_clair"], fg=self.COULEURS["argent"], 
                                   padx=10, pady=5)
        self.label_date.pack()
        
        self.label_heure = tk.Label(datetime_frame, font=("Segoe UI", 14, "bold"),
                                    bg=self.COULEURS["primaire_clair"], fg=self.COULEURS["or"], 
                                    padx=10, pady=2)
        self.label_heure.pack()
        
        self.mettre_a_jour_heure()
    
    def mettre_a_jour_heure(self):
        now = datetime.datetime.now()
        date_str = now.strftime("%d/%m/%Y")
        time_str = now.strftime("%H:%M:%S")
        
        if self.label_date is not None:
            self.label_date.config(text=date_str)
        if self.label_heure is not None:
            self.label_heure.config(text=time_str)
        
        self.root.after(1000, self.mettre_a_jour_heure)
    
    def construire_sidebar_3d(self, parent):
        sidebar = tk.Frame(parent, bg=self.COULEURS["fond_secondaire"], width=200, relief="ridge", bd=2)
        sidebar.pack_propagate(False)
        
        gold_top = tk.Frame(sidebar, bg=self.COULEURS["or"], height=3)
        gold_top.pack(fill="x")
        
        tk.Frame(sidebar, bg=self.COULEURS["fond_secondaire"], height=30).pack(fill="x")
        
        menu_items = [
            ("💰 COMPTES", self.afficher_comptes),
            ("🔄 VIREMENT", self.afficher_virement),
            ("📜 JOURNAL", self.afficher_logs),
            ("📊 HISTORIQUE", self.afficher_historique)
        ]
        
        for text, command in menu_items:
            btn = tk.Button(sidebar, text=text, font=("Segoe UI", 11, "bold"),
                           bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                           bd=0, anchor="w", padx=25, pady=15,
                           activebackground=self.COULEURS["card"],
                           activeforeground=self.COULEURS["or"],
                           cursor="hand2", command=command)
            btn.pack(fill="x")
            
            if text != menu_items[-1][0]:
                tk.Frame(sidebar, bg=self.COULEURS["border"], height=1).pack(fill="x", padx=20)
        
        return sidebar
    
    def afficher_comptes(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        container = tk.Frame(self.content_frame, bg=self.COULEURS["fond"])
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        form_card = tk.Frame(container, bg=self.COULEURS["card"], relief="ridge", bd=2)
        form_card.pack(side="left", fill="y", padx=(0, 15), ipadx=15, ipady=15)
        
        form_title = tk.Frame(form_card, bg=self.COULEURS["card"])
        form_title.pack(fill="x", pady=(0, 15))
        tk.Label(form_title, text="➕ NOUVEAU COMPTE", font=("Segoe UI", 12, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["or"]).pack()
        tk.Frame(form_title, bg=self.COULEURS["or"], height=2).pack(fill="x", pady=5)
        
        tk.Label(form_card, text="NUMÉRO DE COMPTE", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(anchor="w", pady=(10, 5))
        self.entry_numero = tk.Entry(form_card, width=25, font=("Segoe UI", 11),
                                     bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                                     relief="sunken", bd=2, insertbackground=self.COULEURS["or"])
        self.entry_numero.pack(pady=(0, 10), ipady=5)
        
        tk.Label(form_card, text="NOM DU TITULAIRE", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(anchor="w", pady=(10, 5))
        self.entry_nom = tk.Entry(form_card, width=25, font=("Segoe UI", 11),
                                  bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                                  relief="sunken", bd=2, insertbackground=self.COULEURS["or"])
        self.entry_nom.pack(pady=(0, 10), ipady=5)
        
        tk.Label(form_card, text="SOLDE INITIAL (Ar)", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(anchor="w", pady=(10, 5))
        self.entry_solde = tk.Entry(form_card, width=25, font=("Segoe UI", 11),
                                    bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                                    relief="sunken", bd=2, insertbackground=self.COULEURS["or"])
        self.entry_solde.pack(pady=(0, 20), ipady=5)
        
        self.btn_ajouter = tk.Button(form_card, text="CRÉER LE COMPTE", 
                                     bg=self.COULEURS["or"], fg=self.COULEURS["primaire"],
                                     font=("Segoe UI", 11, "bold"),
                                     relief="raised", bd=3, padx=20, pady=10,
                                     cursor="hand2", command=self.controleur.ajouter_compte)
        self.btn_ajouter.pack(pady=(0, 10))
        
        list_card = tk.Frame(container, bg=self.COULEURS["card"], relief="ridge", bd=2)
        list_card.pack(side="right", fill="both", expand=True, ipadx=10, ipady=10)
        
        list_title = tk.Frame(list_card, bg=self.COULEURS["card"])
        list_title.pack(fill="x", pady=(0, 10))
        tk.Label(list_title, text="📋 COMPTES EXISTANTS", font=("Segoe UI", 12, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["or"]).pack()
        tk.Frame(list_title, bg=self.COULEURS["or"], height=2).pack(fill="x", pady=5)
        
        action_frame = tk.Frame(list_card, bg=self.COULEURS["card"])
        action_frame.pack(fill="x", pady=(0, 10))
        
        self.btn_rafraichir = tk.Button(action_frame, text="🔄 RAFRAÎCHIR", 
                                        bg=self.COULEURS["secondaire"], fg=self.COULEURS["or"],
                                        font=("Segoe UI", 9, "bold"),
                                        relief="raised", bd=2, padx=15, pady=5,
                                        cursor="hand2", command=self.controleur.rafraichir_liste_comptes)
        self.btn_rafraichir.pack(side="left", padx=(0, 10))
        
        self.btn_supprimer = tk.Button(action_frame, text="🗑 SUPPRIMER", 
                                       bg=self.COULEURS["danger"], fg="white",
                                       font=("Segoe UI", 9, "bold"),
                                       relief="raised", bd=2, padx=15, pady=5,
                                       cursor="hand2", command=self.supprimer_compte_selectionne)
        self.btn_supprimer.pack(side="left")
        
        table_frame = tk.Frame(list_card, bg=self.COULEURS["card"])
        table_frame.pack(fill="both", expand=True)
        
        columns = ("ID", "Numéro", "Titulaire", "Solde")
        self.tree_comptes = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                         style="Modern.Treeview", height=14)
        
        self.tree_comptes.heading("ID", text="ID", anchor="center")
        self.tree_comptes.heading("Numéro", text="NUMÉRO", anchor="center")
        self.tree_comptes.heading("Titulaire", text="TITULAIRE", anchor="center")
        self.tree_comptes.heading("Solde", text="SOLDE (Ar)", anchor="center")
        
        self.tree_comptes.column("ID", width=60, anchor="center", minwidth=50)
        self.tree_comptes.column("Numéro", width=130, anchor="center", minwidth=100)
        self.tree_comptes.column("Titulaire", width=220, anchor="w", minwidth=150)
        self.tree_comptes.column("Solde", width=150, anchor="e", minwidth=120)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree_comptes.yview)
        self.tree_comptes.configure(yscrollcommand=scrollbar.set)
        
        self.tree_comptes.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.controleur.rafraichir_liste_comptes()
    
    def afficher_virement(self):
        """Page de virement - tout visible sans scroll"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Conteneur principal avec centrage vertical
        container = tk.Frame(self.content_frame, bg=self.COULEURS["fond"])
        container.pack(fill="both", expand=True)
        
        # Frame pour centrer le contenu
        center_container = tk.Frame(container, bg=self.COULEURS["fond"])
        center_container.pack(expand=True)
        
        # Carte de virement plus compacte
        virement_card = tk.Frame(center_container, bg=self.COULEURS["card"], relief="ridge", bd=3)
        virement_card.pack(padx=30, pady=20, ipadx=30, ipady=15)
        
        # Titre
        tk.Label(virement_card, text="EFFECTUER UN VIREMENT", 
                font=("Segoe UI", 16, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["or"]).pack(pady=(0, 5))
        tk.Frame(virement_card, bg=self.COULEURS["or"], height=2).pack(fill="x", padx=30, pady=(0, 15))
        
        # Sous-titre
        tk.Label(virement_card, text="Saisissez les noms complets des titulaires", 
                font=("Segoe UI", 9), bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(pady=(0, 15))
        
        # Champ Source
        source_frame = tk.Frame(virement_card, bg=self.COULEURS["card"])
        source_frame.pack(fill="x", pady=5)
        
        tk.Label(source_frame, text="COMPTE SOURCE", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(anchor="w")
        self.entry_source = tk.Entry(source_frame, width=40, font=("Segoe UI", 11),
                                     bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                                     relief="sunken", bd=2, insertbackground=self.COULEURS["or"])
        self.entry_source.pack(pady=(3, 0), ipady=6)
        
        # Flèche
        tk.Label(virement_card, text="⬇️", font=("Segoe UI", 18), 
                bg=self.COULEURS["card"], fg=self.COULEURS["or"]).pack(pady=5)
        
        # Champ Destination
        dest_frame = tk.Frame(virement_card, bg=self.COULEURS["card"])
        dest_frame.pack(fill="x", pady=5)
        
        tk.Label(dest_frame, text="COMPTE DESTINATION", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(anchor="w")
        self.entry_dest = tk.Entry(dest_frame, width=40, font=("Segoe UI", 11),
                                   bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                                   relief="sunken", bd=2, insertbackground=self.COULEURS["or"])
        self.entry_dest.pack(pady=(3, 0), ipady=6)
        
        # Champ Montant
        montant_frame = tk.Frame(virement_card, bg=self.COULEURS["card"])
        montant_frame.pack(fill="x", pady=5)
        
        tk.Label(montant_frame, text="MONTANT (Ar)", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["card"], fg=self.COULEURS["argent"]).pack(anchor="w")
        self.entry_montant = tk.Entry(montant_frame, width=40, font=("Segoe UI", 11),
                                      bg=self.COULEURS["fond_secondaire"], fg=self.COULEURS["texte"],
                                      relief="sunken", bd=2, insertbackground=self.COULEURS["or"])
        self.entry_montant.pack(pady=(3, 0), ipady=6)
        
        # Bouton de validation (bien visible)
        button_frame = tk.Frame(virement_card, bg=self.COULEURS["card"])
        button_frame.pack(fill="x", pady=15)
        
        self.btn_virement = tk.Button(button_frame, text="💸 VALIDER LE VIREMENT", 
                                      bg=self.COULEURS["or"], fg=self.COULEURS["primaire"],
                                      font=("Segoe UI", 12, "bold"),
                                      relief="raised", bd=3, padx=30, pady=10,
                                      cursor="hand2", 
                                      command=self.controleur.effectuer_virement)
        self.btn_virement.pack()
        
        self.message_virement_label = tk.Label(virement_card, text="", font=("Segoe UI", 10),
                                               bg=self.COULEURS["card"])
        self.message_virement_label.pack(pady=(5, 0))
    
    def afficher_logs(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        container = tk.Frame(self.content_frame, bg=self.COULEURS["fond"])
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        logs_card = tk.Frame(container, bg=self.COULEURS["card"], relief="ridge", bd=2)
        logs_card.pack(fill="both", expand=True)
        
        header_frame = tk.Frame(logs_card, bg=self.COULEURS["primaire"], height=50)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📜 JOURNAL DES OPÉRATIONS", 
                font=("Segoe UI", 13, "bold"),
                bg=self.COULEURS["primaire"], fg=self.COULEURS["or"]).pack(pady=12)
        
        tk.Frame(header_frame, bg=self.COULEURS["or"], height=2).pack(fill="x")
        
        btn_frame = tk.Frame(logs_card, bg=self.COULEURS["card"])
        btn_frame.pack(fill="x", pady=(10, 0), padx=15)
        
        self.btn_rafraichir_logs = tk.Button(btn_frame, text="🔄 RAFRAÎCHIR", 
                                             bg=self.COULEURS["secondaire"], fg=self.COULEURS["or"],
                                             font=("Segoe UI", 9, "bold"),
                                             relief="raised", bd=2, padx=20, pady=6,
                                             cursor="hand2", command=self.controleur.rafraichir_logs)
        self.btn_rafraichir_logs.pack()
        
        table_frame = tk.Frame(logs_card, bg=self.COULEURS["card"])
        table_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        columns = ("ID", "Action", "Détails", "Date/Heure")
        self.tree_logs = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                      style="Modern.Treeview", height=18)
        
        self.tree_logs.heading("ID", text="ID", anchor="center")
        self.tree_logs.heading("Action", text="ACTION", anchor="center")
        self.tree_logs.heading("Détails", text="DÉTAILS", anchor="center")
        self.tree_logs.heading("Date/Heure", text="DATE/HEURE", anchor="center")
        
        self.tree_logs.column("ID", width=60, anchor="center", minwidth=50)
        self.tree_logs.column("Action", width=150, anchor="center", minwidth=120)
        self.tree_logs.column("Détails", width=520, anchor="w", minwidth=300)
        self.tree_logs.column("Date/Heure", width=180, anchor="center", minwidth=160)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree_logs.yview)
        self.tree_logs.configure(yscrollcommand=scrollbar.set)
        
        self.tree_logs.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.controleur.rafraichir_logs()
    
    def afficher_historique(self):
        """Page d'historique avec colonnes bien alignées"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        container = tk.Frame(self.content_frame, bg=self.COULEURS["fond"])
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        historique_card = tk.Frame(container, bg=self.COULEURS["card"], relief="ridge", bd=2)
        historique_card.pack(fill="both", expand=True)
        
        header_frame = tk.Frame(historique_card, bg=self.COULEURS["secondaire"], height=50)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📊 HISTORIQUE DES VIREMENTS", 
                font=("Segoe UI", 13, "bold"),
                bg=self.COULEURS["secondaire"], fg=self.COULEURS["or"]).pack(pady=12)
        
        tk.Frame(header_frame, bg=self.COULEURS["or"], height=2).pack(fill="x")
        
        btn_frame = tk.Frame(historique_card, bg=self.COULEURS["card"])
        btn_frame.pack(fill="x", pady=(10, 0), padx=15)
        
        self.btn_rafraichir_historique = tk.Button(btn_frame, text="🔄 RAFRAÎCHIR", 
                                                   bg=self.COULEURS["secondaire"], fg=self.COULEURS["or"],
                                                   font=("Segoe UI", 9, "bold"),
                                                   relief="raised", bd=2, padx=20, pady=6,
                                                   cursor="hand2", command=self.controleur.rafraichir_historique)
        self.btn_rafraichir_historique.pack()
        
        table_frame = tk.Frame(historique_card, bg=self.COULEURS["card"])
        table_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        columns = ("ID", "Source", "Destination", "Montant", "Date/Heure")
        self.tree_historique = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                            style="Modern.Treeview", height=18)
        
        self.tree_historique.heading("ID", text="ID", anchor="center")
        self.tree_historique.heading("Source", text="TITULAIRE SOURCE", anchor="center")
        self.tree_historique.heading("Destination", text="TITULAIRE DESTINATION", anchor="center")
        self.tree_historique.heading("Montant", text="MONTANT (Ar)", anchor="center")
        self.tree_historique.heading("Date/Heure", text="DATE/HEURE", anchor="center")
        
        self.tree_historique.column("ID", width=60, anchor="center", minwidth=50)
        self.tree_historique.column("Source", width=220, anchor="w", minwidth=150)
        self.tree_historique.column("Destination", width=220, anchor="w", minwidth=150)
        self.tree_historique.column("Montant", width=150, anchor="e", minwidth=120)
        self.tree_historique.column("Date/Heure", width=180, anchor="center", minwidth=160)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree_historique.yview)
        self.tree_historique.configure(yscrollcommand=scrollbar.set)
        
        self.tree_historique.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.controleur.rafraichir_historique()
    
    def supprimer_compte_selectionne(self):
        if not hasattr(self, 'tree_comptes') or self.tree_comptes is None:
            return
        
        selection = self.tree_comptes.selection()
        if not selection:
            messagebox.showwarning("Aucune sélection", "Veuillez sélectionner un compte à supprimer")
            return
        
        values = self.tree_comptes.item(selection[0])['values']
        if not values:
            return
        
        compte_id, compte_numero, compte_nom, compte_solde = values
        
        reponse = messagebox.askyesno("Confirmation", 
                                      f"⚠️ SUPPRESSION DÉFINITIVE ⚠️\n\n"
                                      f"Compte: {compte_nom}\n"
                                      f"Numéro: {compte_numero}\n"
                                      f"Solde: {compte_solde}\n\n"
                                      f"Cette action est irréversible !")
        if reponse:
            self.controleur.supprimer_compte_par_id(compte_id)
    
    def construire_statut_bar_3d(self):
        status_bar = tk.Frame(self.root, bg=self.COULEURS["primaire"], height=35, relief="sunken", bd=2)
        status_bar.pack(fill="x", side="bottom")
        status_bar.pack_propagate(False)
        
        gold_line = tk.Frame(status_bar, bg=self.COULEURS["or"], height=2)
        gold_line.pack(side="top", fill="x")
        
        left_frame = tk.Frame(status_bar, bg=self.COULEURS["primaire"])
        left_frame.pack(side="left", padx=15)
        
        tk.Label(left_frame, text="✅ SYSTÈME OPÉRATIONNEL", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["primaire"], fg=self.COULEURS["succes"]).pack(side="left")
        
        right_frame = tk.Frame(status_bar, bg=self.COULEURS["primaire"])
        right_frame.pack(side="right", padx=15)
        
        tk.Label(right_frame, text="💰 MONNAIE: ARIARY (Ar)", font=("Segoe UI", 9, "bold"),
                bg=self.COULEURS["primaire"], fg=self.COULEURS["or"]).pack(side="left", padx=(0, 15))
        
        tk.Label(right_frame, text="🔒 TRANSACTIONS SÉCURISÉES ACID", font=("Segoe UI", 9),
                bg=self.COULEURS["primaire"], fg=self.COULEURS["argent"]).pack(side="left")
    
    def charger_toutes_les_donnees(self):
        self.controleur.rafraichir_liste_comptes()
        self.controleur.rafraichir_logs()
        self.controleur.rafraichir_historique()
        print("✅ Données chargées")
    
    def rafraichir_liste_comptes(self, comptes):
        if hasattr(self, 'tree_comptes') and self.tree_comptes is not None:
            for row in self.tree_comptes.get_children():
                self.tree_comptes.delete(row)
            for compte in comptes:
                compte_id, numero, nom, solde = compte
                solde_formate = f"{solde:,.0f} Ar".replace(",", " ")
                self.tree_comptes.insert("", "end", values=(compte_id, numero, nom, solde_formate))
    
    def rafraichir_logs(self, logs):
        if hasattr(self, 'tree_logs') and self.tree_logs is not None:
            for row in self.tree_logs.get_children():
                self.tree_logs.delete(row)
            for log in logs:
                self.tree_logs.insert("", "end", values=log)
    
    def rafraichir_historique(self, transactions):
        if hasattr(self, 'tree_historique') and self.tree_historique is not None:
            for row in self.tree_historique.get_children():
                self.tree_historique.delete(row)
            for trans in transactions:
                trans_id = trans[0]
                source_nom = trans[1] if trans[1] is not None else "COMPTE SUPPRIMÉ"
                dest_nom = trans[2] if trans[2] is not None else "COMPTE SUPPRIMÉ"
                montant = trans[3]
                date_heure = trans[4]
                
                montant_formate = f"{montant:,.0f} Ar".replace(",", " ")
                
                self.tree_historique.insert("", "end", values=(trans_id, source_nom, dest_nom, montant_formate, date_heure))
    
    def afficher_message_virement(self, succes, message=""):
        if hasattr(self, 'message_virement_label') and self.message_virement_label is not None:
            if succes:
                self.message_virement_label.config(text=f"✅ {message}", foreground=self.COULEURS["succes"])
            else:
                self.message_virement_label.config(text=f"❌ {message}", foreground=self.COULEURS["danger"])
            self.root.after(5000, lambda: self.message_virement_label.config(text=""))
    
    def afficher_message_erreur(self, titre, message):
        messagebox.showerror(titre, message)
    
    def afficher_message_info(self, titre, message):
        messagebox.showinfo(titre, message)
    
    def get_valeur_champ(self, champ):
        if champ == "numero" and hasattr(self, 'entry_numero') and self.entry_numero is not None:
            return self.entry_numero.get()
        elif champ == "nom" and hasattr(self, 'entry_nom') and self.entry_nom is not None:
            return self.entry_nom.get()
        elif champ == "solde" and hasattr(self, 'entry_solde') and self.entry_solde is not None:
            return self.entry_solde.get()
        elif champ == "source" and hasattr(self, 'entry_source') and self.entry_source is not None:
            return self.entry_source.get()
        elif champ == "dest" and hasattr(self, 'entry_dest') and self.entry_dest is not None:
            return self.entry_dest.get()
        elif champ == "montant" and hasattr(self, 'entry_montant') and self.entry_montant is not None:
            return self.entry_montant.get()
        return ""
    
    def vider_champs(self, *champs):
        if "numero" in champs and hasattr(self, 'entry_numero') and self.entry_numero is not None:
            self.entry_numero.delete(0, tk.END)
        if "nom" in champs and hasattr(self, 'entry_nom') and self.entry_nom is not None:
            self.entry_nom.delete(0, tk.END)
        if "solde" in champs and hasattr(self, 'entry_solde') and self.entry_solde is not None:
            self.entry_solde.delete(0, tk.END)
        if "source" in champs and hasattr(self, 'entry_source') and self.entry_source is not None:
            self.entry_source.delete(0, tk.END)
        if "dest" in champs and hasattr(self, 'entry_dest') and self.entry_dest is not None:
            self.entry_dest.delete(0, tk.END)
        if "montant" in champs and hasattr(self, 'entry_montant') and self.entry_montant is not None:
            self.entry_montant.delete(0, tk.END)
    
    def lancer(self):
        self.root.mainloop()