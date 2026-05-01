import tkinter as tk
from tkinter import messagebox

class graph:
    """ 
    Classe qui gère toute l'interface graphique du jeu.
    Elle fait le pont entre ce que l'utilisateur voit/clique et la logique du jeu (le Mastermind).
    """

    def __init__(self, fenetre, mastermind):
        # Récupération de la fenêtre principale et de la logique du jeu
        self.fenetre = fenetre
        self.mast = mastermind # 'mast' contient toutes les variables (code, prop, bp, mp) 
        self.fenetre.title("MasterMind - Version Graphique")
        
        # Création du Canvas
        self.canvas = tk.Canvas(fenetre, width=700, height=850, bg="white")
        self.canvas.pack()

        # --- Variables de positionnement pour dessiner ---
        self.offset_x = 140    # Décalage vers la droite pour laisser de la place à la palette de couleurs
        self.current_y = 750   # Position Y de départ (en bas).
        self.espacement = 55   # Espace vertical entre chaque ligne de proposition
        self.taille_pion = 40  # Diamètre des ronds
        
        # Dictionnaire associant le nom français des couleurs à leur code couleur informatique
        self.palette_couleurs = {
            "noir": "black", "blanc": "white", "vert": "green",
            "rouge": "red", "bleu": "#00CCFF", "jaune": "orange"
        }
        self.liste_noms = list(self.palette_couleurs.keys()) # Extrait les clé
        
        # Variable d'état du tour en cours
        self.couleur_choisie = "noir" # Couleur du pinceau par défaut
        self.proposition_actuelle = [None, None, None, None] # Tableau pour stocker les 4 couleurs cliquées
        self.max_tours = 12

        # Appel de la fonction qui dessine les éléments de base (palette, texte)
        self.initialiser_ihm()
        
        # Création et placement du bouton VALIDER
        self.btn_valider = tk.Button(fenetre, text="VALIDER", command=self.valider_et_envoyer, 
                                     bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
        self.btn_valider.place(x=550, y=780)
        
        # Création et placement du bouton RÈGLES
        self.btn_regles = tk.Button(fenetre, text="RÈGLES", command=self.afficher_regles, 
                                    bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
        self.btn_regles.place(x=550, y=740) 

        self.canvas.bind("<Button-1>", self.clic_souris) # Clic gauche lance la fonction clic_souris

    def initialiser_ihm(self):
        """ Dessine la palette de couleurs à gauche et le compteur de tours. """
        for i, nom in enumerate(self.liste_noms):
            # Calcule la position verticale de chaque cercle de la palette
            y = 150 + (i * 60)
            # Dessine un cercle qui porte des tags.
            self.canvas.create_oval(30, y, 70, y + 40, fill=self.palette_couleurs[nom], tags=f"pal_{nom}")
        
        # Affiche le texte du tour en haut à droite
        self.texte_tour = self.canvas.create_text(550, 50, text=f"Tour : {self.mast.round + 1}/{self.max_tours}", 
                                                 font=("Arial", 16, "bold"), fill="black")
        
        self.creer_ligne_vide() # Dessine les 4 cercles vides pour le tout premier tour

    def creer_ligne_vide(self):
        """ Dessine 4 ronds gris qui attendent d'être coloriés par le joueur. """
        for i in range(4):
            # Calcule la position horizontale de chaque rond
            x = self.offset_x + (i * 70) 
            # Dessine un cercle gris. On lui donne le tag "pion_0", "pion_1", etc
            self.canvas.create_oval(x, self.current_y, x + self.taille_pion, 
                                    self.current_y + self.taille_pion, 
                                    fill="lightgrey", tags=f"pion_{i}")

    def clic_souris(self, event):
        """ Fonction déclenchée à chaque fois que la souris clique sur le Canvas. """
        item = self.canvas.find_closest(event.x, event.y) # Trouve l'objet dessiné le plus proche de l'endroit où on a cliqué
        tags = self.canvas.gettags(item) # Récupère les tags de cet objet
        
        # Vérifie si l'utilisateur a cliqué sur la palette
        for t in tags:
            if t.startswith("pal_"):# Si l'étiquette commence par "pal_"
                self.couleur_choisie = t.split("_")[1] # On coupe "pal_" pour garder que la couleur
                return

        # Vérifie si l'utilisateur a cliqué sur un des 4 pions de la ligne en cours.
        for i in range(4):
            x_min = self.offset_x + (i * 70)
            # Vérifie les coordonnées du clic
            if x_min <= event.x <= x_min + self.taille_pion and \
               self.current_y <= event.y <= self.current_y + self.taille_pion:
                self.proposition_actuelle[i] = self.couleur_choisie # On enregistre la couleur dans notre tableau de brouillon.
                self.canvas.itemconfig(f"pion_{i}", fill=self.palette_couleurs[self.couleur_choisie]) # On modifie la couleur du rond dessiné à l'écran grâce à son tag.

    def afficher_regles(self):
        """ Ouvre une nouvelle petite fenêtre par-dessus la principale pour lire les règles. """
        fenetre_regles = tk.Toplevel(self.fenetre)
        fenetre_regles.title("Règles du MasterMind")
        fenetre_regles.geometry("400x350")
        fenetre_regles.configure(bg="white")

        titre = tk.Label(fenetre_regles, text="Comment jouer ?", font=("Arial", 14, "bold"), bg="white")
        titre.pack(pady=10)

        regles_texte = (
            "1. Le but est de deviner le code secret de 4 couleurs.\n\n"
            "2. Sélectionnez une couleur dans la palette à gauche,\n"
            "   puis cliquez sur un pion gris pour l'appliquer.\n\n"
            "3. Cliquez sur VALIDER pour vérifier votre essai.\n\n"
            "4. Les indices à droite indiquent :\n"
            "   - Carré VERT : Une couleur est bien placée.\n"
            "   - Carré JAUNE : Une couleur est présente mais mal placée.\n\n"
            "5. Vous avez 12 tentatives maximum."
        )

        message = tk.Label(fenetre_regles, text=regles_texte, justify="left", bg="white", font=("Arial", 10))
        message.pack(padx=20, pady=10)

        btn_fermer = tk.Button(fenetre_regles, text="J'ai compris", command=fenetre_regles.destroy)
        btn_fermer.pack(pady=10)

    def valider_et_envoyer(self):
        """ Fonction déclenchée quand on clique sur le bouton VALIDER. """

        # Si le tableau brouillon contient encore un 'None', c'est qu'il n'est pas complé
        if None in self.proposition_actuelle:
            messagebox.showwarning("Incomplet", "Veuillez remplir les 4 cases !")
            return

        self.mast.prop[self.mast.round] = list(self.proposition_actuelle) # Enregistre le brouillon dans la mémoire
        
        self.mast.verif() # lance le calcul des bp et mp
        
        self.afficher_indices(self.mast.bp, self.mast.mp) # dessine les petits carrés de réponse

        # retire les tags des pions pour qu'ils ne soient plus changeables
        for i in range(4):
            self.canvas.dtag(f"pion_{i}", f"pion_{i}")

        # Vérification fin de partie

        if self.mast.bp == 4: # Victoire
            messagebox.showinfo("VICTOIRE", f"Félicitations ! Vous avez trouvé en {self.mast.round + 1} tours.")
            self.fenetre.destroy() # Ferme la fenêtre
            return

        if self.mast.round >= self.max_tours - 1: # Défaite
            code_secret = ", ".join(self.mast.code)
            messagebox.showinfo("Fin de partie", f"Dommage ! Le code était : {code_secret}")
            self.fenetre.destroy() # Ferme la fenêtre

        else: # tour suivant
            self.mast.round += 1
            self.current_y -= self.espacement # Monte à la ligne suivante
            self.proposition_actuelle = [None, None, None, None] # vide le tableau
            self.canvas.itemconfig(self.texte_tour, text=f"Tour : {self.mast.round + 1}/{self.max_tours}") # texte tour
            self.creer_ligne_vide() # Création des nouveaux ronds gris

    def afficher_indices(self, bp, mp):
        """ Dessine les petits carrés verts et jaunes à droite de la proposition. """

        x_res = 450 # Position horizontale de base pour les indices
        
        # Dessine un carré vert pour chaque pion Bien Placé (bp)
        for i in range(bp):
            self.canvas.create_rectangle(x_res + (i*20), self.current_y + 10, 
                                         x_res + (i*20) + 12, self.current_y + 22, fill="green")
        
        # Dessine un carré jaune pour chaque pion Mal Placé (mp)
        # On utilise '(i+bp)' pour décaler les carrés jaunes après les carrés verts
        for i in range(mp):
            self.canvas.create_rectangle(x_res + ((i+bp)*20), self.current_y + 10, 
                                         x_res + ((i+bp)*20) + 12, self.current_y + 22, fill="yellow")

def lancer_graphique(mastermind):
    """
    Fonction qui démarre l'interface graphique
    """
    fenetre = tk.Tk() # Crée la fenêtre principale
    app = graph(fenetre, mastermind) # Lance la classe 'graph'
    fenetre.mainloop() # Lance la boucle infinie qui écoute la souris et le clavier