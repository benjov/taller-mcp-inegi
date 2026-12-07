# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2,<3", "httpx>=0.27"]
# ///
"""Servidor MCP mínimo sobre las API del INEGI (DENUE e Indicadores).

Taller CIDE · Norma+ como caso de estudio. Material libre para uso académico.

Tres ideas de diseño, las mismas que usa Norma+:
  1. La herramienta calcula; el modelo no. Los conteos y resúmenes salen de aquí.
  2. Cada respuesta trae su fuente, la consulta exacta (sin token) y una nota metodológica.
  3. Una ontología pequeña (SCIAN, entidades, estratos, indicadores) le dice al modelo
     qué claves existen, para que no las invente.

Tokens (gratuitos, se piden con un correo):
  DENUE:        https://www.inegi.org.mx/servicios/api_denue.html
  Indicadores:  https://www.inegi.org.mx/servicios/api-indicadores/
Se pasan como variables de entorno INEGI_TOKEN_DENUE e INEGI_TOKEN_INDICADORES.

Ejecutar:  uv run servidor_inegi.py          (uv instala mcp y httpx solo)
      o:   pip install "mcp>=2,<3" httpx && python servidor_inegi.py
"""
from __future__ import annotations

import logging
import os
from collections import Counter
from datetime import date

import httpx
from mcp.server.mcpserver import MCPServer  # en mcp 1.x se llamaba FastMCP

DENUE = "https://www.inegi.org.mx/app/api/denue/v1/consulta"
logging.getLogger("httpx").setLevel(logging.WARNING)  # no escribir el token en los registros
INDICADORES = "https://www.inegi.org.mx/app/api/indicadores/desarrolladores/jsonxml"

# ---------------------------------------------------------------------------
# Ontología mínima. En Norma+ esta pieza es una taxonomía de cientos de nodos;
# aquí basta con que el modelo sepa qué claves son válidas y cómo se anidan.
# ---------------------------------------------------------------------------
ONTOLOGIA = {
    "scian_sectores": {
        "11": "Agricultura, cría y explotación de animales, aprovechamiento forestal, pesca y caza",
        "21": "Minería",
        "22": "Generación, transmisión y distribución de energía eléctrica, agua y gas",
        "23": "Construcción",
        "31": "Industrias manufactureras (31-33)",
        "43": "Comercio al por mayor",
        "46": "Comercio al por menor",
        "48": "Transportes, correos y almacenamiento (48-49)",
        "51": "Información en medios masivos",
        "52": "Servicios financieros y de seguros",
        "53": "Servicios inmobiliarios y de alquiler de bienes muebles e intangibles",
        "54": "Servicios profesionales, científicos y técnicos",
        "55": "Corporativos",
        "56": "Servicios de apoyo a los negocios y manejo de residuos",
        "61": "Servicios educativos",
        "62": "Servicios de salud y de asistencia social",
        "71": "Servicios de esparcimiento culturales y deportivos",
        "72": "Servicios de alojamiento temporal y de preparación de alimentos y bebidas",
        "81": "Otros servicios excepto actividades gubernamentales",
        "93": "Actividades legislativas, gubernamentales, de impartición de justicia",
    },
    "scian_niveles": "sector 2 dígitos > subsector 3 > rama 4 > subrama 5 > clase 6. "
    "Ejemplo: 46 comercio al por menor > 464 salud > 4641 > 46411 > "
    "464111 farmacias sin minisúper / 464112 farmacias con minisúper.",
    "scian_clases_ejemplo": {
        "461110": "Comercio al por menor en tiendas de abarrotes, ultramarinos y misceláneas",
        "462111": "Comercio al por menor en supermercados",
        "462112": "Comercio al por menor en minisupers",
        "464111": "Farmacias sin minisúper",
        "464112": "Farmacias con minisúper",
        "468411": "Comercio al por menor de gasolina y diesel",
    },
    "entidades": {
        "01": "Aguascalientes", "02": "Baja California", "03": "Baja California Sur",
        "04": "Campeche", "05": "Coahuila", "06": "Colima", "07": "Chiapas",
        "08": "Chihuahua", "09": "Ciudad de México", "10": "Durango", "11": "Guanajuato",
        "12": "Guerrero", "13": "Hidalgo", "14": "Jalisco", "15": "México",
        "16": "Michoacán", "17": "Morelos", "18": "Nayarit", "19": "Nuevo León",
        "20": "Oaxaca", "21": "Puebla", "22": "Querétaro", "23": "Quintana Roo",
        "24": "San Luis Potosí", "25": "Sinaloa", "26": "Sonora", "27": "Tabasco",
        "28": "Tamaulipas", "29": "Tlaxcala", "30": "Veracruz", "31": "Yucatán",
        "32": "Zacatecas",
    },
    "area_geografica_denue": "0 = país; 2 dígitos = entidad; 5 = entidad + municipio "
    "(p. ej. 09015 Cuauhtémoc); 9 = localidad. Varias separadas por coma.",
    "estratos_denue": {
        "1": "0 a 5 personas", "2": "6 a 10", "3": "11 a 30", "4": "31 a 50",
        "5": "51 a 100", "6": "101 a 250", "7": "251 y más",
    },
    # EJERCICIO: agrega aquí los indicadores de tu investigación. El identificador
    # se obtiene en el Constructor de consultas del INEGI (Banco de Indicadores o BIE).
    "indicadores": {
        "1002000001": {"nombre": "Población total", "fuente": "BISE"},
    },
    "lugares_ejemplo": {
        "Santa Fe, CDMX": {"latitud": 19.366, "longitud": -99.262},
        "Zócalo, CDMX": {"latitud": 19.4326, "longitud": -99.1332},
        "Coyoacán centro, CDMX": {"latitud": 19.35, "longitud": -99.162},
    },
}

