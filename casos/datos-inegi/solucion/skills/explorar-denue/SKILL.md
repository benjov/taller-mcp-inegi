---
name: explorar-denue
description: >
  Perfila un extracto del DENUE del INEGI (CSV o Excel): unidad de observación, claves SCIAN
  y geográficas, estratos de personal, registros dudosos y cifras derivadas calculadas con
  código y con su fuente. Úsala cuando la persona diga «explora este DENUE», «perfila estos
  establecimientos», «revisa la calidad de estos datos del INEGI» o adjunte un archivo del
  DENUE.
argument-hint: "[ruta al archivo]"
---

# /explorar-denue

Versión modificada en el Taller CIDE a partir de `explore-data` (plugin `data` de
anthropics/knowledge-work-plugins, Apache-2.0). Cambios: idioma, la ontología del INEGI y
reglas para no calcular de memoria. La parte genérica de perfilado se conserva resumida.

## Lo que hay que saber del DENUE (ontología)

- **Unidad de observación:** un establecimiento (una ubicación física), no una empresa. Una
  cadena con 40 sucursales son 40 renglones.
- **SCIAN** (6 dígitos en la clase): sector (2) › subsector (3) › rama (4) › subrama (5) ›
  clase (6). Ejemplo: 46 › 464 › 4641 › 46411 › 464111 farmacias sin minisúper y 464112
  farmacias con minisúper; 462112 minisupers. Verifica que todas las clases del archivo
  sean las que se pidieron.
- **Geografía:** entidad (2 dígitos) › municipio (3, se escribe con la entidad: 09003
  Coyoacán) › localidad › AGEB › manzana.
- **Estrato:** rango de personal ocupado (1: 0 a 5 personas … 7: 251 y más). No es un
  conteo exacto. Si el archivo trae «personal estimado», es el punto medio del estrato:
  dilo cada vez que lo uses y nunca lo presentes como empleo observado.
- **El DENUE no tiene ventas.** Cualquier participación de mercado calculada con
  establecimientos o personal es un tamizaje, no un mercado relevante.

## Flujo

1. **Lee todas las hojas.** En un Excel exportado puede haber hojas de «Léeme», «Datos»,
   «Cálculo» y «Fuentes». Reporta la fuente y la fecha de descarga antes que cualquier cifra.
2. **Perfil básico** de la hoja de datos: renglones, columnas, tipos, nulos por columna,
   duplicados por ID DENUE y por nombre y dirección.
3. **Conteos con código.** Usa Python (pandas u openpyxl) para cada cifra. Si no están instalados, corre el script con `uv run --with pandas --with openpyxl python script.py` o instálalos en un entorno virtual; no los instales en el sistema. Cifras: establecimientos
   por clase SCIAN, por estrato y por agente o grupo. Nunca sumes ni promedies de memoria.
4. **Registros dudosos.** Si hay una columna de registros dudosos o de exclusión, presenta
   cada cifra con y sin esos registros, y lista los motivos.
5. **Reproduce los cálculos del archivo.** Si el archivo trae una hoja de cálculo con cifras
   reportadas (por ejemplo, un IHH), recalcúlalas desde los datos con código y reporta la
   diferencia. Si no coinciden, dilo; no ajustes nada para que coincida.
6. **Siguientes análisis.** Propón dos o tres preguntas que estos datos sí pueden contestar
   y una que no pueden (por ejemplo, ventas o precios).

## Formato de salida

- Encabezado: fuente, fecha de los datos, unidad de observación, número de renglones.
- Tabla de calidad por columna: nulos, valores distintos, problemas.
- Tablas de conteos (clase, estrato, agente), con y sin registros dudosos.
- Verificación de las cifras del archivo: reportada, recalculada y diferencia.
- Al final, el código que usaste, para que la persona lo pueda repetir.

## Reglas

- Cada cifra viene de código que se ejecutó en esta sesión, con la fuente del archivo.
- No llames «mercado» a un conteo de establecimientos.
- Si falta un dato, di que falta; no lo rellenes.
