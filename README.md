# INMO AI — Plataforma Agéntica de Captación, Precalificación e Inventario Inmobiliario

## Problema
El asesor recibe consultas por chat, identifica el salario base de cotización (SBC) en el recibo, estima el presupuesto, revisa el catálogo y coordina una visita. El VSM registra 555 minutos por prospecto (9.25 h). De ellos, 65 son trabajo activo y 490 son espera, el 88.3 % del tiempo total.

## Qué hace el agente
- Validar el SBC diario declarado, estimar el crédito preliminar Infonavit y registrar al prospecto sintético.
- Consultar hasta tres inmuebles disponibles por zona parcial y precio menor o igual al presupuesto.
- Registrar una visita pendiente y, previa aprobación, confirmar con ubicación exacta en la simulación. **(requiere aprobación humana)**

## Qué NO hace
- Canaliza las rentas a arrendamiento y los créditos bancarios o FOVISSSTE al asesor correspondiente.
- No autoriza créditos ni consulta expedientes oficiales. El factor es ficticio.
- No confirma ni divulga direcciones sin autorización humana. Tampoco envía mensajes reales.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Frankfurter | API | Referencia USD/MXN con fecha, independiente del crédito. |
| LangChain Docs | MCP | Verificar cómo se reanuda una aprobación con LangGraph. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