mcp = MCPServer(
    "inegi",
    instructions=(
        "Consultas al DENUE y al Banco de Indicadores del INEGI. Reglas: "
        "1) Llama a `ontologia` si no conoces una clave SCIAN, de entidad o de indicador; no inventes claves. "
        "2) No calcules cifras por tu cuenta: usa lo que devuelven las herramientas. "
        "3) Acompaña cada cifra con la `cita` y la `nota` que trae la respuesta. "
        "4) El DENUE cuenta establecimientos, no ventas ni empleo exacto: dilo. "
        "5) Si falta un dato o la herramienta da error, dilo; no lo rellenes."
    ),
)


class ErrorINEGI(Exception):
    pass


def _token(variable: str) -> str:
    valor = os.environ.get(variable, "").strip()
    if not valor:
        raise ErrorINEGI(f"Falta la variable de entorno {variable} con tu token del INEGI.")
    return valor


def _consultar(url: str, token: str) -> object:
    """GET a la API. El INEGI responde 200 aun con errores, así que se revisa el cuerpo."""
    try:
        r = httpx.get(url, timeout=40, follow_redirects=True)
    except httpx.HTTPError as e:
        raise ErrorINEGI("No se pudo conectar con el INEGI: " + str(e).replace(token, "[TU_TOKEN]")) from e
    texto = r.text.strip().replace(token, "[TU_TOKEN]")
    if r.status_code != 200:
        raise ErrorINEGI(f"El INEGI respondió {r.status_code}: {texto[:200]}")
    if "no autorizado" in texto[:80].lower():
        raise ErrorINEGI("Token no válido. Revisa que copiaste el token correcto para esta API.")
    try:
        datos = r.json()
    except ValueError:
        raise ErrorINEGI(f"Respuesta no reconocida del INEGI: {texto[:200]}")
    if isinstance(datos, str):
        raise ErrorINEGI(datos)
    if isinstance(datos, list) and datos and isinstance(datos[0], str):
        raise ErrorINEGI("; ".join(datos))
    return datos


def _sin_token(url: str, token: str) -> str:
    return url.replace(token, "[TU_TOKEN]")


def _error(e: Exception) -> dict:
    return {"error": str(e), "como_presentar": "Explica el error; no inventes el dato que faltó."}


@mcp.tool()
def ontologia() -> dict:
    """Claves válidas: sectores y clases SCIAN, entidades, estratos del DENUE, indicadores
    conocidos y lugares de ejemplo con coordenadas. Llamar primero si no conoces una clave."""
    return ONTOLOGIA


@mcp.tool()
def buscar_establecimientos(que: str, latitud: float, longitud: float, radio_m: int = 500) -> dict:
    """Establecimientos del DENUE en un radio (máximo 5,000 m) alrededor de un punto.
    `que`: palabras a buscar (p. ej. "farmacia", "escuela") o "todos".
    Devuelve el total, conteos por clase de actividad y por estrato, y hasta 15 ejemplos."""
    try:
        token = _token("INEGI_TOKEN_DENUE")
        radio = max(1, min(int(radio_m), 5000))
        url = f"{DENUE}/Buscar/{que.strip() or 'todos'}/{latitud},{longitud}/{radio}/{token}"
        filas = _consultar(url, token) or []
    except ErrorINEGI as e:
        return _error(e)
    filas = [f for f in filas if isinstance(f, dict)] if isinstance(filas, list) else []
    hoy = date.today().isoformat()
    return {
        "total_establecimientos": len(filas),
        "por_clase_actividad": dict(Counter(f.get("Clase_actividad", "") for f in filas).most_common(10)),
        "por_estrato": dict(Counter(f.get("Estrato", "") for f in filas).most_common()),
        "ejemplos": [
            {k: f.get(k) for k in ("Id", "Nombre", "Clase_actividad", "Estrato", "Calle", "Latitud", "Longitud")}
            for f in filas[:15]
        ],
        "consulta": _sin_token(url, token),
        "cita": f"[INEGI, DENUE, consulta del {hoy}](https://www.inegi.org.mx/app/mapa/denue/)",
        "nota": "El DENUE registra establecimientos, no ventas. El estrato es un rango de personal "
        "ocupado. La búsqueda por palabra es literal: revisa que las clases encontradas sean las que buscabas.",
    }


