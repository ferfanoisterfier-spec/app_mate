# progreso.py
import json, os
from datetime import datetime

RUTA_DATOS = "progreso.json"
OA_ORDEN = ["OA3", "OA4", "OA5"]

def cargar():
    if not os.path.exists(RUTA_DATOS):
        return {"alumna": {"oa": {}, "historial": []}}
    with open(RUTA_DATOS, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar(datos):
    with open(RUTA_DATOS, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

def estado_oa(datos, oa):
    return datos["alumna"]["oa"].get(oa, {
        "intentos": 0, "aciertos": 0, "racha": 0,
        "racha_max": 0, "estado": "no_iniciado"
    })

def registrar_intento(datos, oa, correcto, item_id, tiempo=0):
    est = estado_oa(datos, oa)
    est["intentos"] += 1
    if correcto:
        est["aciertos"] += 1
        est["racha"] += 1
        est["racha_max"] = max(est["racha_max"], est["racha"])
    else:
        est["racha"] = 0
    if est["racha"] >= 3:
        est["estado"] = "dominado"
    elif est["intentos"] > 0:
        est["estado"] = "en_progreso"
    datos["alumna"]["oa"][oa] = est
    datos["alumna"]["historial"].append({
        "fecha": datetime.now().isoformat(),
        "oa": oa, "item_id": item_id,
        "correcto": correcto, "tiempo": tiempo
    })
    guardar(datos)
    return est

def oa_desbloqueado(datos, oa):
    idx = OA_ORDEN.index(oa)
    if idx == 0:
        return True
    return estado_oa(datos, OA_ORDEN[idx - 1])["estado"] == "dominado"