# AgroCloud AI — Diagnóstico inteligente de hojas de tomate

Proyecto académico de **Computación en la Nube**, opción A (Visión por Computadora).

## Servicio
Carga una imagen de hoja de tomate y recibe una clasificación entre **sana**, **tizón temprano** y **tizón tardío**, con nivel de urgencia, recomendación y prevención. Es una demostración educativa, no un diagnóstico agronómico definitivo.

## Dataset
PlantVillage (fuente pública real, disponible mediante `tensorflow_datasets`), filtrando tres clases de tomate. El notebook registra el número de muestras y los resultados obtenidos.

## Entrenamiento en Google Colab
1. Abre `notebook_examen.ipynb` en [Google Colab](https://colab.research.google.com/), preferentemente con GPU.
2. Ejecuta todas las celdas en orden. La descarga del dataset puede tardar.
3. Comprueba en las salidas el entrenamiento de al menos 1 epoch, Accuracy, F1 y matriz de confusión.
4. Descarga `modelo.keras` y `clases.json` desde Colab y colócalos junto a `app.py`.
5. Guarda el notebook **ejecutado con sus salidas visibles** antes de subirlo al repositorio.

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar
1. Crea un repositorio **público** en GitHub con `app.py`, `notebook_examen.ipynb` ejecutado, `modelo.keras`, `clases.json`, `requirements.txt` y este `README.md`.
2. Entra en [Streamlit Community Cloud](https://share.streamlit.io/), conecta GitHub, selecciona el repositorio y `app.py`, y despliega.
3. Pega aquí el enlace público generado y también en la descripción del repositorio.

**URL de la aplicación:** PENDIENTE DE DESPLIEGUE

**Aviso:** No se incluyen pesos entrenados en este paquete inicial. El notebook los genera al ejecutarse en Colab. No se afirma que el modelo haya sido entrenado o desplegado todavía.
