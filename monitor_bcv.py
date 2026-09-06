#!/usr/bin/env python3
import urllib.request
import ssl

def obtener_tasas():
    contexto = ssl._create_unverified_context()
    respuesta = urllib.request.urlopen(
        "https://www.bcv.org.ve/", context=contexto, timeout=15
    )
    html = respuesta.read().decode("utf-8")

    def extraer_moneda(moneda):
        posicion = html.find('id="' + moneda + '"')
        inicio = html.find("<strong", posicion)
        inicio = html.find(">", inicio) + 1
        fin = html.find("</strong>", inicio)
        return html[inicio:fin].strip().replace(",", ".")

    return {
        "dolar": round(float(extraer_moneda("dolar")), 2),
        "euro": round(float(extraer_moneda("euro")), 2),
    }
