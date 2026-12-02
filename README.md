# Personas, ingresos y retiro laboral
## Dashboard interactivo · IBM HR Analytics

**Yiseth Gualteros Jaime** · Grupo 2  
Especialización en Ciencia de Datos y Analítica  
Universidad Nacional Abierta y a Distancia — UNAD  
**Curso:** Programación para el análisis de datos · Código 203008069  
**Fecha:** 1 de diciembre de 2026

## Presentación de mi proyecto

En este proyecto presento un dashboard interactivo con el que doy continuidad al análisis exploratorio desarrollado en la Tarea 3. Mi propósito es comunicar, de manera clara y fundamentada, las diferencias que observo en los ingresos, la experiencia laboral y las horas extra entre los registros con y sin retiro. A través de una interfaz construida en Streamlit, facilito la consulta de los datos y la comprensión de sus principales hallazgos por parte de una audiencia no especializada.

Trabajo con el conjunto **IBM HR Analytics Employee Attrition & Performance**, seleccionado como dataset D en la actividad anterior. Este archivo contiene **1.470 registros y 35 variables** y reúne características personales y laborales que permiten estudiar asociaciones relacionadas con el retiro. Mantengo el mismo archivo de la Tarea 3 para conservar la coherencia entre los resultados del análisis y su presentación interactiva.

Elegí este conjunto porque me permite aplicar herramientas de programación, estadística y visualización a una pregunta de interés organizacional. Reconozco que sus datos son ficticios y, por tanto, interpreto los resultados como un ejercicio académico. Conservo las unidades originales de los ingresos y distingo las asociaciones observadas de cualquier explicación causal.

## Objetivo

Mi objetivo es comunicar los resultados del análisis exploratorio mediante un dashboard que permita consultar registros, combinar filtros y comprender los hallazgos con apoyo de métricas, visualizaciones y una narrativa accesible.

## Acceso al proyecto

