# server.py

import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from tools import get_disk_usage, get_system_info, summarize_work_folder


app = Server("mon-serveur-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    Déclare les outils disponibles pour le client MCP.
    Ces outils pourront être vus et appelés par Claude Desktop ou Cursor.
    """
    return [
        Tool(
            name="get_disk_usage",
            description="Calcule la taille totale d'un dossier en mégaoctets.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin local du dossier à analyser.",
                    }
                },
                "required": ["path"],
            },
        ),
        Tool(
            name="get_system_info",
            description="Renvoie des informations simples sur le système local.",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": [],
            },
        ),
        Tool(
            name="summarize_work_folder",
            description="Analyse un dossier de travail et renvoie les fichiers récents ainsi que quelques statistiques.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin local du dossier de travail.",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Nombre maximum de fichiers récents à afficher.",
                        "default": 5,
                    },
                },
                "required": ["path"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Exécute l'outil demandé par le client MCP.
    Les erreurs sont capturées pour éviter que le serveur ne crashe.
    """
    try:
        if name == "get_disk_usage":
            result = get_disk_usage(arguments["path"])

        elif name == "get_system_info":
            result = get_system_info()

        elif name == "summarize_work_folder":
            result = summarize_work_folder(
                path=arguments["path"],
                limit=arguments.get("limit", 5),
            )

        else:
            result = f"Erreur : outil inconnu '{name}'."

    except Exception as exc:
        result = f"Erreur lors de l'exécution de l'outil '{name}' : {exc}"

    return [TextContent(type="text", text=str(result))]


async def main():
    """
    Lance le serveur MCP en mode stdio.
    Ce mode est celui utilisé par Claude Desktop et Cursor.
    """
    async with stdio_server() as streams:
        await app.run(
            streams[0],
            streams[1],
            app.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())
