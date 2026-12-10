from flask import Flask, redirect, url_for, render_template

app = Flask(__name__)

carte = [
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
]

joueur_x = 1
joueur_y = 1

def generer_grille_html():
  lignes = []
  for y in range(len(carte)):
    cellules = []
    for x in range(len(carte[y])):
        est_joueur = x == joueur_x and y == joueur_y
        if est_joueur:
            symbole = "X"
        else:
            symbole = carte[y][x]
        style = (
            "width: 36px; height: 36px; text-align: center; border: 1px solid"
            " #ccc; font-weight: bold;"
      )
        if est_joueur:
            style += " background-color: #ffe082;"
        cellules.append(f'<td style="{style}">{symbole}</td>')
    lignes.append("<tr>" + "".join(cellules) + "</tr>")
  return '<table style="border-collapse: collapse; font-family: monospace;">' + "".join(lignes) + "</table>"

@app.route("/")
def index():
  return render_template(
      "index.html", carte=carte, joueur_x=joueur_x, joueur_y=joueur_y
  )


@app.route("/deplacer/<direction>")
def deplacer(direction):
    direction = direction.lower()
    global joueur_x
    global joueur_y
    generer_grille_html()

    if direction == "z":
        if joueur_y > 0:
            joueur_y -= 1
    elif direction == "s":
        if joueur_y < len(carte) - 1:
            joueur_y += 1
    elif direction == "q":
        if joueur_x > 0:
            joueur_x -= 1
    elif direction == "d":
        if joueur_x < len(carte[0]) - 1:
            joueur_x += 1
    else:
        print("Déplacement invalide. Veuillez réessayer.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)

    