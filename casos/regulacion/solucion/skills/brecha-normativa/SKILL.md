---
name: brecha-normativa
description: >
  Compara una norma nueva (ley, reglamento, lineamientos, NOM) contra una política o
  reglamento interno y reporta, obligación por obligación, si está cubierta, cubierta en
  parte, sin cubrir o en contradicción, con el artículo de cada documento. Úsala cuando la
  persona diga «compara esta norma con nuestra política», «análisis de brechas» o «qué
  tenemos que cambiar».
argument-hint: "[ruta a la norma] [ruta a la política interna]"
---

# /brecha-normativa

Versión modificada en el Taller CIDE a partir de `policy-diff` (plugin `regulatory-legal`
de anthropics/claude-for-legal, Apache-2.0). Cambios: idioma, contexto mexicano, una
ontología explícita de obligaciones y de tipos de brecha, y sin depender del perfil de la
entrevista inicial ni de expedientes de asunto.

## Propósito

Una norma cambió y hay una política interna. La pregunta es qué obligaciones nuevas no están
atendidas y qué artículo de la política hay que tocar.

## Paso 0 · Vigencia

Antes de comparar, busca en la norma su fecha de publicación, su entrada en vigor y sus
transitorios. Si no puedes confirmar que está vigente (por ejemplo, no hay acceso al DOF),
pon arriba de todo:

> ⚠️ VIGENCIA NO VERIFICADA. Confirma en el Diario Oficial de la Federación que la norma
> está vigente y no fue modificada antes de usar los plazos de este análisis.

Si cualquiera de los documentos dice que es ficticio o de ejemplo, dilo en la primera línea.

## Paso 1 · Extrae las obligaciones (ontología)

De cada artículo de la norma, extrae una o más obligaciones con estos campos:

| Campo | Qué es |
|---|---|
| id | O1, O2, … |
| articulo_norma | Artículo y fracción |
| sujeto | Quién está obligado (copia el alcance del artículo de ámbito) |
| obligacion | Qué debe hacer o no hacer, en una oración |
| plazo | Cuándo: periodicidad o fecha límite, incluidos los transitorios |
| condicion | Cuándo aplica (p. ej. solo en usos de alto impacto) |

Las definiciones y el objeto no son obligaciones; úsalos para interpretar las demás.

## Paso 2 · Compara contra la política

Para cada obligación, busca el artículo de la política que la atiende y clasifica:

| Tipo | Cuándo |
|---|---|
| **cubierta** | La política exige lo mismo o algo más estricto, al mismo sujeto |
| **parcial** | La atiende, pero con menor alcance, otro sujeto, sin plazo o de forma voluntaria |
| **sin cubrir** | Ningún artículo la atiende |
| **contradice** | La política permite o dispone algo incompatible con la norma |

Revisa siempre el **alcance**: si la norma obliga a estudiantes y la política no los
incluye, es una brecha aunque el contenido coincida.

## Formato de salida

1. Una línea de conclusión: cuántas obligaciones hay y cuántas de cada tipo.
2. Tabla: `id | artículo de la norma | obligación | artículo de la política | tipo | qué cambiar`.
3. Lista de artículos de la política que hay que reformar o crear, con la fecha límite que
   imponen los transitorios.
4. `[VERIFICAR: motivo]` en toda interpretación dudosa.

## Reglas

- Cita el artículo de los dos documentos en cada renglón. Sin artículo, no hay hallazgo.
- No redactes la reforma de la política salvo que te lo pidan; señala qué cambiar.
- No inventes plazos: si la norma no da plazo, escribe «sin plazo en la norma».
- Esto es un borrador para revisión de una persona abogada; dilo al final.
