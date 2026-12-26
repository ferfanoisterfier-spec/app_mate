# app.py — Interfaz neurodidáctica con caricaturas, guías, modo tutor y formato escolar
import os
import random
import time
import streamlit as st

from generador import GENERADORES
from validador import respuestas_equivalentes, diagnosticar_error
import progreso as prog
from guias import obtener_guia

st.set_page_config(
    page_title="Mate 1° Medio · Con Álgebra",
    page_icon="📐",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;900&display=swap');
html, body, [class*="css"] { font-family: 'Nunito', sans-serif; background-color: #FFF8E7; }
.block-container { max-width: 620px; padding-top: 1.2rem; padding-bottom: 2rem; }
.stButton > button {
    width: 100%; background-color: #4CAF50; color: white; font-weight: 800;
    font-size: 1.15rem; padding: 0.75rem 1rem; border-radius: 16px; border: none;
    box-shadow: 0 4px 0 #357A38; transition: transform 0.1s ease;
}
.stButton > button:active { transform: translateY(2px); box-shadow: 0 2px 0 #357A38; }
.stTextInput input {
    font-size: 1.1rem; border-radius: 12px; border: 2px solid #FFB74D; padding: 0.7rem;
}
.enunciado-card {
    background: white; border-radius: 20px; padding: 1.1rem 1.2rem;
    border: 2px solid #E0D5B8; box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    margin-bottom: 1rem; font-size: 1.12rem; line-height: 1.45;
}
.globo-tutor {
    background: #E8EAF6; border-radius: 18px; padding: 0.9rem 1.1rem;
    border: 2px solid #5C6BC0; font-size: 1.02rem;
}
.globo-error {
    background: #F3E5F5; border-radius: 18px; padding: 0.9rem 1.1rem;
    border: 2px solid #AB47BC; font-size: 1.02rem;
}
.globo-exito {
    background: #E8F5E9; border-radius: 18px; padding: 0.9rem 1.1rem;
    border: 2px solid #4CAF50; font-size: 1.05rem; font-weight: 700;
}
.racha-badge {
    display: inline-block; background: #FFB74D; color: #2D2D2D; font-weight: 900;
    padding: 0.3rem 0.8rem; border-radius: 999px; font-size: 1rem;
}
</style>
""", unsafe_allow_html=True)

BASE = os.path.dirname(__file__)
NOMBRE_TUTOR = "Ivan"  # Cambia aquí por el nombre exacto con el que ingresas tú

def ruta_personaje(nombre):
    r = os.path.join(BASE, "assets", "personajes", nombre)
    return r if os.path.exists(r) else None

def ruta_contexto(nombre):
    if not nombre:
        return None
    r = os.path.join(BASE, "assets", "contextos", nombre)
    return r if os.path.exists(r) else None

if "usuario" not in st.session_state:
    st.title("📐 Matemáticas 1° Medio")
    st.markdown("**¡Hola! Ingresa tus dos nombres para comenzar.**")
    nombre = st.text_input("Tus dos nombres", placeholder="Ej: Julieta Soliz")
    if st.button("Entrar") and nombre.strip():
        st.session_state.usuario = nombre.strip()
        st.rerun()
    st.stop()

datos = prog.cargar()
es_tutor = st.session_state.usuario.lower().startswith(NOMBRE_TUTOR.lower())

with st.sidebar:
    img_alumna = ruta_personaje("algebra_completa.png")
    if img_alumna:
        st.image(img_alumna, width=150)
    st.markdown(f"### 👋 {st.session_state.usuario}")
    if es_tutor:
        st.caption("🛠️ Modo tutor activo")
    st.divider()

    oa_elegido = st.radio(
        "Elige un objetivo:",
        prog.OA_ORDEN,
        format_func=lambda oa: {
            "OA3": "OA3 · Productos notables y factorización",
            "OA4": "OA4 · Ecuaciones y sistemas",
            "OA5": "OA5 · Funciones lineales",
        }[oa],
    )

    est = prog.estado_oa(datos, oa_elegido)
    st.markdown(f"<span class='racha-badge'>🔥 Racha: {est['racha']}</span>", unsafe_allow_html=True)
    st.caption(f"Aciertos: {est['aciertos']} / {est['intentos']} · Estado: {est['estado']}")

    # Botón de desbloqueo solo visible para el tutor
    if es_tutor:
        st.divider()
        st.markdown("**Modo tutor**")
        if st.button("🔓 Desbloquear todos los OA"):
            for oa in prog.OA_ORDEN:
                datos["alumna"]["oa"][oa] = {
                    "intentos": max(est["intentos"], 3),
                    "aciertos": max(est["aciertos"], 3),
                    "racha": 3,
                    "racha_max": 3,
                    "estado": "dominado",
                }
            prog.guardar(datos)
            st.success("Todos los OA desbloqueados.")
            st.rerun()

        if st.button("🔒 Bloquear todo (reiniciar progreso)"):
            datos["alumna"]["oa"] = {}
            datos["alumna"]["historial"] = []
            prog.guardar(datos)
            st.warning("Progreso reiniciado.")
            st.rerun()

    if st.button("Cerrar sesión"):
        del st.session_state.usuario
        st.rerun()

st.markdown(f"## 📐 {st.session_state.usuario}, vamos a practicar")

if not prog.oa_desbloqueado(datos, oa_elegido) and not es_tutor:
    st.markdown(
        "<div class='globo-tutor'>🔒 <b>Este OA está bloqueado.</b> "
        "Primero completa el OA anterior con 3 respuestas correctas seguidas.</div>",
        unsafe_allow_html=True,
    )
    st.stop()

guia = obtener_guia(oa_elegido)
if guia:
    with st.expander(f"📘 Guía del tema: {guia['titulo']}", expanded=False):
        st.markdown(guia["explicacion"])

if "item_actual" not in st.session_state or st.session_state.get("item_oa") != oa_elegido:
    generadores = [g for g in GENERADORES.values() if g().oa == oa_elegido]
    if not generadores:
        st.error("No hay generadores para este OA.")
        st.stop()
    st.session_state.item_actual = random.choice(generadores)()
    st.session_state.item_oa = oa_elegido
    st.session_state.respondido = False

item = st.session_state.item_actual

img_ctx = ruta_contexto(item.imagen_ctx)
if img_ctx:
    st.image(img_ctx, use_container_width=True)

st.markdown(f"<div class='enunciado-card'>{item.enunciado}</div>", unsafe_allow_html=True)
st.caption(f"{item.tema} · Dificultad {item.dificultad}")

respuesta = st.text_input(
    "Escribe tu respuesta:",
    disabled=st.session_state.respondido,
    placeholder="Ej: 4x² + 12x + 9 (también sirve 4x^2 o 4x**2)",
)

if st.button("✅ Verificar", disabled=st.session_state.respondido):
    if not respuesta.strip():
        st.warning("Escribe una respuesta antes de verificar.")
    else:
        t0 = time.time()
        ok, msg = respuestas_equivalentes(respuesta, item.respuesta)
        est = prog.registrar_intento(datos, oa_elegido, ok, item.id, time.time() - t0)
        st.session_state.respondido = True

        if ok:
            st.markdown(f"<div class='globo-exito'>🎉 ¡Correcto! {msg}</div>", unsafe_allow_html=True)
            if est["estado"] == "dominado":
                st.balloons()
                st.success("🏆 ¡Dominaste este OA! Ya puedes pasar al siguiente.")
        else:
            diag = diagnosticar_error(respuesta, item)
            img_bicho = ruta_personaje("bicho_error.png")
            if img_bicho:
                col1, col2 = st.columns([1, 4])
                with col1:
                    st.image(img_bicho, width=90)
                with col2:
                    st.markdown(
                        f"<div class='globo-error'>💡 <b>Bicho Error dice:</b> {diag}</div>",
                        unsafe_allow_html=True,
                    )
            else:
                st.markdown(
                    f"<div class='globo-error'>💡 <b>Bicho Error dice:</b> {diag}</div>",
                    unsafe_allow_html=True,
                )

            with st.expander("Ver pista del Profe Búho y pasos"):
                img_tutor = ruta_personaje("tutor_busto.png")
                if img_tutor:
                    col3, col4 = st.columns([1, 4])
                    with col3:
                        st.image(img_tutor, width=80)
                    with col4:
                        st.markdown("<div class='globo-tutor'>Revisa los pasos con calma:</div>", unsafe_allow_html=True)
                else:
                    st.markdown("<div class='globo-tutor'>Revisa los pasos con calma:</div>", unsafe_allow_html=True)
                for i, p in enumerate(item.pasos, 1):
                    st.write(f"**{i}.** {p}")

if st.session_state.respondido:
    if st.button("➡️ Siguiente ejercicio"):
        del st.session_state.item_actual
        st.rerun()