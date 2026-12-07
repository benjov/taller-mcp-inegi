# Taller: ontologías, conectores y plugins de Claude para investigación

Material del taller para investigadores del CIDE (7 de diciembre de 2026), con Norma+ como caso de estudio.

- **Guía del taller:** https://benjov.github.io/taller-mcp-inegi/
- **Presentación:** https://benjov.github.io/taller-mcp-inegi/presentacion/ (flechas para avanzar, F para pantalla completa)
- **Casos:** [`casos/`](casos/) o [`casos.zip`](https://benjov.github.io/taller-mcp-inegi/casos.zip)
- **Tarea, servidor MCP del INEGI:** [`servidor_inegi.py`](servidor_inegi.py)

## Casos: modificar un plugin de Claude

Tres casos para elegir. Cada uno trae un plugin de Anthropic sin modificar, datos, un `LEEME.md` con el reto y una solución. Detalle en [`casos/LEEME.md`](casos/LEEME.md).

| Caso | Plugin original | Datos |
|---|---|---|
| [`competencia`](casos/competencia) | `law-student` · `case-brief` | 3 resoluciones ficticias con formato COFECE y PJF, con su ficha correcta |
| [`regulacion`](casos/regulacion) | `regulatory-legal` · `policy-diff` | Lineamientos de IA y una política interna, ficticios |
| [`datos-inegi`](casos/datos-inegi) | `data` · `explore-data` | 645 establecimientos reales del DENUE (INEGI) en Coyoacán |

```bash
curl -fsSL https://claude.ai/install.sh | bash      # Claude Code
curl -LO https://benjov.github.io/taller-mcp-inegi/casos.zip && unzip casos.zip
cd casos/competencia && claude --plugin-dir plugin
```

Los plugins originales son de [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) y [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), con licencia Apache-2.0 (`casos/LICENSE-APACHE-2.0.txt`). Las carpetas `solucion/` son versiones modificadas para este taller.

## Tarea: el servidor MCP del INEGI

Un servidor MCP de un solo archivo sobre el DENUE y el Banco de Indicadores, con cuatro herramientas: `ontologia`, `buscar_establecimientos`, `contar_establecimientos` y `serie_indicador`. Cada respuesta trae la cifra, la consulta exacta (sin el token), una cita y una nota metodológica.

```bash
# Tokens gratuitos: https://www.inegi.org.mx/servicios/api_denue.html y https://www.inegi.org.mx/servicios/api-indicadores/
mkdir -p ~/taller_inegi && cd ~/taller_inegi
curl -O https://benjov.github.io/taller-mcp-inegi/servidor_inegi.py
INEGI_TOKEN_DENUE=tu-token INEGI_TOKEN_INDICADORES=tu-token uv run servidor_inegi.py --probar
```

Usa la biblioteca `mcp` 2.x (`MCPServer`; en la versión 1.x se llamaba `FastMCP`).

## Uso

Material libre para uso académico. Los documentos de los casos `competencia` y `regulacion` son ficticios. Los datos del DENUE son del INEGI. Norma+: https://normaplus.ai
