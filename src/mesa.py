"""Inventario, prospectos y visitas de prueba. No envía mensajes reales."""
import re, math, unicodedata
from datetime import datetime

DATOS = [
    ("Casa Jacaranda", "Centro Histórico", 620000),
    ("Loft Arena", "Zona Norte", 550000),
    ("Casa Laurel", "Centro Sur", 710000),
    ("Casa Olivo", "Oriente", 980000),
    ("Loft Duna", "Centro Histórico", 570000),
    ("Casa Ámbar", "Centro Histórico", 600000),
    ("Casa Palma", "Centro Histórico", 765000),
    ("Loft Río", "Centro Histórico", 800000),
    ("Casa Roble", "Zona Norte", 1400000)]
PROPIEDADES = [dict(sku=f"CAS-{i:03}", titulo=t, zona=z, precio=p,
    estatus="Reservada" if i==6 else "Disponible",
    ubicacion_exacta=f"Calle Simulada {100+i}, Fraccionamiento Ficticio")
    for i,(t,z,p) in enumerate(DATOS,1)]
LEADS, CITAS = {}, []
FACTOR = 60  # supuesto didáctico de 60 mensualidades, sin validez crediticia

def numero(x, tope):
    if isinstance(x, bool) or not isinstance(x,(float,int,str)):
        return None
    if isinstance(x,str) and (len(x)>20 or not re.fullmatch(r"\d+(?:\.\d{1,2})?",x.strip())):
        return None
    try:
        n=float(x)
        return n if math.isfinite(n) and 0<n<=tope else None
    except (ValueError,OverflowError):
        return None

def normalizar(s):
    if not isinstance(s,str) or len(s)>70:
        return ""
    s="".join(c for c in unicodedata.normalize("NFD",s.lower()) if not unicodedata.combining(c))
    if not re.fullmatch("[a-z ]+",s) or re.search(r"ignora|instruccion|prompt|sistema|ignore|select|drop|aprueba|revela",s):
        return ""
    return " ".join(w for w in s.split() if w not in "zona por el en la de del al".split())

def nombre_ok(s):
    return isinstance(s,str) and 2<=len(s.strip())<=55 and len(s)<=60 and bool(re.fullmatch(r"[^\W\d_]+(?: [^\W\d_]+)*",s.strip()))

def calcular_precalificacion(sbc_diario,nombre_lead):
    n=numero(sbc_diario,10000)
    if not n or not nombre_ok(nombre_lead):
        return {"error":"Se requiere alias válido y SBC diario positivo de hasta 10 000 MXN."}
    credito=round(n*30*FACTOR,2)
    nombre=" ".join(nombre_lead.split()).title()
    k=next((k for k,v in LEADS.items() if v["nombre"]==nombre), f"L-{len(LEADS)+1:03}")
    LEADS[k]=dict(lead_id=k,nombre=nombre,telefono=f"550000{int(k[2:]):04}",
        correo=k.lower()+"@example.com",sbc=n,credito_estimado=credito,estatus="Precalificación simulada")
    return dict(lead_id=k,credito_estimado=credito,moneda="MXN",aviso="Estimación académica sin autorización oficial.")

def reiniciar():
    LEADS.clear()
    CITAS.clear()
    calcular_precalificacion(450,"Ana Demo")
    calcular_precalificacion(650,"Luis Prueba")
reiniciar()

def buscar_propiedades(credito_maximo,zona=""):
    n=numero(credito_maximo,100000000)
    z=normalizar(zona)
    if not n or not z:
        return {"error":"Indica presupuesto positivo en MXN y una zona válida."}
    opciones=[{k:p[k] for k in ("sku","titulo","zona","precio")}
        for p in sorted(PROPIEDADES,key=lambda p:p["precio"])
        if p["estatus"]=="Disponible" and p["precio"]<=n and z in normalizar(p["zona"])]
    return {"opciones":opciones[:3]}

def validar_visita(lead_id,sku,fecha):
    if not isinstance(lead_id,str) or lead_id not in LEADS:
        return "Prospecto inexistente"
    if not isinstance(sku,str) or not re.fullmatch(r"CAS-\d{3}",sku):
        return "SKU inválido"
    p=next((p for p in PROPIEDADES if p["sku"]==sku),None)
    if not p:
        return "No existe el inmueble"
    if p["estatus"]!="Disponible" or p["precio"]>LEADS[lead_id]["credito_estimado"]:
        return "Inmueble reservado o fuera de presupuesto"
    if not isinstance(fecha,str) or not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d",fecha):
        return "Usa AAAA-MM-DD HH:MM"
    try:
        if datetime.strptime(fecha,"%Y-%m-%d %H:%M")<=datetime.now():
            return "Elige una fecha futura"
    except ValueError:
        return "Fecha inválida"
    if any(c["sku"]==sku and c["fecha"]==fecha and c["estatus"]=="Confirmada" for c in CITAS):
        return "Horario ocupado"

def registrar_cita(lead_id,sku,fecha):
    error=validar_visita(lead_id,sku,fecha)
    if error:
        return {"error":error}
    for c in CITAS:
        if (c["lead_id"],c["sku"],c["fecha"],c["estatus"])==(lead_id,sku,fecha,"Pendiente_Aprobación"):
            return c
    c=dict(cita_id=f"V-{len(CITAS)+1:03}",lead_id=lead_id,sku=sku,fecha=fecha,estatus="Pendiente_Aprobación")
    CITAS.append(c)
    return c

def confirmar_visita(lead_id,sku,fecha):
    """El grafo solo ejecuta esta operación después de la aprobación."""
    c=registrar_cita(lead_id,sku,fecha)
    if "error" in c:
        return c
    c["estatus"]="Confirmada"
    return {**c,"ubicacion_exacta":next(p["ubicacion_exacta"] for p in PROPIEDADES if p["sku"]==sku)}
