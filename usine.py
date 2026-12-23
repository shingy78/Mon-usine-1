"""Mini-usine simulée : un convoyeur piloté depuis une page web.

Lancement : python3 usine.py
Les étudiants n'ont pas besoin de lire ni de modifier ce fichier.
"""
import configparser
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DOSSIER = Path(__file__).parent
PORT = 8000


def lire_reglages():
    """Renvoie (vitesse, code). Lève ValueError si le fichier est incorrect."""
    config = configparser.ConfigParser(interpolation=None)
    try:
        config.read_string((DOSSIER / "reglages.ini").read_text(encoding="utf-8"))
        vitesse = int(config["convoyeur"]["vitesse"])
        code = config["convoyeur"]["code_operateur"].strip()
    except (OSError, KeyError, ValueError, configparser.Error):
        raise ValueError(
            "Le fichier reglages.ini contient une erreur. "
            "Vérifiez les lignes vitesse et code_operateur."
        ) from None
    if not 1 <= vitesse <= 10:
        raise ValueError("La vitesse doit être un nombre entier de 1 à 10.")
    return vitesse, code


class Convoyeur:
    """Le convoyeur dépose « vitesse » pièces toutes les 10 secondes."""

    def __init__(self):
        self.verrou = threading.Lock()
        self.en_marche = True
        self.pieces = 0.0
        self.vitesse = 1
        self.code = ""
        self.dernier_calcul = time.monotonic()

    def _actualiser(self):
        maintenant = time.monotonic()
        if self.en_marche:
            self.pieces += (maintenant - self.dernier_calcul) * self.vitesse / 10
        self.dernier_calcul = maintenant
        try:
            self.vitesse, self.code = lire_reglages()
        except ValueError as erreur:
            # On garde les derniers réglages corrects.
            return str(erreur)
        return ""

    def etat(self):
        with self.verrou:
            erreur = self._actualiser()
            return {
                "en_marche": self.en_marche,
                "pieces": int(self.pieces),
                "vitesse": self.vitesse,
                "protege": bool(self.code),
                "erreur": erreur,
            }

    def commander(self, marche, code):
        """Renvoie True si l'ordre est accepté."""
        with self.verrou:
            self._actualiser()
            if self.code and code != self.code:
                return False
            self.en_marche = marche
            return True


convoyeur = Convoyeur()


class Page(BaseHTTPRequestHandler):
    def _repondre(self, statut, contenu, type_contenu="application/json"):
        self.send_response(statut)
        self.send_header("Content-Type", type_contenu + "; charset=utf-8")
        self.send_header("Content-Length", str(len(contenu)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(contenu)

    def do_GET(self):
        if self.path == "/etat":
            self._repondre(200, json.dumps(convoyeur.etat()).encode())
        elif self.path.split("?")[0] == "/":
            self._repondre(200, (DOSSIER / "page.html").read_bytes(), "text/html")
        else:
            self._repondre(404, b"{}")

    def do_POST(self):
        if self.path != "/commande":
            self._repondre(404, b"{}")
            return
        try:
            taille = int(self.headers.get("Content-Length", 0))
            ordre = json.loads(self.rfile.read(taille))
            marche, code = bool(ordre["marche"]), str(ordre["code"])
        except (ValueError, KeyError, TypeError):
            self._repondre(400, b"{}")
            return
        accepte = convoyeur.commander(marche, code)
        print("Ordre", "DÉMARRER" if marche else "ARRÊTER", "accepté" if accepte else "REFUSÉ")
        self._repondre(200 if accepte else 403, b"{}")

    def log_message(self, *args):
        pass  # Garde le terminal lisible.


if __name__ == "__main__":
    try:
        serveur = ThreadingHTTPServer(("127.0.0.1", PORT), Page)
    except OSError:
        raise SystemExit("La mini-usine tourne déjà dans un autre terminal.")
    print("La mini-usine est démarrée.")
    print("Ouvrez-la avec le bouton « Open in Browser », ou depuis l'onglet PORTS.")
    print("Pour l'éteindre : Ctrl + C")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nLa mini-usine est éteinte.")
