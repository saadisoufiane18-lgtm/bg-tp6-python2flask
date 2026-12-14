# TP6 (Partie 2) : application CRUD-Persons avec Flask
# importation des outils de Flask (vu dans le slide 98, ch.6 Flask)
from flask import Flask, render_template, request, redirect

app = Flask(__name__)  # création de l'application (vu dans le slide 101, ch.6 Flask)
# garder l'ordre des clés dans le JSON affiché par le filtre tojson
app.jinja_env.policies["json.dumps_kwargs"] = {"sort_keys": False}

# liste de dictionnaires (vu dans le slide 136, ch.6 Flask)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]


def total_points():
    # boucle for sur la liste (vu dans le slide 38, ch.6 Flask)
    total = 0
    for p in persons:
        total += p["points"]
    return total


# route avec le décorateur @app.route (vu dans le slide 105, ch.6 Flask)
@app.route("/")
def index():
    # render_template envoie les variables au template Jinja2 (vu dans le slide 113, ch.6 Flask)
    return render_template("index.html", persons=persons,
                           lignes=len(persons), points=total_points())


# affichage du formulaire d'ajout
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


# réception du formulaire avec la méthode POST (vu dans le slide 132, ch.6 Flask)
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # request.form contient les champs envoyés (vu dans le slide 132, ch.6 Flask)
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    points = int(request.form["points"])  # conversion en entier (vu dans le slide 125, ch.6 Flask)

    persons.append({"nom": nom, "prenom": prenom, "points": points})
    return redirect("/")  # retour à la page d'accueil (vu dans le slide 109, ch.7 Base de données)


# affichage du formulaire de suppression
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    # l'ID est le numéro de la ligne (colonne N°)
    num = int(request.form["id"])

    # on vérifie que le numéro existe avant de supprimer (vu dans le slide 36, ch.6 Flask)
    if 1 <= num <= len(persons):
        persons.pop(num - 1)  # la liste commence à l'indice 0
    return redirect("/")


@app.route("/dataJson")
def dataJson():
    # dictionnaire qui regroupe persons, lignes et points (vu dans le slide 31, ch.6 Python)
    data = {"data": persons, "lignes": len(persons), "points": total_points()}
    return render_template("dataJson.html", data=data)


# lancement du serveur (vu dans le slide 101, ch.6 Flask)
if __name__ == "__main__":
    app.run(debug=True)
