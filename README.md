# Taller: ontologías y servidores MCP para investigación

Material del taller para investigadores del CIDE (7 de diciembre de 2026), con Norma+ como caso de estudio.

- **Guía del taller:** https://benjov.github.io/taller-mcp-inegi/
- **Presentación:** https://benjov.github.io/taller-mcp-inegi/presentacion/ (flechas para avanzar, F para pantalla completa)
- **Servidor MCP:** [`servidor_inegi.py`](servidor_inegi.py)

## El servidor

Un servidor MCP de un solo archivo sobre dos API públicas del INEGI: el DENUE y el Banco de Indicadores. Tiene cuatro herramientas: `ontologia`, `buscar_establecimientos`, `contar_establecimientos` y `serie_indicador`. Cada respuesta trae la cifra, la consulta exacta (sin el token), una cita y una nota metodológica.

```bash
# 1. Tokens gratuitos del INEGI
#    DENUE:        https://www.inegi.org.mx/servicios/api_denue.html
#    Indicadores:  https://www.inegi.org.mx/servicios/api-indicadores/

# 2. Descarga y prueba (requiere uv: https://docs.astral.sh/uv/)
mkdir -p ~/taller_inegi && cd ~/taller_inegi
curl -O https://benjov.github.io/taller-mcp-inegi/servidor_inegi.py
INEGI_TOKEN_DENUE=tu-token INEGI_TOKEN_INDICADORES=tu-token uv run servidor_inegi.py --probar
```

Para conectarlo a Claude Desktop o a Claude Code, sigan el paso 3 de la guía.

Usa la biblioteca `mcp` 2.x (`MCPServer`; en la versión 1.x se llamaba `FastMCP`).

## Uso

Material libre para uso académico. Los datos del INEGI se consultan en vivo con el token de cada quien. Norma+: https://normaplus.ai
