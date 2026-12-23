# Atelier 0 : piloter une mini-usine

**Durée :** 50 minutes environ. **Niveau :** débutant, aucune connaissance en programmation nécessaire.

Vous allez démarrer une petite usine simulée dans votre navigateur, changer un réglage, puis corriger un premier défaut de sécurité.

Deux mots à connaître :

- **GitHub** conserve les fichiers et l'historique de leurs modifications.
- **Codespaces** vous prête un ordinateur, utilisable depuis le navigateur. Rien n'est à installer.

## Étape 1 : ouvrir votre espace de travail

1. Connectez-vous à GitHub.
2. En haut de la page de cet atelier, cliquez sur **Use this template**, puis **Create a new repository**.
3. Donnez-lui un nom, par exemple `mon-atelier-0`, choisissez **Private**, puis validez. Vous avez maintenant votre propre copie.
4. Dans votre copie, cliquez sur le bouton vert **Code**, puis sur l'onglet **Codespaces**, puis sur **Create codespace on main**.
5. Patientez. La première ouverture peut prendre quelques minutes.

✅ Vous voyez la liste des fichiers à gauche et une zone **TERMINAL** en bas.

> Pas de terminal ? Ouvrez le menu ☰ en haut à gauche, puis **Terminal** et **New Terminal**.

## Étape 2 : démarrer l'usine

1. Cliquez dans le terminal, tapez cette ligne, puis appuyez sur Entrée :

   ```
   python3 usine.py
   ```

2. Un message apparaît en bas à droite. Cliquez sur **Open in Browser**.

✅ Un nouvel onglet montre un convoyeur qui avance.

> Message disparu ? Ouvrez l'onglet **PORTS**, à côté de **TERMINAL**. Sur la ligne « Mini-usine », cliquez sur l'icône en forme de globe.

## Étape 3 : changer la vitesse

1. Revenez à l'onglet de Codespaces. Dans la liste de gauche, cliquez sur `reglages.ini`.
2. Remplacez `vitesse = 2` par `vitesse = 8`. Le fichier s'enregistre tout seul.
3. Retournez voir l'usine.

✅ Le convoyeur va plus vite et la page affiche « 8 / 10 ».

## Étape 4 : trouver le défaut de sécurité

1. Sur la page de l'usine, cliquez sur **Arrêter**, puis sur **Démarrer**.
2. Répondez à ces questions :
   - L'usine vous a-t-elle demandé qui vous êtes ?
   - Dans une vraie usine, que se passerait-il si n'importe qui pouvait ouvrir cette page ?

## Étape 5 : corriger le défaut

1. Dans `reglages.ini`, ajoutez un code après `code_operateur =`, par exemple `code_operateur = tapis-42`. N'utilisez jamais un de vos vrais mots de passe.
2. Sur la page de l'usine, essayez d'arrêter le convoyeur **sans** le code.
3. Essayez de nouveau **avec** le code.

✅ Sans le code, l'ordre est refusé. Avec le code, il est accepté.

## Étape 6 : enregistrer votre travail sur GitHub

Vous allez utiliser **git**, l'outil qui suit les modifications des fichiers.

1. Retournez dans le terminal et appuyez sur **Ctrl + C**. L'usine s'éteint et le terminal est de nouveau disponible.
2. Regardez ce qui a changé :

   ```
   git status
   ```

   Le fichier `reglages.ini` apparaît comme modifié (*modified*).

3. Tapez ces trois commandes, une par une, en appuyant sur Entrée après chacune :

   ```
   git add reglages.ini
   ```

   ```
   git commit -m "Ajout du code opérateur"
   ```

   ```
   git push
   ```

| Commande | Ce qu'elle fait |
|---|---|
| `git add` | Choisit le fichier à enregistrer. |
| `git commit` | Enregistre la modification avec un message qui l'explique. |
| `git push` | Envoie l'enregistrement sur GitHub. |

4. Retournez sur la page de votre copie, dans GitHub, et actualisez-la.

✅ Votre message apparaît à côté du fichier `reglages.ini`.

**Dernière question :** votre code est maintenant lisible par toute personne qui a accès à cette copie. Est-ce une bonne idée de garder un vrai mot de passe à cet endroit ?

## Étape 7 : éteindre votre espace de travail

1. Allez sur [github.com/codespaces](https://github.com/codespaces).
2. À droite de votre espace, cliquez sur **…**, puis sur **Stop codespace**.

Fermer l'onglet ne suffit pas : l'espace continue de consommer votre temps gratuit jusqu'à son arrêt automatique.

🎉 C'est terminé : vous savez ouvrir l'environnement, lancer un programme, modifier un fichier et enregistrer votre travail avec git.
