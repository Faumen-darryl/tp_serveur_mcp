# tools.py

import platform
from pathlib import Path
from datetime import datetime


def get_disk_usage(path: str) -> str:
    """
    Calcule la taille totale d'un dossier en mégaoctets.
    """
    folder = Path(path).expanduser()

    if not folder.exists():
        return f"Erreur : le chemin '{path}' n'existe pas."

    if not folder.is_dir():
        return f"Erreur : le chemin '{path}' n'est pas un dossier."

    total_bytes = sum(
        file.stat().st_size
        for file in folder.rglob("*")
        if file.is_file()
    )

    total_mb = total_bytes / 1024 / 1024

    return f"Le dossier '{folder}' pèse environ {total_mb:.2f} Mo."


def get_system_info() -> str:
    """
    Renvoie des informations simples sur le système local.
    Cet outil représente l'outil simple demandé dans le TP.
    """
    return (
        "Informations système :\n"
        f"- Système d'exploitation : {platform.system()}\n"
        f"- Version : {platform.version()}\n"
        f"- Machine : {platform.machine()}\n"
        f"- Processeur : {platform.processor() or 'Non disponible'}\n"
        f"- Date et heure actuelles : {datetime.now().isoformat()}"
    )


def summarize_work_folder(path: str, limit: int = 5) -> str:
    """
    Analyse un dossier de travail.
    Renvoie le nombre de fichiers, la taille totale et les fichiers modifiés récemment.
    Cet outil représente l'outil personnel demandé dans le TP.
    """
    folder = Path(path).expanduser()

    if not folder.exists():
        return f"Erreur : le dossier de travail '{path}' n'existe pas."

    if not folder.is_dir():
        return f"Erreur : '{path}' n'est pas un dossier."

    files = [file for file in folder.rglob("*") if file.is_file()]

    total_files = len(files)
    total_bytes = sum(file.stat().st_size for file in files)
    total_mb = total_bytes / 1024 / 1024

    recent_files = sorted(
        files,
        key=lambda file: file.stat().st_mtime,
        reverse=True,
    )[:limit]

    recent_lines = []

    for file in recent_files:
        modified_at = datetime.fromtimestamp(file.stat().st_mtime).strftime(
            "%Y-%m-%d %H:%M"
        )
        size_kb = file.stat().st_size / 1024
        recent_lines.append(
            f"- {file.name} | {size_kb:.1f} Ko | modifié le {modified_at}"
        )

    if not recent_lines:
        recent_section = "Aucun fichier trouvé."
    else:
        recent_section = "\n".join(recent_lines)

    return (
        f"Résumé du dossier de travail : {folder}\n"
        f"- Nombre total de fichiers : {total_files}\n"
        f"- Taille totale : {total_mb:.2f} Mo\n"
        f"- Fichiers les plus récents :\n"
        f"{recent_section}"
    )
