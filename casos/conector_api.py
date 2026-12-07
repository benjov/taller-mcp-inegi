# /// script
# requires-python = ">=3.10"
# dependencies = ["anthropic"]
# ///
"""Conector MCP desde la API de Claude: una sola llamada a la API de mensajes.

Claude se conecta a un servidor MCP remoto (aquí DeepWiki, público y sin credenciales),
decide qué herramienta llamar y contesta. Ustedes no escriben un cliente MCP.

Uso:
    export ANTHROPIC_API_KEY=sk-ant-...
    uv run conector_api.py
    uv run conector_api.py "¿Qué hace la skill policy-diff de anthropics/claude-for-legal?"

Límites del conector: solo servidores remotos por HTTPS (no los locales por stdio) y solo
herramientas. Para un servidor local, como el de la tarea, usen Claude Code.
"""
import sys

import anthropic

PREGUNTA = sys.argv[1] if len(sys.argv) > 1 else (
    "¿Qué plugins tiene el repositorio anthropics/claude-for-legal? "
    "Lista sus nombres y di de qué archivo sale la lista."
)

cliente = anthropic.Anthropic()  # lee ANTHROPIC_API_KEY

respuesta = cliente.beta.messages.create(
    model="claude-haiku-5-5",  # el más barato; cámbienlo por claude-sonnet-5-5 si quieren
    max_tokens=4000,
    messages=[{"role": "user", "content": PREGUNTA}],
    mcp_servers=[
        {
            "type": "url",
            "url": "https://mcp.deepwiki.com/mcp",
            "name": "deepwiki",
            # "authorization_token": "...",  # solo si el servidor pide credenciales
        }
    ],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "deepwiki"}],
    betas=["mcp-client-2025-11-20"],
)

if respuesta.stop_reason == "refusal":
    sys.exit("Claude declinó la solicitud.")

for bloque in respuesta.content:
    if bloque.type == "mcp_tool_use":
        print(f"→ Herramienta: {bloque.server_name}.{bloque.name}({bloque.input})\n")
    elif bloque.type == "mcp_tool_result":
        print(f"← Resultado{' con error' if bloque.is_error else ''} recibido\n")
    elif bloque.type == "text":
        print(bloque.text)

u = respuesta.usage
print(f"\n[tokens: {u.input_tokens} de entrada, {u.output_tokens} de salida]")
