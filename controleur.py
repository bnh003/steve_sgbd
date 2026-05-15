"""
BNH BANQUE - CONTRÔLEUR
Logique métier et liaison entre Modèle et Vue
"""

from modele import Modele
from vue import Vue
from tkinter import messagebox

class Controleur:
    """Contrôleur de l'application"""
    
    def __init__(self):
        self.modele = Modele()
        self.vue = Vue(self)
    
    def rafraichir_toutes_vues(self):
        """Rafraîchir toutes les vues"""
        self.rafraichir_liste_comptes()
        self.rafraichir_logs()
        self.rafraichir_historique()
    
    def rafraichir_liste_comptes(self):
        comptes = self.modele.get_comptes()
        if hasattr(self, 'vue') and self.vue:
            self.vue.rafraichir_liste_comptes(comptes)
    
    def rafraichir_logs(self):
        logs = self.modele.get_logs()
        if hasattr(self, 'vue') and self.vue:
            self.vue.rafraichir_logs(logs)
    
    def rafraichir_historique(self):
        transactions = self.modele.get_transactions_recentes()
        if hasattr(self, 'vue') and self.vue:
            self.vue.rafraichir_historique(transactions)
    
    def ajouter_compte(self):
        numero = self.vue.get_valeur_champ("numero")
        nom = self.vue.get_valeur_champ("nom")
        solde_str = self.vue.get_valeur_champ("solde")
        
        if not numero or not nom or not solde_str:
            self.vue.afficher_message_erreur("Erreur", "Tous les champs sont obligatoires")
            return
        
        try:
            solde = float(solde_str)
            if solde < 0:
                raise ValueError("Le solde ne peut pas être négatif")
        except ValueError:
            self.vue.afficher_message_erreur("Erreur", "Le solde doit être un nombre positif")
            return
        
        succes, message = self.modele.ajouter_compte(numero, nom, solde)
        
        if succes:
            self.vue.afficher_message_info("Succès", message)
            self.vue.vider_champs("numero", "nom", "solde")
            self.rafraichir_toutes_vues()
        else:
            self.vue.afficher_message_erreur("Erreur", message)
    
    def supprimer_compte_par_id(self, compte_id):
        succes, message = self.modele.supprimer_compte(compte_id)
        if succes:
            self.vue.afficher_message_info("Succès", message)
            self.rafraichir_toutes_vues()
        else:
            self.vue.afficher_message_erreur("Erreur", message)
    
    def effectuer_virement(self):
        nom_source = self.vue.get_valeur_champ("source")
        nom_dest = self.vue.get_valeur_champ("dest")
        montant_str = self.vue.get_valeur_champ("montant")
        
        if not nom_source or not nom_dest or not montant_str:
            self.vue.afficher_message_virement(False, "Tous les champs sont obligatoires")
            return
        
        nom_source = nom_source.strip()
        nom_dest = nom_dest.strip()
        
        try:
            montant = float(montant_str)
            if montant <= 0:
                raise ValueError("Le montant doit être positif")
        except ValueError:
            self.vue.afficher_message_virement(False, "Le montant doit être un nombre positif")
            return
        
        succes, message = self.modele.effectuer_virement_par_nom(nom_source, nom_dest, montant)
        
        if succes:
            self.vue.afficher_message_virement(True, message)
            self.vue.vider_champs("source", "dest", "montant")
            self.rafraichir_toutes_vues()
        else:
            self.vue.afficher_message_virement(False, message)
    
    def lancer(self):
        self.vue.lancer()


if __name__ == "__main__":
    app = Controleur()
    app.lancer()