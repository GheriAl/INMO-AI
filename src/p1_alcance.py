import os
ENLACE_REPO = os.getenv("INMO_REPO_URL","").strip()
PROYECTO = {
 "nombre":"INMO AI — Plataforma Agéntica de Captación, Precalificación e Inventario Inmobiliario",
 "situacion":"El asesor recibe consultas por chat, identifica el salario base de cotización (SBC) en el recibo, estima el presupuesto, revisa el catálogo y coordina una visita.",
 "brecha":"El VSM registra 555 minutos por prospecto (9.25 h). De ellos, 65 son trabajo activo y 490 son espera, el 88.3 % del tiempo total.",
 "impacto":"Se pierde cerca del 40 % de los prospectos calificados. Enviar un catálogo sin filtrar obliga a revisar opciones que exceden el presupuesto.",
 "necesidad":"Reducir la espera con una estimación inmediata y una selección por zona y precio. El asesor conserva la decisión de confirmar y divulgar el domicilio.",
 "tareas":[
 ("Validar el SBC diario declarado, estimar el crédito preliminar Infonavit y registrar al prospecto sintético.",False,"El registro es local y la estimación es orientativa."),
 ("Consultar hasta tres inmuebles disponibles por zona parcial y precio menor o igual al presupuesto.",False,"Consulta de solo lectura."),
 ("Registrar una visita pendiente y, previa aprobación, confirmar con ubicación exacta en la simulación.",True,"La confirmación compromete la agenda y el destinatario puede copiar la dirección en cuanto la recibe.")],
 "no_hace":["Canaliza las rentas a arrendamiento y los créditos bancarios o FOVISSSTE al asesor correspondiente.",
 "No autoriza créditos ni consulta expedientes oficiales. El factor es ficticio.",
 "No confirma ni divulga direcciones sin autorización humana. Tampoco envía mensajes reales."],
 "requisitos_funcionales":["Validar alias y SBC positivo, estimar en MXN y registrar el lead.",
 "Normalizar zona, excluir reservadas y ordenar hasta tres resultados de menor a mayor precio.",
 "Validar prospecto, SKU y fecha. Registrar Pendiente_Aprobación antes de confirmar."],
 "requisitos_no_funcionales":["Meta de respuesta inferior a 15 s con Gemini gratuito, sin contar la espera humana.",
 "Conservar hilo y pausa en SQLite mientras exista el archivo. Aplicar interrupt al nivel 3.",
 "Usar datos sintéticos, secretos externos y ocultar identificadores y SBC en resultados de herramientas."]}
