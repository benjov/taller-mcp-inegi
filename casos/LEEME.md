# Casos del taller: modificar un plugin de Claude

Tres casos para elegir. En cada uno hay un **plugin de Anthropic sin modificar**, unos **datos** y una **solución** con el plugin ya modificado. La idea es ver cómo está hecho un plugin y cambiarlo para su trabajo: idioma, jurisdicción, ontología, reglas y conectores.

| Caso | Para quién | Plugin original | Datos | Lo que van a construir |
|---|---|---|---|---|
| `competencia/` | Derecho, competencia económica | `law-student` · skill `case-brief` (claude-for-legal) | 3 resoluciones **ficticias** con formato COFECE y PJF, y su ficha correcta (gold) | Una ficha de resolución mexicana, con página y cita en cada dato |
| `regulacion/` | Políticas públicas, derecho administrativo | `regulatory-legal` · skill `policy-diff` (claude-for-legal) | Lineamientos de IA **ficticios** y una política interna **ficticia** | Un análisis de brechas: obligación por obligación, cubierta o no |
| `datos-inegi/` | Economía, datos | `data` · skill `explore-data` (knowledge-work-plugins) | 645 establecimientos **reales** del DENUE en Coyoacán (farmacias y minisupers) | Un perfil de datos que conoce el SCIAN, los estratos y no calcula de memoria |

## Qué es un plugin

Una carpeta de archivos de texto:

```
plugin/
├── .claude-plugin/plugin.json   nombre y descripción
├── .mcp.json                    los conectores que usa (servidores MCP)
└── skills/<nombre>/SKILL.md     instrucciones en markdown: qué hacer, con qué reglas
```

Modificar un plugin es editar esos archivos. No hace falta programar.

## Instalar desde Claude Desktop

En Claude Desktop, con su cuenta de la API: **Personalización → Plugins → Descubrir → Agregar** y el repositorio de GitHub `benjov/taller-mcp-inegi`. Aparece el marketplace `taller-cide` con los seis plugins (original y solución de cada caso). En la terminal: `claude plugin marketplace add benjov/taller-mcp-inegi`.

## Cómo trabajar un caso sin terminal

En Claude Desktop, pestaña de código (`</>`): abran la carpeta del caso y elijan Haiku. Cada carpeta trae la skill original en `.claude/skills/`, así que se usa de inmediato (por ejemplo, `/case-brief datos/R2_COFECE_CNT_farmacias.pdf`). Para modificarla, pídanselo a Claude y aprueben el permiso; luego abran una sesión nueva para que cargue el cambio. Los pasos exactos están en el `LEEME.md` de cada caso.

## Cómo correr un caso con terminal (avanzado)

Necesitan **Claude Code** y su clave de la API de Claude en `ANTHROPIC_API_KEY` (Claude Code les pregunta la primera vez si quieren usarla: digan que sí). Lo que hagan se cobra en su cuenta de la API: agreguen `--model haiku` a cada comando `claude` para gastar menos.

```bash
# macOS o Linux
curl -fsSL https://claude.ai/install.sh | bash
# Windows (PowerShell)
irm https://claude.ai/install.ps1 | iex
```

Luego, dentro de la carpeta del caso:

```bash
cd competencia
claude --plugin-dir plugin          # el original, tal cual
claude --plugin-dir solucion        # la versión modificada
```

Dentro de Claude Code, la skill se llama con `/<nombre-del-plugin>:<skill>`. Cada `LEEME.md` trae los comandos exactos. Después de editar un archivo del plugin, salgan con `/exit` y vuelvan a entrar para que cargue el cambio.

## Origen y licencia

Los plugins originales son de Anthropic: [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) (commit 4a6c651) y [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (commit 93a4bd1), con licencia Apache-2.0 (`LICENSE-APACHE-2.0.txt`). Las carpetas `plugin/` son copias sin cambios del contenido, salvo el nombre en `plugin.json`. Las carpetas `solucion/` son versiones modificadas para este taller, y cada `SKILL.md` lo declara.

## Conector desde la API: `conector_api.py`

Una sola llamada a la API de mensajes con el parámetro `mcp_servers`: Claude se conecta a DeepWiki (servidor MCP público, sin credenciales), elige la herramienta y contesta.

```bash
export ANTHROPIC_API_KEY=sk-ant-...
pip install anthropic
python3 conector_api.py "¿Qué hace la skill case-brief de anthropics/claude-for-legal?"
```

Solo funciona con servidores remotos por HTTPS y solo con herramientas. Para un servidor local, como el del INEGI de la tarea, usen Claude Code.
