# Caso · Regulación: de `policy-diff` a análisis de brechas normativas

**Para:** políticas públicas y derecho administrativo. **Plugin base:** `regulatory-legal` (anthropics/claude-for-legal), skill `policy-diff`.

## Los datos

Dos documentos **ficticios**, escritos para este taller:

- `datos/lineamientos_ia_FICTICIOS_2026.md`: lineamientos para el uso de IA en instituciones públicas de investigación (10 artículos y 2 transitorios).
- `datos/politica_interna_ia_FICTICIA_2025.md`: la política interna de un «Centro de Estudios Ficticios», aprobada antes de los lineamientos.

La pregunta: ¿qué tiene que cambiar el centro para cumplir?

## 1 · Pruébenlo tal cual (5 min)

**En Claude Desktop, sin terminal.** Abran la pestaña de código (`</>`), elijan la carpeta `casos/regulacion` y confíen en ella. Elijan Haiku en el selector de modelo para gastar menos. La skill original ya está en la carpeta (`.claude/skills/policy-diff/`), así que escriban:

```
/policy-diff Compara datos/lineamientos_ia_FICTICIOS_2026.md contra datos/politica_interna_ia_FICTICIA_2025.md
```

Observen: busca un índice de políticas en un perfil que no existe, piensa en el Federal Register y en *matters* de un despacho de EE. UU. La lógica (extraer requisitos, mapearlos, encontrar brechas) sí sirve.

<details><summary>Con terminal (avanzado)</summary>

```bash
cd regulacion
claude --plugin-dir plugin --model haiku
/caso-regulacion:policy-diff Compara datos/lineamientos_ia_FICTICIOS_2026.md contra datos/politica_interna_ia_FICTICIA_2025.md
```

En la terminal pueden modificar `plugin/` y recargar con `/exit` y `claude --plugin-dir plugin`.
</details>

## 2 · Modifíquenlo (15 min)

Pídanle a Claude, en la misma sesión, que modifique `.claude/skills/policy-diff/SKILL.md`. Como está en `.claude/`, les pedirá permiso para editarlo: acepten. Los cambios:

1. **Contexto.** En español y para México: la vigencia se verifica en el DOF; quiten el perfil y los *matter workspaces*; reciban los dos documentos como argumentos.
2. **Ontología de la obligación.** Que cada artículo se descomponga en obligaciones con sujeto, obligación, plazo y condición.
3. **Ontología de la brecha.** Cuatro tipos cerrados: cubierta, parcial, sin cubrir y contradice, con una regla para cada uno. Una regla clave: revisar el **alcance** (¿a quién obliga cada documento?).
4. **Salida.** Una tabla con el artículo de los dos documentos en cada renglón y la fecha límite que imponen los transitorios.
5. **Conectores.** Revisen `plugin/.mcp.json`: Slack y Google Drive. ¿Qué fuente mexicana haría falta? No hay un MCP del DOF: es un buen candidato para su tarea.

## 3 · Revísenlo (5 min)

Abran una sesión nueva en la misma carpeta (**Crear**) para que cargue la skill modificada.

Hay al menos tres brechas que un buen análisis no debe perder. No las anotamos aquí para que las busquen; están en el guion del presentador:

- una de **alcance** (a quién aplica cada documento);
- una obligación periódica que la política **no tiene**;
- una obligación que la política tiene, pero **de forma voluntaria**.

## Solución

En Claude Desktop: **Personalización → Plugins → Descubrir**, marketplace `taller-cide`, instalen «Caso Regulación · solución». En la terminal (avanzado):

```bash
claude --plugin-dir solucion
/caso-regulacion-solucion:brecha-normativa datos/lineamientos_ia_FICTICIOS_2026.md datos/politica_interna_ia_FICTICIA_2025.md
```
