# Guide de l'intervenant : atelier 0

Aucune connaissance en programmation ou en cybersécurité n'est nécessaire. Faites une fois l'atelier vous-même, en suivant le `README.md` comme un étudiant, avant de l'animer.

## Objectif

À la fin, chaque étudiant sait ouvrir Codespaces, lancer un programme, modifier un fichier et enregistrer son travail. Il a aussi vu qu'une commande sans contrôle d'accès est un risque.

## Avant la séance

- Chaque étudiant crée un compte sur github.com et vérifie son adresse e-mail. Faites-le faire quelques jours avant.
- Vérifiez que les étudiants peuvent ouvrir la page de l'atelier. Si elle est privée, ils doivent y être invités.
- Depuis le réseau de l'école, ouvrez un Codespace et la page de l'usine. Un filtrage réseau peut bloquer l'un ou l'autre.

## Déroulé conseillé

| Temps | Étape | Votre rôle |
|---|---|---|
| 5 min | Présentation | Expliquer GitHub (les fichiers) et Codespaces (l'ordinateur prêté). |
| 10 min | Étape 1 | Avancer tous ensemble. C'est l'étape la plus délicate. |
| 5 min | Étape 2 | Vérifier que chacun voit le convoyeur. |
| 5 min | Étape 3 | Laisser faire. |
| 10 min | Étapes 4 et 5 | Lancer la discussion, puis laisser corriger. |
| 10 min | Étape 6 | Taper les commandes git au tableau, une par une, en même temps que les étudiants. |
| 5 min | Étape 7 | Vérifier que chacun a arrêté son espace. |

## Réponses attendues

**L'usine demande-t-elle qui vous êtes ?** Non. Toute personne qui atteint la page peut commander le convoyeur.

**Que se passerait-il dans une vraie usine ?** Un arrêt de production, des pièces abîmées, ou un accident si la machine redémarre pendant qu'un opérateur intervient dessus. En sécurité industrielle, la protection des personnes et la continuité de la production passent souvent avant la confidentialité.

**Faut-il garder un vrai mot de passe dans ce fichier ?** Non. Toute personne qui a accès au dépôt peut le lire, et il reste dans l'historique même si on l'efface ensuite. Ici, c'est un code d'exercice.

## En cas de problème

| Problème | Solution |
|---|---|
| Le bouton **Use this template** n'apparaît pas | Vérifier que l'étudiant est connecté à GitHub. Sinon, le propriétaire doit cocher **Template repository** dans les réglages du dépôt. |
| La page de l'usine ne s'ouvre pas | Vérifier que `python3 usine.py` tourne encore dans le terminal, puis passer par l'onglet **PORTS**. |
| « La mini-usine tourne déjà » | Elle est lancée dans un autre terminal. Ouvrir directement l'onglet **PORTS**. |
| Un bandeau rouge signale une erreur de réglage | Corriger `reglages.ini`. La vitesse doit être un nombre entier de 1 à 10. |
| Le terminal ne réagit pas aux commandes git | L'usine tourne encore. Cliquer dans le terminal et appuyer sur **Ctrl + C**. |
| `git commit` répond « nothing to commit » ou « no changes added to commit » | Vérifier que `reglages.ini` a bien été modifié, puis refaire `git add reglages.ini` avant `git commit`. |
| Un écran de texte s'ouvre après `git commit` | Le message `-m "..."` a été oublié. Fermer cet écran sans rien écrire, puis retaper la commande complète. |
| L'étudiant a oublié son code | Il est écrit dans `reglages.ini`. |
| Un fichier est très abîmé | Supprimer la copie et recommencer à l'étape 1. |

## Votre avis après l'essai

1. Quelle étape vous a bloqué ou fait hésiter ?
2. Combien de temps avez-vous mis ?
3. Vous sentez-vous capable de l'animer seul ?
