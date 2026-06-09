# TP — Atelier 2 : Construire son serveur MCP

## Objectif

Ce projet implémente un serveur MCP simple en Python.  
Le serveur expose plusieurs outils utilisables depuis un client compatible MCP, par exemple Claude Desktop ou Cursor.

## Structure du projet

```text
mon_serveur_mcp/
├── server.py
├── tools.py
├── pyproject.toml
└── README.md
```

## Outils exposés

Le serveur expose trois outils :

1. `get_disk_usage`  
   Calcule la taille totale d'un dossier en mégaoctets.

2. `get_system_info`  
   Renvoie des informations simples sur le système local.

3. `summarize_work_folder`  
   Analyse un dossier de travail et affiche :
   - le nombre total de fichiers ;
   - la taille totale ;
   - les fichiers récemment modifiés.

## Installation

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement :

### Windows

```bash
.venv\Scripts\activate
```

### macOS / Linux

```bash
source .venv/bin/activate
```

Installer les dépendances :

```bash
pip install mcp
```

Ou avec `uv` :

```bash
uv pip install mcp
```

## Lancement du serveur

```bash
python server.py
```

Le serveur démarre en mode `stdio`, ce qui permet à Claude Desktop ou Cursor de communiquer avec lui.

## Configuration dans Claude Desktop

### Windows

Fichier de configuration :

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

Fichier de configuration :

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

## Configuration dans Cursor

Fichier de configuration :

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

## Questions de test

### Question 1

```text
Quelle est la taille de mon dossier Downloads ?
```

Outil attendu :

```text
get_disk_usage
```

### Question 2

```text
Donne-moi des informations sur mon système.
```

Outil attendu :

```text
get_system_info
```

### Question 3

```text
Analyse mon dossier de travail et donne-moi les fichiers les plus récents.
```

Outil attendu :

```text
summarize_work_folder
```

## Critères de réussite validés

- Le serveur démarre avec `python server.py`.
- Claude Desktop ou Cursor peut voir les outils.
- Au moins une question force l'utilisation d'un outil.
- Le résultat de l'outil apparaît dans la conversation.