- **Repositorio público:** [tarea4-retiro-empleados](https://github.com/yisethgualteros21-spec/tarea4-retiro-empleados).
- **Dashboard en Streamlit:** publicación en preparación. Incorporaré aquí el enlace público una vez que compruebe su funcionamiento.
- **Captura del dashboard:** incorporaré una imagen de la aplicación funcionando en el navegador cuando complete la publicación.

<!-- Al publicar, sustituir el estado anterior por el enlace real de Streamlit e insertar la captura:
![Vista del dashboard de personas, ingresos y retiro laboral](evidencias/dashboard_publicado.png)
-->

## Exploración que propongo en el dashboard

Organizo la aplicación en cuatro secciones complementarias:

| Sección | Contenido y propósito |
|---|---|
| Exploración de datos | Presento una tabla de registros y métricas de conteo, ingreso medio, desviación estándar del ingreso y proporción de registros con retiro. |
| Visualizaciones | Retomo cuatro gráficos del EDA para examinar el retiro, la distribución de los ingresos, su relación con la experiencia y las diferencias por departamento y horas extra. |
| Validación estadística | Presento la comparación de ingresos mediante la prueba t de Welch y explico su alcance en lenguaje claro. |
| Hallazgos | Respondo qué analicé, qué encontré, qué significan los resultados y qué recomendaría investigar, con apoyo de dos visualizaciones del conjunto completo. |

Permito combinar filtros por **departamento**, **horas extra** y **rango de ingreso mensual**. Las métricas, la tabla y los cuatro gráficos exploratorios se actualizan con la selección. Para conservar los hallazgos originales de la Tarea 3, mantengo la narrativa y sus dos figuras referidas al archivo completo e identifico expresamente ese alcance.

## Principales hallazgos de mi análisis

- **Identifico 237 registros con retiro**, equivalentes al **16,12 %** del archivo. Interpreto este porcentaje como una proporción del conjunto y no como una tasa anual.
- **Observo diferencias en los ingresos medios:** **4.787,09** unidades en los registros con retiro y **6.832,74** en los registros sin retiro. Mantengo las unidades originales del dataset, sin convertirlas a pesos colombianos.
- **Encuentro una mayor proporción de retiro entre los registros con horas extra:** **30,53 %**, frente al **10,44 %** entre aquellos que no las registran. Cada porcentaje utiliza como base su respectivo grupo.
- **Reconozco una asociación positiva entre experiencia laboral total e ingreso mensual**, con una correlación de Pearson de **0,772893**. Este resultado describe un patrón del archivo y no demuestra que una variable cause cambios en la otra.
- **Reproduzco el contraste de ingresos de la Tarea 3:** la prueba t de Welch bilateral obtiene **t = −7,482622** y **p = 4,433589 × 10⁻¹³**. Con un nivel de significación de 0,05, el contraste respalda una diferencia de medias bajo los supuestos del ejercicio; no identifica las causas del retiro.

## Interpretación y alcance

A partir de estos resultados, considero pertinente examinar de manera conjunta las condiciones de remuneración, la distribución de horas extra y la composición de los cargos. En una aplicación con información real, recomendaría comparar funciones equivalentes y complementar los registros con los motivos de salida antes de proponer acciones.

Evito trasladar las conclusiones a una empresa específica o utilizarlas para decidir sobre empleados particulares. El archivo no contiene fechas de seguimiento con las que pueda reconstruir una evolución temporal. Asimismo, conservo los ingresos atípicos identificados en la Tarea 3 porque no cuento con evidencia de que correspondan a errores.

## Archivos principales

| Archivo | Uso en mi proyecto |
|---|---|
| `app.py` | Código principal del dashboard y sus controles interactivos. |
| `IBM_HR_Attrition.csv` | Conjunto de datos original utilizado en la Tarea 3. |
| `narrativa.md` | Texto de la sección de hallazgos que lee la aplicación. |
| `requirements.txt` | Dependencias y versiones del entorno utilizado para las comprobaciones. |
| `README.md` | Presentación, resultados e instrucciones para reproducir el proyecto. |

Mantengo estos cinco archivos en la raíz del repositorio. `narrativa.md` es necesario para ejecutar la aplicación, ya que `app.py` carga su contenido desde ese archivo.

## Cómo reproducir mi proyecto

Para facilitar la reproducción, presento los pasos de ejecución con **Python 3.12**, la versión utilizada en el entorno de comprobación.

### 1. Obtener los archivos

Descargar el repositorio mediante **Code → Download ZIP**, extraer su contenido y abrir una terminal en la carpeta donde se encuentre `app.py`.

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

Activarlo en Windows:

```powershell
.venv\Scripts\activate
```

O activarlo en Linux y macOS:

```bash
source .venv/bin/activate
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Iniciar el dashboard

```bash
python -m streamlit run app.py
```

Abrir en el navegador la dirección local que indique Streamlit. Al cambiar los filtros, comprobar que se actualicen las métricas, la tabla y los gráficos exploratorios.

## Comprobaciones y trazabilidad

La aplicación cuenta con comprobaciones funcionales realizadas mediante **Streamlit AppTest** en el entorno de preparación. Estas abarcan la carga de los 1.470 registros, la selección de departamentos, la combinación del rango de ingresos con horas extra, los estados sin coincidencias y la reproducción del contraste original. La verificación del acceso público se completará al publicar en Streamlit.

Conservo la identidad del CSV mediante el siguiente valor **SHA-256**, que coincide con el registrado en la Tarea 3:

```text
a5c31e38bd7fafc9bc333884eb181b06b41b8e5e488e8f7ccb27199fb3be7659
```

## Uso de inteligencia artificial

Utilizo **ChatGPT como herramienta de apoyo** en la generación y revisión del código base, la organización del proyecto y la preparación de borradores de comunicación. Documento los prompts, las respuestas y las propuestas de ajuste en los ejercicios **T4-A, T4-B y T4-C** del notebook de la actividad. Mantengo explícito ese apoyo y reviso las interpretaciones y decisiones antes de la entrega académica.

## Referencias

GitHub. (s. f.). *Creating a new repository*. GitHub Docs. https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository

pavansubhash. (s. f.). *IBM HR Analytics Employee Attrition & Performance* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

SciPy community. (s. f.). *ttest_ind*. SciPy documentation. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html

Snowflake. (s. f.-a). *Prep and deploy your app on Community Cloud*. Streamlit Docs. https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app

Snowflake. (s. f.-b). *st.testing.v1.AppTest*. Streamlit Docs. https://docs.streamlit.io/develop/api-reference/app-testing/st.testing.v1.apptest

Universidad Nacional Abierta y a Distancia. (2026). *Guía de aprendizaje Tarea 4: Comunicación de resultados mediante dashboard interactivo*. Curso Programación para el análisis de datos, código 203008069.
