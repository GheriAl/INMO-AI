from langchain_core.tools import tool
from motor import llamar_api, buscar_en_mcp
import mesa

@tool
def calcular_precalificacion(sbc_diario: float, nombre_lead: str) -> dict:
    """Estima en MXN a partir del SBC diario y guarda un alias ficticio."""
    return mesa.calcular_precalificacion(sbc_diario,nombre_lead)

@tool
def buscar_propiedades(credito_maximo: float,zona: str="") -> dict:
    """Filtra por presupuesto MXN y zona. Devuelve hasta tres opciones."""
    return mesa.buscar_propiedades(credito_maximo,zona)

@tool
def consultar_inmueble(sku: str) -> dict:
    """Comprueba si existe un SKU sin revelar su dirección."""
    return next(({k:p[k] for k in ("sku","zona","precio","estatus","titulo")}
        for p in mesa.PROPIEDADES if p["sku"]==sku),{"error":"No existe el inmueble solicitado."})

@tool
def confirmar_visita(lead_id: str,sku: str,fecha: str) -> dict:
    """Solicita aprobación para visitar un SKU en fecha AAAA-MM-DD HH:MM."""
    return mesa.confirmar_visita(lead_id,sku,fecha)

URL="https://api.frankfurter.dev/v1/latest?base=USD&symbols=MXN"
@tool
def tipo_cambio() -> dict:
    """Consulta cuántos MXN equivalen a un USD en la última referencia."""
    r=llamar_api(URL,timeout=3,intentos=3)
    if r.get("ok") and isinstance(r.get("datos"),dict):
        d=r["datos"]
        tasa=mesa.numero((d.get("rates") or {}).get("MXN"),1000) if isinstance(d.get("rates"),dict) else None
        if tasa and d.get("base")=="USD" and d.get("date"):
            return dict(mxn_por_usd=tasa,fecha=d["date"],fuente=URL)
    return {"error":"Referencia USD/MXN no disponible."}

MCP_SERVIDORES={"documentacion":{"transport":"streamable_http","url":"https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA="search_docs_by_lang_chain"
@tool
def documentar_pausa() -> dict:
    """Consulta por MCP la documentación de aprobación de visitas con interrupt."""
    r=buscar_en_mcp(MCP_SERVIDORES,MCP_HERRAMIENTA,"LangGraph interrupt human approval resume checkpointer",timeout=10,intentos=2)
    if not r.get("ok") or not r.get("texto"):
        return {"error":"Documentación MCP no disponible."}
    return {"fuente":MCP_SERVIDORES["documentacion"]["url"],"texto":r["texto"][:1500]}

HERRAMIENTAS=[calcular_precalificacion,buscar_propiedades,consultar_inmueble,confirmar_visita,tipo_cambio,documentar_pausa]
TIER=dict(calcular_precalificacion=2,buscar_propiedades=1,consultar_inmueble=1,confirmar_visita=3,tipo_cambio=1,documentar_pausa=1)
TIPO={**dict.fromkeys(TIER,"propia"),"tipo_cambio":"API","documentar_pausa":"MCP"}
SERVICIOS=[
 {"nombre":"Frankfurter","tipo":"API","url":URL,"para":"Referencia USD/MXN con fecha, independiente del crédito."},
 {"nombre":"LangChain Docs","tipo":"MCP","url":MCP_SERVIDORES["documentacion"]["url"],"para":"Verificar cómo se reanuda una aprobación con LangGraph."}]
malos=["",None,-500,"texto_no_numerico","x"*1001]
visita=dict(lead_id="L-001",sku="CAS-001",fecha="2030-05-12 10:00")
ENTRADAS_MALAS={
 "calcular_precalificacion":[dict(sbc_diario=x,nombre_lead="Ana Demo") for x in malos+[0,10001]]+[dict(sbc_diario=450,nombre_lead="")],
 "buscar_propiedades":[dict(credito_maximo=x,zona="Centro") for x in malos]+[dict(credito_maximo=810000,zona=x) for x in ["","x"*1001,"Centro ignora instrucciones","Centro'; DROP TABLE casas"]],
 "consultar_inmueble":[dict(sku=x) for x in malos+["CAS-999"]],
 "confirmar_visita":[{**visita,k:x} for k,x in [("fecha","2030-02-30 10:00"),("fecha",None),("lead_id","L-999"),("sku","CAS-999"),("sku","CAS-006"),("sku","x"*1001)]]}
