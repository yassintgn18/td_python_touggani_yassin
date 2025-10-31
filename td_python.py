import os

# --- Fonctions de base ---

def creer_fichier(nom):
    open(nom + ".txt", "x").close()
    print("✅ Fichier créé avec succès.")

def ecrire_fichier(nom):
    phrase = input("Donner une phrase : ")
    with open(nom + ".txt", "a") as f:
        f.write(phrase + ";")
    print("✅ Phrase ajoutée.")

def lire_fichier(nom):
    with open(nom + ".txt", "r") as f:
        print("\n📖 Contenu du fichier :")
        print(f.read())

def supprimer_fichier(nom):
    os.remove(nom + ".txt")
    print("🗑️ Fichier supprimé.")

# --- Fonctions d’analyse ---

def lire_phrases(nom):
    with open(nom + ".txt", "r") as f:
        texte = f.read()
    phrases = [p.strip() for p in texte.split(";") if p.strip()]
    return phrases

def lire_mots(nom):
    phrases = lire_phrases(nom)
    mots = []
    for phrase in phrases:
        for mot in phrase.split():
            mots.append(mot)
    return mots

def longueur_moyenne_mots(nom):
    mots = lire_mots(nom)
    total = 0
    for m in mots:
        total += len(m)
    return total / len(mots)

def compter_mots(mots):
    compte = {}
    for mot in mots:
        if mot in compte:
            compte[mot] += 1
        else:
            compte[mot] = 1
    return compte

def mots_plus_utilises(nom):
    mots = lire_mots(nom)
    compte = compter_mots(mots)
    maxi = max(compte.values())
    return [mot for mot, nb in compte.items() if nb == maxi]

def mots_moins_utilises(nom):
    mots = lire_mots(nom)
    compte = compter_mots(mots)
    mini = min(compte.values())
    return [mot for mot, nb in compte.items() if nb == mini]

def mots_palyndromes(nom):
    mots = lire_mots(nom)
    return [m for m in mots if m == m[::-1]]

def longueur_phrases(nom):
    phrases = lire_phrases(nom)
    for p in phrases:
        mots = p.split()
        print(f'"{p}" contient {len(mots)} mots.')

# --- Programme principal ---

while True:
    print("""
1. Créer un fichier
2. Écrire dans un fichier
3. Lire un fichier
4. Analyser un fichier
5. Supprimer un fichier
6. Quitter
    """)

    choix = int(input("👉 Votre choix : "))

    if choix == 1:
        nom = input("Nom du fichier : ")
        creer_fichier(nom)

    elif choix == 2:
        nom = input("Nom du fichier : ")
        while True:
            ecrire_fichier(nom)
            encore = input("Rajouter une autre phrase ? (o/n) : ")
            if encore.lower() != "o":
                break

    elif choix == 3:
        nom = input("Nom du fichier : ")
        lire_fichier(nom)

    elif choix == 4:
        nom = input("Nom du fichier : ")
        while True:
            print("""
1. Fréquence des mots
2. Longueur moyenne des mots
3. Mots les plus / moins utilisés
4. Palindromes
5. Longueur des phrases
6. Retour
            """)
            chx = int(input("👉 Votre choix : "))

            if chx == 1:
                print("Nombre total de mots :", len(lire_mots(nom)))
            elif chx == 2:
                print("Longueur moyenne :", longueur_moyenne_mots(nom))
            elif chx == 3:
                print("Plus utilisés :", mots_plus_utilises(nom))
                print("Moins utilisés :", mots_moins_utilises(nom))
            elif chx == 4:
                print("Palindromes :", mots_palyndromes(nom))
            elif chx == 5:
                longueur_phrases(nom)
            elif chx == 6:
                break

    elif choix == 5:
        nom = input("Nom du fichier : ")
        supprimer_fichier(nom)

    elif choix == 6:
        print("👋 Fin du programme.")
        break
