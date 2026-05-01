# Constantes pour les couleurs ANSI dans le terminal
YELLOW_COLOR="\033[33;1m"
GREEN_COLOR="\033[32;1m"
BLUE_COLOR="\033[34;1m"
RED_COLOR="\033[31;1m"
NO_COLOR="\033[0m"
def texte(msg, color="info"): 
    """ Retourne un message coloré pour le terminal. """
    match(color):
        case 'BienPlacer': return f'{GREEN_COLOR}{msg}{NO_COLOR}'
        case 'MalPlacer': return f'{YELLOW_COLOR}{msg}{NO_COLOR}'
        case 'titre': return f'{RED_COLOR}{msg}{NO_COLOR}'
        case 'proposition' : return f'{BLUE_COLOR}{msg}{NO_COLOR}'
        case _: return f'{msg}' # Pas de couleur par défaut.
