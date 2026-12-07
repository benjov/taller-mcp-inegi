---
name: ficha-resolucion
description: >
  Elabora la ficha estructurada de una resolución o sentencia mexicana de competencia
  económica (COFECE, CFC, CNA o Poder Judicial), con página y cita literal para cada dato.
  Úsala cuando la persona diga «haz la ficha de», «extrae los datos de esta resolución»,
  «ficha del expediente» o adjunte una resolución en PDF.
argument-hint: "[ruta al PDF o texto de la resolución]"
---

# /ficha-resolucion

Versión modificada en el Taller CIDE a partir de `case-brief` (plugin `law-student` de
anthropics/claude-for-legal, Apache-2.0). Cambios: idioma, jurisdicción, ontología de la
ficha y reglas de evidencia. Ya no depende del perfil de la entrevista inicial.

## Propósito

Convertir un documento en un renglón de datos verificable. La ficha sirve para contar y
comparar resoluciones, no para resumirlas: cada dato lleva la página y las palabras exactas
de donde salió.

## Antes de empezar

1. Lee el documento completo. Si es PDF, extrae el texto por página y conserva el número
   de página de cada fragmento.
2. Identifica las tres zonas: **resultandos** (antecedentes y hechos), **considerandos**
   (razonamiento) y **resolutivos** o **puntos resolutivos** (la decisión). El sentido y la
   multa salen de los resolutivos; si el considerando dice otra cosa, manda el resolutivo y
   lo señalas.

## La ficha (ontología)

| Campo | Qué es | Valores |
|---|---|---|
| expediente | Número del expediente tal como aparece | texto |
| autoridad | Quién resuelve | COFECE · CFC · CNA · juzgado o tribunal (con su nombre) |
| tipo_procedimiento | Clase de asunto | CNT concentración notificada · VCN concentración no notificada · IO investigación de oficio · PMR práctica monopólica relativa · PMA absoluta · JD juicio de amparo · RR recurso de revisión |
| fecha_resolucion | Fecha de la resolución o sentencia | AAAA-MM-DD |
| agentes | Agentes económicos involucrados | lista, con su forma social |
| mercado | Mercado como lo redactó la autoridad | texto literal |
| sentido | Qué se decidió | autorización · autorización con condiciones · objeción · sanción · cierre · amparo concedido · negado · sobreseído (y respecto de qué) |
| multa_mxn | Multa impuesta | número en pesos, sin redondear; «no consta» si no hay |
| monto_operacion_mxn | Valor de la operación notificada | número; no es una multa |
| votacion | Cómo votó el Pleno | unanimidad · mayoría (con votos en contra) |
| articulos | Fundamentos principales | lista de artículos con su ley |
| cadena_procesal | Relación con otros documentos | impugna a · es impugnada por · se dicta en cumplimiento de · ninguna conocida |

## Reglas de evidencia

- **Cada campo lleva página y cita literal** de 5 a 25 palabras. Sin cita, el campo queda
  como «no consta».
- **No infieras.** Si la fecha, la multa o la votación no aparecen, escribe «no consta».
  Una ficha con huecos honestos vale más que una completa e inventada.
- **Cifras exactas**, como aparecen en el documento. No confundas el monto de la operación
  con una multa ni sumes multas de distintos agentes sin decirlo.
- **Amparo:** identifica el acto reclamado, qué resolución impugna (expediente) y respecto
  de qué se concede. Un amparo concedido «solo respecto de la multa» no anula la resolución
  completa: dilo así en `cadena_procesal`.
- Marca con `[VERIFICAR: motivo]` todo lo que dependa de una lectura dudosa.

## Formato de salida

1. Tabla con los doce campos: `campo | valor | página | cita`.
2. Una línea con lo que quedó como «no consta».
3. Lista de `[VERIFICAR]`, si hay.

Si en la carpeta existe `datos/gold_info_general.csv` y la persona pide evaluar la ficha,
compara campo por campo contra el renglón del mismo documento y reporta aciertos y
diferencias en una tabla. No corrijas la ficha para que coincida: reporta.

## Lo que esta skill no hace

- No valora si la resolución es correcta ni opina sobre el caso.
- No busca otros expedientes: si la ficha menciona una cadena procesal, la deja indicada
  para que alguien la verifique en la fuente.
