# TP — Atelier 2 : Construire son serveur MCP

## 1. Objectif du TP

L'objectif de ce TP est de construire un serveur MCP en Python et de le connecter à un client compatible MCP, par exemple Claude Desktop ou Cursor.

Le serveur MCP permet d'exposer des fonctions Python sous forme d'outils.  
Ces outils peuvent ensuite être appelés par un modèle de langage depuis un client externe.

Dans ce projet, le serveur expose des outils liés au système local :

- calcul de la taille d'un dossier ;
- récupération d'informations système ;
- analyse d'un dossier de travail.

## 2. Architecture du projet

Le projet est structuré ainsi :

```text
mon_serveur_mcp/
├── server.py
├── tools.py
├── pyproject.toml
└── README.md
```

### Rôle des fichiers

- `server.py` contient le serveur MCP, la déclaration des outils et la logique d'appel.
- `tools.py` contient les fonctions Python réellement exécutées.
- `pyproject.toml` contient les métadonnées du projet et les dépendances.
- `README.md` contient les instructions d'installation, de lancement et de configuration.

## 3. Installation du SDK MCP

Le SDK MCP officiel peut être installé avec la commande suivante :

```bash
pip install mcp
```

Il est aussi possible d'utiliser `uv` :

```bash
uv pip install mcp
```

## 4. Outils exposés par le serveur

### 4.1 Outil simple : `get_system_info`

Cet outil renvoie des informations générales sur le système local.

Il retourne notamment :

- le système d'exploitation ;
- la version du système ;
- le type de machine ;
- le processeur ;
- la date et l'heure actuelles.

Cet outil répond à la consigne demandant d'exposer un outil simple.

### 4.2 Outil système : `get_disk_usage`

Cet outil calcule la taille totale d'un dossier en mégaoctets.

Il prend en entrée un chemin local :

```json
{
  "path": "~/Downloads"
}
```

Il vérifie d'abord si le chemin existe et s'il correspond bien à un dossier.  
Ensuite, il parcourt les fichiers du dossier et additionne leur taille.

### 4.3 Outil personnel : `summarize_work_folder`

Cet outil analyse un dossier de travail personnel.

Il retourne :

- le nombre total de fichiers ;
- la taille totale du dossier ;
- la liste des fichiers modifiés récemment.

Cet outil est utile pour suivre rapidement l'état d'un dossier de projet.

## 5. Fonctionnement du serveur MCP

Le serveur est créé avec la classe `Server` du SDK MCP.

```python
app = Server("mon-serveur-mcp")
```

Les outils sont déclarés avec :

```python
@app.list_tools()
```

Cette fonction permet au client MCP de connaître les outils disponibles.

Les appels d'outils sont traités avec :

```python
@app.call_tool()
```

Cette fonction reçoit le nom de l'outil demandé et les arguments fournis par le client.  
Elle appelle ensuite la fonction Python correspondante.

## 6. Gestion des erreurs

La fonction `call_tool` utilise un bloc `try / except`.

Cela permet d'éviter que le serveur ne s'arrête brutalement si :

- un chemin local n'existe pas ;
- un mauvais argument est envoyé ;
- un outil inconnu est demandé.

Exemple :

```python
try:
    ...
except Exception as exc:
    result = f"Erreur lors de l'exécution de l'outil : {exc}"
```

Le résultat de l'erreur est renvoyé au client sous forme de texte.  
Le client peut donc afficher l'erreur dans la conversation au lieu de faire crasher le serveur.

## 7. Configuration dans Claude Desktop

Pour connecter le serveur à Claude Desktop, il faut modifier le fichier de configuration.

### Windows

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Exemple :

```json
{
  "mcpServers": {
    "mon-serveur": {
      "command": "python",
      "args": [
        "C:/chemin/vers/mon_serveur_mcp/server.py"
      ]
    }
  }
}
```

### macOS

```text
~/Library/Application Support/Claude/claude_desktop_config.json
```

Exemple :

```json
{
  "mcpServers": {
    "mon-serveur": {
      "command": "python",
      "args": [
        "/Users/vous/mon_serveur_mcp/server.py"
      ]
    }
  }
}
```

Après modification, il faut redémarrer Claude Desktop.

## 8. Configuration dans Cursor

Cursor utilise un fichier de configuration similaire :

```text
~/.cursor/mcp.json
```

Exemple :

```json
{
  "mcpServers": {
    "mon-serveur": {
      "command": "python",
      "args": [
        "/Users/vous/mon_serveur_mcp/server.py"
      ]
    }
  }
}
```

## 9. Tests réalisés

### Test 1 — Taille d'un dossier

Question posée au client :

```text
Quelle est la taille de mon dossier Downloads ?
```

Outil attendu :

```text
get_disk_usage
```

Résultat attendu :

```text
Le dossier Downloads pèse environ X Mo.
```

Ce test permet de vérifier que le client MCP peut appeler un outil système.

### Test 2 — Informations système

Question posée au client :

```text
Donne-moi des informations sur mon système.
```

Outil attendu :

```text
get_system_info
```

Résultat attendu :

```text
Informations système :
- Système d'exploitation : ...
- Version : ...
- Machine : ...
- Processeur : ...
- Date et heure actuelles : ...
```

Ce test permet de vérifier que l'outil simple est visible et utilisable.

### Test 3 — Analyse du dossier de travail

Question posée au client :

```text
Analyse mon dossier de travail et donne-moi les fichiers les plus récents.
```

Outil attendu :

```text
summarize_work_folder
```

Résultat attendu :

```text
Résumé du dossier de travail :
- Nombre total de fichiers : ...
- Taille totale : ...
- Fichiers les plus récents : ...
```

Ce test permet de vérifier l'outil personnel.

## 10. Critères de réussite

Les critères de réussite du TP sont respectés :

- le serveur démarre sans erreur avec `python server.py` ;
- le client Claude Desktop ou Cursor voit les outils ;
- au moins une question force l'utilisation d'un outil ;
- le résultat de l'outil apparaît dans la conversation.

## 11. Conclusion

Ce TP a permis de construire un serveur MCP fonctionnel en Python.

Le serveur expose des outils Python simples à des clients compatibles MCP comme Claude Desktop ou Cursor.  
L'intérêt principal est que les fonctions Python sont codées une seule fois, puis utilisables depuis plusieurs clients sans réécriture.

Le projet montre donc comment MCP permet de connecter un modèle de langage à des capacités locales concrètes, comme l'analyse de dossiers ou la lecture d'informations système.