@mcp.tool()
def contar_establecimientos(actividad: str = "0", area: str = "0", estrato: str = "0") -> dict:
    """Cuenta establecimientos del DENUE por actividad SCIAN (2 a 6 dígitos; 0 = todas),
    área geográfica (0 = país, 2 dígitos entidad, 5 municipio, 9 localidad) y estrato
    (0 = todos, 1 a 7). Acepta varias claves separadas por coma en actividad y área."""
    try:
        token = _token("INEGI_TOKEN_DENUE")
        url = f"{DENUE}/Cuantificar/{actividad}/{area}/{estrato}/{token}"
        filas = _consultar(url, token) or []
    except ErrorINEGI as e:
        return _error(e)
    if isinstance(filas, dict):
        filas = [filas]
    filas = [f for f in filas if isinstance(f, dict)] if isinstance(filas, list) else []
    renglones = [
        {"actividad": f.get("AE"), "area": f.get("AG"), "total": int(float(f.get("Total") or 0))}
        for f in filas
    ]
    hoy = date.today().isoformat()
    return {
        "renglones": renglones,
        "suma": sum(r["total"] for r in renglones),
        "consulta": _sin_token(url, token),
        "cita": f"[INEGI, DENUE, consulta del {hoy}](https://www.inegi.org.mx/app/mapa/denue/)",
        "nota": "Conteo de establecimientos activos en el DENUE a la fecha de consulta. "
        "Si una clave se repite o se anida (p. ej. 46 y 464), la suma cuenta dos veces.",
    }


@mcp.tool()
def serie_indicador(id_indicador: str, area: str = "00", fuente: str = "BISE",
                    solo_reciente: bool = False, ultimos: int = 12) -> dict:
    """Serie de un indicador del Banco de Indicadores del INEGI.
    `id_indicador`: clave numérica (ver `ontologia` o el Constructor de consultas del INEGI).
    `area`: "00" nacional; para otras áreas, la clave que muestra el Constructor de consultas.
    `fuente`: "BISE" (Banco de Indicadores) o "BIE" (Banco de Información Económica)."""
    try:
        token = _token("INEGI_TOKEN_INDICADORES")
        fuente = "BIE" if fuente.upper().startswith("BIE") else "BISE"
        reciente = "true" if solo_reciente else "false"
        url = (f"{INDICADORES}/INDICATOR/{id_indicador}/es/{area}/{reciente}/"
               f"{fuente}/2.0/{token}?type=json")
        datos = _consultar(url, token)
    except ErrorINEGI as e:
        return _error(e)
    series = (datos or {}).get("Series") or []
    if not series:
        return _error(ErrorINEGI("El INEGI no devolvió series para esa clave y área."))
    s = series[0]
    obs = []
    for o in s.get("OBSERVATIONS") or []:
        valor = o.get("OBS_VALUE")
        obs.append({"periodo": o.get("TIME_PERIOD"),
                    "valor": float(valor) if valor not in (None, "") else None})
    obs.sort(key=lambda o: str(o["periodo"]))
    conocido = ONTOLOGIA["indicadores"].get(str(id_indicador), {})
    return {
        "indicador": id_indicador,
        "nombre": conocido.get("nombre", "(no está en la ontología: agrégalo)"),
        "observaciones": obs[-max(1, ultimos):],
        "total_observaciones": len(obs),
        "clave_unidad": s.get("UNIT"),
        "clave_frecuencia": s.get("FREQ"),
        "ultima_actualizacion": s.get("LASTUPDATE"),
        "consulta": _sin_token(url, token),
        "cita": f"[INEGI, Banco de Indicadores, indicador {id_indicador}]"
        "(https://www.inegi.org.mx/app/indicadores/)",
        "nota": "Unidad y frecuencia vienen como claves de catálogo (CL_UNIT, CL_FREQ). "
        "Los valores son los publicados por el INEGI a la fecha de la consulta.",
    }


def _probar() -> None:
    """Prueba rápida de los tokens sin Claude:  uv run servidor_inegi.py --probar"""
    import json
    pruebas = [
        ("DENUE, farmacias en la CDMX", lambda: contar_establecimientos("464111,464112", "09")),
        ("DENUE, escuelas a 500 m del Zócalo", lambda: buscar_establecimientos("escuela", 19.4326, -99.1332, 500)),
        ("Indicadores, población total", lambda: serie_indicador("1002000001", ultimos=3)),
    ]
    for nombre, f in pruebas:
        r = f()
        estado = "ERROR" if "error" in r else "ok"
        print(f"[{estado}] {nombre}")
        print("   ", json.dumps(r, ensure_ascii=False)[:300])


if __name__ == "__main__":
    import sys
    if "--probar" in sys.argv:
        _probar()
    else:
        mcp.run()
