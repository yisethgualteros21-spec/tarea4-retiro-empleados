# Personas, ingresos y retiro laboral · IBM HR

Dashboard de la Tarea 4 del curso **Programación para el análisis de datos (203008069)** de la UNAD. Continúa el EDA de la Tarea 3 sobre el retiro de empleados: comunica diferencias de ingreso, experiencia y horas extra mediante filtros, figuras y una narrativa para audiencia no técnica.

El conjunto IBM HR Analytics Employee Attrition & Performance se eligió en Tarea 3 como dataset D. Contiene 1.470 filas y 35 variables, es ficticio y no describe a una empresa real ni al lugar de trabajo de la estudiante. Los ingresos conservan las unidades originales. No hay fechas para medir evolución temporal o una tasa anual de retiro.

La aplicación conserva los datos y el contraste de Welch del EDA. Cuatro figuras exploratorias, métricas y tabla responden a los filtros; la narrativa y sus dos figuras resumen el conjunto completo. La comparación estadística filtrada es exploratoria y se separa del resultado original.

## Estado de publicación

**Desarrollo local verificado; publicación pendiente.**

- Dashboard: PENDIENTE DE URL REAL DE STREAMLIT.
- Repositorio: PENDIENTE DE URL REAL DE GITHUB.
- Captura del navegador: PENDIENTE. Guardarla como `evidencias/dashboard_publicado.png` y reemplazar este párrafo por `![Dashboard funcionando](evidencias/dashboard_publicado.png)`.

No se debe presentar este estado como una entrega final publicada. Las pruebas AppTest no sustituyen la captura ni el enlace público.

## Hallazgos principales del EDA

- 237 registros tienen retiro: 16,12 % del archivo; no es una tasa anual.
- Ingreso medio con retiro: 4.787,09; sin retiro: 6.832,74 unidades originales.
- Welch bilateral: t = -7,482622; p = 4,433589e-13. Describe una diferencia del ejercicio; no prueba causalidad.
- Retiro en registros con horas extra: 30,53 %; sin horas extra: 10,44 %.
- Experiencia laboral total e ingreso muestran asociación positiva (r = 0,772893), sin demostrar un efecto causal ni justificar decisiones sobre empleados reales.

## Archivos

| Archivo | Función |
|---|---|
| app.py | Dashboard final |
| IBM_HR_Attrition.csv | CSV original completo de Tarea 3 |
| narrativa.md | Narrativa del dashboard, requerida al ejecutar |
| requirements.txt | Versiones del entorno probado |
| Tarea4_YisethGualterosJaime_Grupo02.ipynb | Notebook de la entrega, con pendientes identificados |
| verificar_app.py | Verificación funcional de filtros y fidelidad del EDA |
| evidencias/ | Respuestas de IA, revisión y registro de comprobaciones |
| GUIA_PUBLICACION.pdf | Pasos para publicar y cerrar la entrega |

**Importante:** además del mínimo de la guía, la aplicación necesita `narrativa.md` porque lo lee desde `app.py`. Subirlo también a GitHub.

## Instalación local

Usar Python 3.12, la versión con la que se comprobó el proyecto. Abrir una terminal en esta carpeta:

```bash
python -m venv .venv
```

Activar en Windows:

```powershell
.venv\Scripts\activate
```

O en Linux/macOS:

```bash
source .venv/bin/activate
```

Instalar y ejecutar:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Abrir la URL local indicada por Streamlit. Para repetir las comprobaciones:

```bash
python verificar_app.py
```

El notebook de entrega incluye resultados ya ejecutados. Para volver a ejecutar sus celdas en Colab, cargar allí el notebook y el CSV; no hace falta iniciar Streamlit dentro del notebook. En un Jupyter local instalar también `ipykernel` y `nbformat` si no están disponibles.

## Publicación

1. Crear un repositorio **público** en GitHub y subir el contenido de esta carpeta, con `app.py` en la raíz.
2. Abrir https://share.streamlit.io e iniciar sesión con GitHub.
3. Elegir Create app, el repositorio, su rama y `app.py`. En configuración avanzada elegir Python 3.12 si la interfaz ofrece esa opción.
4. Publicar y comprobar filtros, figuras y narrativa.
5. Pegar las URL reales en este README y en las primeras celdas del notebook; verificarlas en una ventana privada.
6. Capturar la aplicación real en el navegador e insertar la imagen en README y notebook. Se puede arrastrar la captura a una celda Markdown de Jupyter para guardarla como attachment.
7. Revisar las reflexiones con criterio propio y participar en el foro según la guía. Entregar el `.ipynb` por el campus.

Si el despliegue produce un error de instalación, revisar el log y comprobar la versión de Python y `requirements.txt`. No cambiar dependencias sin volver a probar.

## Trazabilidad

SHA-256 del CSV original: `a5c31e38bd7fafc9bc333884eb181b06b41b8e5e488e8f7ccb27199fb3be7659`.

El código y los borradores se prepararon con apoyo de ChatGPT. T4-A, T4-B y T4-C documentan los prompts, respuestas, correcciones y decisiones propuestas. La estudiante debe comprenderlos y revisar las interpretaciones y reflexiones antes de entregar; no se afirma que haya realizado acciones aún pendientes.

**Estudiante:** Yiseth Gualteros Jaime · **Grupo:** 2  
**Curso:** Programación para el análisis de datos · **UNAD**  
**Fecha de preparación:** 1 de diciembre de 2026.

## Referencias

- Fuente de datos: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Streamlit: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app
- AppTest: https://docs.streamlit.io/develop/api-reference/app-testing/st.testing.v1.apptest
- SciPy: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html
- GitHub: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository
