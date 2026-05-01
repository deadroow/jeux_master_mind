import random # Pour le tirage aléatoire du code secret
import os # Pour la gestion de l'affichage dans le terminal
from Couleur import texte
from Graph import lancer_graphique



def clear_screen(): 
    """ Efface le contenu du terminal selon le système d'exploitation. """
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


class MasterMind: 
    """ Classe principale gérant la logique du jeu Mastermind. """
    
    def __init__(self): 
        # Configuration initiale
        self.couleur = ["bleu", "rouge", "jaune", "vert", "noir", "blanc"] # Couleurs disponibles
        self.prop = [] # Historique des tentatives et résultats
        self.round = 0 # Compteur de tours
        self.code = [] # Code secret à deviner
        self.choix = 0 # Option choisie dans le menu
        self.bp = 0    # Nombre de pions bien placés
        self.mp = 0    # Nombre de pions mal placés

    def start(self):
        """ Initialise une nouvelle partie en réinitialisant les variables. """
        self.code = []
        for _ in range(4): # crée le code a trouver
            self.code.append(random.choice(self.couleur))
        self.round = 0
        self.prop = [[]for _ in range (12)] # Prépare 12 emplacements de tours
        self.choix = 0
        

    def menu(self): 
        """ Affiche le menu principal et gère la navigation. """
        while self.choix != 4: # se lance tant que l'option quitter n'a pas été choisie
            clear_screen()
            print("___________________________________________________")
            print("MASTERMIND - MENU PRINCIPAL")
            print("___________________________________________________")

            try: # demande à l'utilisateur de taper un nombre si la saisie est incorrecte, message choix = 0 qui lance le case _:
                self.choix = int(input("1: Règle du jeu\n2: Jeu dans le terminal\n3: Jeu graphique\n4: Quitter le programme\n\nChoix : "))
            except ValueError:
                self.choix = 0

            match self.choix: #Renvoie vers l'option choisie
                case 1:
                    self.regle()
                case 2:
                    self.jeuxBase()
                case 3:
                    self.jeuxGraph()
                case 4:
                    print("sortie du programme")
                case _:
                    input("option non valide appuyer sur entrer pour continuer")

    def regle(self): 
        """ Affiche les règles du jeu à l'utilisateur. """
        clear_screen()
        regle_texte=( 
            "\n--- RÈGLES DU JEU ---"
            "\n\nUne série composée de 4 couleurs est tirée de manière aléatoire."
            "\nLe joueur a 12 tentatives pour retrouver le bon code."
            "\nÀ chaque tentative, un retour indiquera le nombre de pion"
            "\nbien placés (BP) ou de couleurs présentes mais mal placées (MP)."
            "\n\n---------------------\n"
            )
        print(regle_texte)
        input("appuyer sur entrer pour retourner au menu")
        
        self.choix = 0  # retourne au menu

    def resum(self): 
        """ Affiche l'historique des tours précédents. """
        print("_____________________________")
        print(texte("--récap des tours antérieurs--", "proposition"))
        
        for i in range(self.round): 
            print(self.prop[i])
        print(texte("Fin du recap", "proposition")) # utilise la fonction texte pour colorer le texte



    def choix_couleur(self): 
        """ Gère la saisie des 4 couleurs par le joueur. """
        for i in range(4): # 4 couleurs attendues
            piston = True 
            while piston:
                print(f"saisir la couleur n°{i+1}")

                try: # test pour vérifier la saisie utilisateur
                    color = int(input(" choisir en tapant son numéro:\n1: bleu , 2: rouge , 3: jaune , 4: noir , 5: blanc, 6: vert\n"))
                except ValueError: # En cas de mauvaise réponse, on relance le choix
                    color = -1

                if 1 <= color <= 6:
                    match color:
                        case 1: self.prop[self.round].append("bleu")
                        case 2: self.prop[self.round].append("rouge")
                        case 3: self.prop[self.round].append("jaune")
                        case 4: self.prop[self.round].append("noir")
                        case 5: self.prop[self.round].append("blanc")
                        case 6: self.prop[self.round].append("vert")
                    piston = False # Sort de la boucle while pour passer à la couleur suivante quand la saisie correspond à ce que l'on attend

                else: # relance l'affichage
                    clear_screen()

                    if self.round>=1: # Afficher le résumé des tours antérieurs à partir du tour 2
                        self.resum()



    def verif(self): 
        """ Compare la proposition du joueur avec le code secret. """
        guess = self.prop[self.round].copy() # crée une liste qui est une copie de l'original présente dans la liste de listes
        find = self.code.copy() # crée une liste copie du code secret
        self.mp = 0 # mais à jour mal placé
        self.bp = 0 # mais à jour bien placé

        # Premier passage : on cherche les pions bien placés
        for i in range(4): 
            if guess[i] == find[i]:
                self.bp += 1 
                guess[i] = None # On marque pour ne pas recompter
                find[i] = None  # On marque pour ne pas recompter

        # Second passage : on cherche les pions mal placés
        for i in range(4):
            if guess[i] is not None and guess[i] in find: 
                self.mp += 1 
                find[find.index(guess[i])] = None # On marque la couleur trouvée dans le code secret



    def historique(self): 
        """ Formate et enregistre le résultat du tour actuel pour l'affichage. """
        bp = texte(str(self.bp), "BienPlacer") # transforme self.bp en str et lui donne une couleur
        mp = texte(str(self.mp), "MalPlacer") # transforme self.mp en str et lui donne une couleur
        tentative_str = " ".join(self.prop[self.round]) # On remplace la liste brute par une chaîne formatée
        tentative_str = texte(tentative_str, "titre") # lui donne une couleur
        self.prop[self.round] = f"Tour n°{self.round+1} : [ {tentative_str} ] | Bien Placé: {bp}  Mal Placé: {mp}" # Sauvegarde dans self.prop la mise en forme et en couleur

    def jeuxBase(self): 
        """ Boucle de jeu principale pour le mode terminal. """
        clear_screen()

        
        print("\n-- Début de la partie--\n")
        self.start()

        
        while self.round < 12: # boucle du jeu de 12 tours
            if self.round >= 1: # affiche le résumé des anciens tours si on est au tour 2
                self.resum() 

            self.choix_couleur() 
            self.verif() 
            self.historique() 
            self.round += 1 # passe au tour suivant

            # Vérification immédiate de la victoire
            if self.bp == 4: 
                clear_screen()
                print("Bravo ! Vous avez gagné ! Voici le résumé de votre partie :")
                self.resum()
                input("\nAppuyez sur Entrée pour retourner au menu.")
                return   

        # Si on sort de la boucle, c'est que les 12 tours sont épuisés
        clear_screen()
        print("Dommage, vous avez perdu. Le code secret était :", " ".join(self.code)) # Message de défaite
        self.resum()
        input("\nAppuyez sur Entrée pour retourner au menu.")

    def jeuxGraph(self): 
        """ Lance l'interface graphique. """
        self.start()  
        lancer_graphique(self) 




