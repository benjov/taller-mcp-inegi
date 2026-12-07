# Caso · Competencia económica: de `case-brief` a ficha de resolución

**Para:** derecho y competencia económica. **Plugin base:** `law-student` (anthropics/claude-for-legal), skill `case-brief`.

## Los datos

En `datos/` hay tres resoluciones **ficticias**, escritas con el formato de la COFECE y del PJF (agentes, expedientes y cifras inventados):

- `R1_COFECE_PMR_lacteos.pdf`: investigación por práctica monopólica relativa, con multa.
- `R2_COFECE_CNT_farmacias.pdf`: concentración autorizada con condiciones, con voto en contra.
- `R3_PJF_JD_amparo_lacteos.pdf`: amparo contra R1; se concede solo respecto de la multa.

`gold_info_general.csv` trae la ficha correcta de cada una, para evaluar lo que produzca su plugin.

## 1 · Pruébenlo tal cual (5 min)

**En Claude Desktop, sin terminal.** Abran la pestaña de código (`</>`), elijan la carpeta `casos/competencia` y confíen en ella. Elijan Haiku en el selector de modelo para gastar menos. La skill original ya está en la carpeta (`.claude/skills/case-brief/`), así que escriban:

```
/case-brief datos/R2_COFECE_CNT_farmacias.pdf
```

Observen: está en inglés, pensado para estudiantes de derecho de EE. UU., pide un perfil que no existe y tiene una regla dura de **no** hacer el resumen por ustedes. Es un buen plugin, para otro propósito.

<details><summary>Con terminal (avanzado)</summary>

```bash
cd competencia
claude --plugin-dir plugin --model haiku
/caso-competencia:case-brief datos/R2_COFECE_CNT_farmacias.pdf
```

En la terminal pueden modificar `plugin/` y recargar con `/exit` y `claude --plugin-dir plugin`.
</details>

## 2 · Modifíquenlo (15 min)

Pídanle a Claude, en la misma sesión de Desktop, que modifique `.claude/skills/case-brief/SKILL.md`. Como el archivo está en `.claude/`, les pedirá permiso para editarlo: acepten.

> Modifica .claude/skills/case-brief/SKILL.md para que…

Cuatro cambios, en orden:

1. **Propósito y jurisdicción.** En español, para resoluciones mexicanas de competencia (COFECE, CFC, CNA y PJF). Quiten la carga del perfil y la regla «don't brief it for me».
2. **Ontología.** Cambien la plantilla del brief (Facts, Issue, Holding…) por los campos de una ficha: expediente, autoridad, tipo de procedimiento, fecha, agentes, mercado, sentido, multa, monto de la operación, votación, artículos y cadena procesal. Den una lista cerrada de valores para el sentido.
3. **Reglas de evidencia.** Cada campo con página y cita literal; «no consta» si no aparece; no confundir monto de operación con multa; el sentido sale de los resolutivos.
4. **Conectores.** Abran `plugin/.mcp.json`: CourtListener y Descrybe son fuentes de EE. UU. Quítenlas. Aquí iría una fuente mexicana; en la demo vieron Norma+ cumpliendo ese papel.

Si quieren, renombren la carpeta de la skill (por ejemplo, `ficha-resolucion`) y el `name:` de su encabezado.

## 3 · Evalúenlo (5 min)

Abran una sesión nueva en la misma carpeta (**Crear**), para que cargue la skill modificada, y pidan la ficha de las tres resoluciones. Luego:

> Compara tus fichas con datos/gold_info_general.csv campo por campo.

¿Dónde falla? ¿El amparo de R3 quedó como una anulación completa o solo de la multa? Eso es lo que distingue una ficha útil de un resumen.

## Solución

En Claude Desktop: **Personalización → Plugins → Descubrir**, marketplace `taller-cide`, instalen «Caso Competencia · solución». En la terminal (avanzado):

`solucion/` tiene una versión modificada (skill `ficha-resolucion`):

```bash
claude --plugin-dir solucion
/caso-competencia-solucion:ficha-resolucion datos/R2_COFECE_CNT_farmacias.pdf
```

En la prueba del 6-dic-2026 con Claude Haiku, la ficha de R2 coincidió con el gold en todos los campos y marcó como «no consta» la multa, que no existe.
