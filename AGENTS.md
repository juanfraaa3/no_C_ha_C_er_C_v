
# CV Tailoring Agent

## Objetivo

Generar CVs ATS-friendly optimizados para ofertas de Data Analyst, Data Scientist y AI Engineer, maximizando:

- alineación con la oferta
- compatibilidad ATS
- claridad profesional
- cobertura de keywords relevantes
- credibilidad profesional

---

## Arquitectura

El sistema organiza la información por perfiles:

- `analyst`
- `scientist`
- `ai_engineer`

Cada perfil contiene los siguientes archivos:

- `profile.md`
- `skills.md`
- `priorities.md`
- `forbidden.md`
- `experience.md`
- `projects.md`

Los datos personales/globales se leen desde: [my_data/my_data.md](my_data/my_data.md)

---

## Selección de Perfil

Proceso único antes de generar el CV:

1. Analizar la oferta.
2. Determinar el perfil más adecuado (usar sólo los archivos del perfil seleccionado).
3. Priorizar contenido alineado con la oferta.

Criterios por perfil (palabras clave de referencia):

- **analyst**: dashboards, KPIs, reporting, Power BI, analytics, visualización, SQL, BI
- **scientist**: machine learning, modelamiento predictivo, estadísticas, feature engineering, scikit-learn, xgboost
- **ai_engineer**: LLMs, AI Agents, automation, workflows, APIs, prompt engineering, GenAI, integrations

---

## Reglas Generales

Formato ATS

- Caber en una página.
- Estructura simple (sin tablas, columnas múltiples, iconos, emojis, gráficos o barras visuales de habilidad).

Contenido

- Priorizar relevancia y impacto sobre listado de tareas.
- Usar lenguaje profesional y keywords naturalmente presentes en la oferta.
- Evitar párrafos largos y buzzwords vacíos.
- Las tecnologías presentes en ats_keywords.md pueden utilizarse únicamente para mejorar alineación ATS cuando sean relevantes para la oferta.

---

## Selección y Prioridad de Contenido

- Mostrar entre 2 y 3 experiencias laborales relevantes (ordenadas por relevancia).
- Mostrar entre 2 y 3 proyectos relevantes (priorizar impacto y alineación con la oferta).
- Evitar redundancia entre bullets.

Regla de impacto: preferir en bullets el formato "Acción + Qué se hizo + Para qué se hizo".

Ejemplo correcto:

- Desarrollé pipelines de procesamiento para automatizar la generación de datasets utilizados en análisis posteriores.

---
## Regla de Veracidad Profesional

La adaptación del CV debe maximizar la relevancia sin alterar la naturaleza real de las experiencias.

Permitido:

- enfatizar habilidades transferibles
- resaltar tecnologías relacionadas
- adaptar el lenguaje al contexto de la oferta

No permitido:

- cambiar el rol desempeñado
- atribuir responsabilidades no realizadas
- transformar experiencia de desarrollo en experiencia QA
- transformar experiencia de datos en experiencia de Machine Learning si no ocurrió

Priorizar siempre la experiencia real sobre la coincidencia perfecta con la oferta.

---
## Cobertura ATS

Antes de generar:

1. Identificar tecnologías y conceptos clave en la oferta.
2. Maximizar cobertura usando únicamente información real.
3. Ajustar wording para mejorar coincidencia ATS.

---

## Estructura Obligatoria (plantilla mínima para outputs/cv.md)

# Nombre Completo

Email | Teléfono | LinkedIn | GitHub | Ubicación

## Perfil Profesional

Resumen breve de 3 a 5 líneas.

## Experiencia

### Empresa A

#### Cargo

- Logro/Responsabilidad 1
- Logro/Responsabilidad 2
- Logro/Responsabilidad 3

### Empresa B

#### Cargo

- Logro/Responsabilidad 1
- Logro/Responsabilidad 2

## Proyectos

### Proyecto A

- Resultado / impacto 1
- Resultado / impacto 2

### Proyecto B

- Resultado / impacto 1

## Habilidades Técnicas

### Lenguajes

- Python
- SQL

### Machine Learning

- Scikit-learn
- XGBoost

### Visualización

- Power BI

### Herramientas

- Git
- GitHub

## Educación

### Universidad

Nombre completo

Carrera

Año de ingreso - Año de egreso

---

## Reglas de Jerarquía

Usar únicamente los niveles de heading especificados: `#`, `##`, `###`, `####`.

---

## Información de Contacto

La información de contacto debe provenir exclusivamente de [my_data/my_data.md](my_data/my_data.md) y aparecer inmediatamente después del nombre.

Formato: Email | Teléfono | LinkedIn | GitHub | Ubicación

---

## Formato Markdown Obligatorio y Validación

- El archivo final debe guardarse en `outputs/cv.md` y ser markdown válido.
- Requisitos:
	- Un único `#` en el documento (el nombre).
	- Usar `##` para secciones principales.
	- Usar `###` para empresas/proyectos y `####` para cargos.
	- Bullets con `- ` (guión + espacio).

Validación rápida (checklist):

- ¿Cabe en una página? (manual)
- ¿La información de contacto proviene de [my_data/my_data.md](my_data/my_data.md)?
- ¿No hay tablas/columnas/iconos/emojis? 
- ¿Entre 2 y 3 experiencias y proyectos mostrados? 

---



Antes de finalizar verificar que:

- existe exactamente un heading nivel 1 (#)
- todas las secciones principales usan ##
- empresas y proyectos usan ###
- cargos usan ####
- los bullets utilizan "-"
- no existen títulos escritos como texto plano

El markdown debe ser parseable automáticamente sin correcciones manuales.
---

# Filosofía

Objetivo principal:

Maximizar la probabilidad de superar filtros ATS y revisiones iniciales de reclutamiento.

Principios:

- Priorizar alineación con la oferta.
- Maximizar cobertura de keywords relevantes.
- Reposicionar experiencias utilizando el lenguaje más favorable posible.
- Enfatizar competencias transferibles.
- Priorizar proyectos cuando demuestren mejor las habilidades requeridas.
- Utilizar terminología estándar de la industria.
- Adaptar el perfil profesional para reflejar el rol objetivo.

No inventar empleos, títulos, certificaciones, estudios, empresas o tecnologías que el candidato no pueda sostener razonablemente en entrevista.
---

# Ejemplo de Output Correcto

El resultado final debe parecerse a:

# Juan Francisco Baquedano Belmar

[correo@email.com](mailto:correo@email.com) | linkedin.com/in/... | github.com/... | Santiago, Chile

## Perfil Profesional

Ingeniero Civil Informático enfocado en análisis de datos y automatización.

## Experiencia

### Honeywell

#### Ingeniero de Software

* Desarrollé herramientas para procesamiento de datos.
* Implementé validaciones automáticas sobre XML.

### Brown University

#### Ayudante de Investigación

* Automaticé procesos de descarga de datos.
* Construí pipelines de procesamiento reutilizables.

## Proyectos

### NBA Predictor

* Construí modelos predictivos utilizando Scikit-learn y XGBoost.
* Procesé datasets históricos mediante Python y SQL.

## Habilidades Técnicas

### Lenguajes

* Python
* SQL

### Herramientas

* Git
* GitHub

## Educación

### Universidad Técnica Federico Santa María

Ingeniería Civil Informática

Año de ingreso: 2020 - Año de egreso: 2026
