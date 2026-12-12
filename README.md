<p align="center">
  <img src="docs/assets/banner.svg" alt="Monitor BCV — API Flask y calculadora de tasas" width="100%">
</p>

<p align="center">
  <strong>Microservicio en Flask y calculadora web para consultar en tiempo real las tasas oficiales USD y EUR del Banco Central de Venezuela.</strong>
</p>

<p align="center">
  <a href="#vista-previa">Vista previa</a> ·
  <a href="#endpoints-de-la-api">API</a> ·
  <a href="#instalación-y-ejecución">Instalación</a> ·
  <a href="#identidad-visual">Identidad visual</a>
</p>

---

## Qué hace

Proyecto universitario (IUTECP) compuesto por dos piezas desacopladas:

1. **Scraper sin dependencias externas (`monitor_bcv.py`):** consulta `https://www.bcv.org.ve/` con `urllib.request` y `ssl`, extrae los valores de `id="dolar"` y `id="euro"` y los devuelve redondeados a 2 decimales.
2. **Servidor Flask e interfaz web (`app.py`, `templates/index.html`):** expone las tasas por HTTP en formato JSON y sirve una calculadora con teclado numérico para conversiones rápidas `USD ↔ VES` y `EUR ↔ VES`.

## Vista previa

<p align="center">
  <img src="docs/assets/screenshot-app.png" alt="Interfaz de Monitor BCV" width="640">
</p>

## Endpoints de la API

| Método | Ruta | Respuesta |
| :--- | :--- | :--- |
| `GET` | `/` | Renderiza la calculadora web (`templates/index.html`). |
| `GET` | `/api/tasas` | Devuelve las tasas actuales del BCV en JSON. |
| `GET` | `/api/status` | Verificación simple de disponibilidad (`{"status": "ok"}`). |

Ejemplo de respuesta de `GET /api/tasas`:

```json
{
  "dolar": 36.5,
  "euro": 39.8,
  "moneda": "VES",
  "fuente": "Banco Central de Venezuela",
  "timestamp": "2026-12-12T11:30:00.000000"
}
```

## Estructura del proyecto

```text
python_monitor/
├── app.py                  # Servidor Flask y endpoints REST
├── monitor_bcv.py          # Scraper directo de bcv.org.ve (stdlib)
├── requirements.txt        # Dependencias Python (Flask)
├── templates/index.html    # Calculadora interactiva y consumo de /api/tasas
└── static/logoIUTECP_azul.png
```

## Instalación y ejecución

Requiere Python 3 y acceso a internet para consultar `bcv.org.ve`.

```bash
git clone https://github.com/fernandorodriguezrada/python_monitor.git
cd python_monitor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

El servidor quedará disponible en `http://127.0.0.1:5000`.

## Identidad visual

<p align="center">
  <img src="docs/assets/palette.svg" alt="Paleta institucional IUTECP" width="100%">
</p>
