from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, World!'

carte = [
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
]

joueur_x = 1
joueur_y = 1

def afficher_carte():
    for y in range(len(carte)):
        for x in range(len(carte[y])):
            if x == joueur_x and y == joueur_y:
                print("X", end=" ")
            else:
                print(carte[y][x], end=" ")
        print()

while True:
    afficher_carte()
    deplacement = input("Entrez votre déplacement (haut, bas, gauche, droite) ou 'q' pour quitter : ")

    if deplacement == "haut":
        if joueur_y > 0:
            joueur_y -= 1
    elif deplacement == "bas":
        if joueur_y < len(carte) - 1:
            joueur_y += 1
    elif deplacement == "gauche":
        if joueur_x > 0:
            joueur_x -= 1
    elif deplacement == "droite":
        if joueur_x < len(carte[0]) - 1:
            joueur_x += 1
    elif deplacement == "q":
        break
    else:
        print("Déplacement invalide. Veuillez réessayer.")