# Caso · Datos del INEGI: de `explore-data` a un perfil del DENUE

**Para:** economía y análisis de datos. **Plugin base:** `data` (anthropics/knowledge-work-plugins), skill `explore-data`.

## Los datos

`datos/denue_coyoacan_farmacias_minisupers.xlsx`: **645 establecimientos reales** del DENUE (INEGI) en el municipio de Coyoacán (09003), de las clases SCIAN 464111 (farmacias sin minisúper), 464112 (farmacias con minisúper) y 462112 (minisupers). Datos descargados el 7-dic-2026.

El archivo es una exportación de Norma+ Econ y tiene cuatro hojas: **Léeme**, **Datos** (un renglón por establecimiento, con estrato, personal estimado, grupo comercial y registro dudoso), **Cálculo** (participaciones e IHH con fórmulas) y **Fuentes**. Fuente: INEGI, Directorio Estadístico Nacional de Unidades Económicas.

## 1 · Pruébenlo tal cual (5 min)

**En Claude Desktop, sin terminal.** Abran la pestaña de código (`</>`), elijan la carpeta `casos/datos-inegi` y confíen en ella. Elijan Haiku en el selector de modelo para gastar menos. La skill original ya está en la carpeta (`.claude/skills/explore-data/`), así que escriban:

```
/explore-data datos/denue_coyoacan_farmacias_minisupers.xlsx
```

Observen: hace un perfil genérico y competente, pero no sabe qué es un estrato, puede tratar el personal estimado como empleo observado y su `.mcp.json` apunta a Snowflake, BigQuery y otros almacenes de datos.

<details><summary>Con terminal (avanzado)</summary>

```bash
cd datos-inegi
claude --plugin-dir plugin --model haiku
/caso-datos-inegi:explore-data datos/denue_coyoacan_farmacias_minisupers.xlsx
```

En la terminal pueden modificar `plugin/` y recargar con `/exit` y `claude --plugin-dir plugin`.
</details>

## 2 · Modifíquenlo (15 min)

Pídanle a Claude, en la misma sesión, que modifique `.claude/skills/explore-data/SKILL.md`. Como está en `.claude/`, les pedirá permiso para editarlo: acepten. Lo que hay que agregar:

1. **Ontología del DENUE.** La unidad es el establecimiento, no la empresa. Jerarquía del SCIAN (sector › subsector › rama › subrama › clase). Claves geográficas. El estrato es un rango, el personal estimado es su punto medio y el DENUE no tiene ventas.
2. **Regla de cálculo.** Toda cifra se calcula con código (Python) que se ejecuta en la sesión; nada de memoria.
3. **Registros dudosos.** Si el archivo los marca, cada cifra se reporta con y sin ellos.
4. **Verificación.** Recalcular desde «Datos» las cifras de la hoja «Cálculo» (IHH por establecimientos y por personal) y reportar la diferencia.
5. **Conectores.** En `plugin/.mcp.json`, quiten los almacenes de datos. El conector natural aquí es un servidor MCP del INEGI: la solución incluye uno (ver «Tarea»).

## 3 · Revísenlo (5 min)

Abran una sesión nueva en la misma carpeta (**Crear**) para que cargue la skill modificada.

¿El IHH recalculado coincide con el de la hoja «Cálculo» (410 por establecimientos y 727 por personal estimado)? ¿El plugin dice que es un tamizaje y no un mercado relevante?

## Solución

En Claude Desktop: **Personalización → Plugins → Descubrir**, marketplace `taller-cide`, instalen «Caso Datos del INEGI · solución». En la terminal (avanzado):

```bash
claude --plugin-dir solucion
/caso-datos-inegi-solucion:explorar-denue datos/denue_coyoacan_farmacias_minisupers.xlsx
```

## Tarea: su propio conector

`solucion/.mcp.json` conecta el servidor MCP del INEGI (`solucion/servidor_inegi.py`), que consulta en vivo el DENUE y el Banco de Indicadores. Para usarlo necesitan [uv](https://docs.astral.sh/uv/) y dos tokens gratuitos del INEGI, como variables de entorno antes de abrir Claude Code:

```bash
export INEGI_TOKEN_DENUE=…          # https://www.inegi.org.mx/servicios/api_denue.html
export INEGI_TOKEN_INDICADORES=…    # https://www.inegi.org.mx/servicios/api-indicadores/
claude --plugin-dir solucion
```

Leer ese archivo y agregarle una herramienta propia es la tarea del taller. Las instrucciones completas están en la guía.
