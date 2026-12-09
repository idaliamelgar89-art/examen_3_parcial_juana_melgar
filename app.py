import json
from pathlib import Path
import numpy as np
import streamlit as st
from PIL import Image
import tensorflow as tf

st.set_page_config(page_title="AgroCloud AI", page_icon="🌱", layout="centered")
st.title("🌱 AgroCloud AI")
st.write("Diagnóstico orientativo de hojas de tomate mediante inteligencia artificial.")
st.info("Herramienta educativa. Una predicción no sustituye la evaluación de un profesional agrónomo.")

@st.cache_resource
def cargar():
    model_path = Path(__file__).parent / "modelo.keras"
    labels_path = Path(__file__).parent / "clases.json"
    if not model_path.exists() or not labels_path.exists():
        raise FileNotFoundError("Faltan modelo.keras o clases.json. Ejecuta primero el notebook en Colab y copia los archivos exportados.")
    model = tf.keras.models.load_model(model_path)
    labels = json.loads(labels_path.read_text(encoding="utf-8"))
    return model, labels

CONSEJOS = {
    "Tomato___healthy": ("Baja", "La hoja parece sana. Continúa con monitoreo y riego adecuado.", "Revisa periódicamente el envés de las hojas y evita mojar el follaje en exceso."),
    "Tomato___Early_blight": ("Media", "Posible tizón temprano. Retira hojas muy afectadas y consulta un técnico agrícola antes de aplicar tratamientos.", "Mejora la ventilación, rota cultivos y evita salpicaduras de suelo."),
    "Tomato___Late_blight": ("Alta", "Posible tizón tardío. Aísla el material afectado y solicita valoración agronómica pronta.", "Evita humedad prolongada en el follaje y revisa plantas cercanas."),
}

archivo = st.file_uploader("Sube una fotografía de una hoja de tomate", type=["jpg", "jpeg", "png"])
if archivo:
    try:
        imagen = Image.open(archivo).convert("RGB")
        st.image(imagen, caption="Imagen recibida", use_container_width=True)
        modelo, clases = cargar()
        entrada = np.asarray(imagen.resize((128, 128)), dtype=np.float32)[None, ...] / 255.0
        probabilidades = modelo.predict(entrada, verbose=0)[0]
        idx = int(np.argmax(probabilidades))
        clase = clases[idx]
        confianza = float(probabilidades[idx])
        st.subheader("Resultado del análisis")
        st.write(f"**Clasificación:** {clase.replace('Tomato___', '').replace('_', ' ')}")
        st.metric("Confianza estimada del modelo", f"{confianza:.1%}")
        urgencia, accion, prevencion = CONSEJOS.get(clase, ("Indeterminada", "Consulta un especialista.", "Mantén vigilancia del cultivo."))
        st.write(f"**Nivel de urgencia:** {urgencia}")
        st.write(f"**Acción recomendada:** {accion}")
        st.write(f"**Prevención:** {prevencion}")
        if confianza < 0.65:
            st.warning("Confianza baja: toma otra fotografía con buena luz y fondo simple; solicita revisión experta.")
        with st.expander("Probabilidades por clase"):
            for etiqueta, prob in sorted(zip(clases, probabilidades), key=lambda x: -x[1]):
                st.write(f"{etiqueta.replace('Tomato___', '').replace('_', ' ')}: {prob:.1%}")
    except Exception as exc:
        st.error(f"No fue posible analizar la imagen: {exc}")
