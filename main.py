"""
BNH BANQUE - Point d'entrée de l'application
Toutes les données sont stockées dans bnh_banque.db
"""

import os
from controleur import Controleur

def main():
    print("=" * 60)
    print("🏦 BNH BANQUE - Système bancaire professionnel")
    print("=" * 60)
    
    # Vérifier si la base de données existe déjà
    if os.path.exists("bnh_banque.db"):
        taille = os.path.getsize("bnh_banque.db")
        print(f"📁 Base de données existante: bnh_banque.db ({taille} octets)")
        print("✅ Les données précédentes seront chargées")
    else:
        print("📁 Création d'une nouvelle base de données: bnh_banque.db")
    
    print("-" * 60)
    print("🔧 Modules:")
    print("   ✅ Modèle: SQLite avec transactions et triggers")
    print("   ✅ Vue: Interface graphique Tkinter")
    print("   ✅ Contrôleur: Logique métier")
    print("   ✅ Base de données: bnh_banque.db (persistante)")
    print("   ✅ Monnaie: Ariary (Ar)")
    print("   ✅ Virement par nom du titulaire")
    print("=" * 60)
    
    app = Controleur()
    app.lancer()

if __name__ == "__main__":
    main()