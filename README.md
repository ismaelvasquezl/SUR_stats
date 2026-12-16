# COMGES 9.1 — Red de Urgencia (Servicio de Salud Coquimbo) · Foco SUR Tongoy–Guanaqueros

Análisis descriptivo y del indicador **COMGES 9.1** (derivación de pacientes con ENT desde urgencia a APS con atención efectiva) a partir del *Reporte COMGES 9_1* del Gestor de Reportes de Urgencia. Periodo **01-01-2026 a 15-12-2026** · **7.649 atenciones** · **40 establecimientos**.

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `informe_comges91_sur_tongoy.html` | Informe completo: resumen ejecutivo, indicador 9.1, cascada, sensibilidad, caracterización (demanda, población, morbilidad, gravedad, oportunidad, red), causas externas, foco Tongoy–Guanaqueros, interpretación salubrista, calidad de datos. Tema claro/oscuro + botón imprimir/PDF. |
| `dashboard_comges91_sur_tongoy.html` | Dashboard interactivo con KPIs y gráficos filtrables por tipo de dispositivo (SAPU, SAR, Hospital, CESFAM, Tongoy–Guanaqueros local). |

Ambos HTML son **autocontenidos** (Chart.js embebido) y funcionan en GitHub Pages sin dependencias externas. Solo contienen **datos agregados**.

## Resultado principal

- **COMGES 9.1 (ene–dic 2026): 66,8 %** (IC95 % 65,7–67,9; 4.610/6.901 ENT).
- **9.1 madura (ene–oct): 69,1 %** — referencia estable, sin los meses censurados.
- Entre los pacientes efectivamente citados, **80 %** asiste. La brecha principal es la **no-generación de la cita de derivación** (16,5 % de los ENT sale de urgencia sin cita), no la inasistencia.
- **Índice de urgencialización (C4–C5): 61,4 %**.

## Definiciones operacionales (POR VALIDAR contra la Ficha Técnica COMGES 2026)

- **ENT**: egresos CIE-10 de HTA (I10–I15), diabetes (E10–E14) y asma/EPOC (J40–J47).
- **Atención efectiva**: cita de seguimiento en APS con `Estado Cita = VISITADO`.
- **Derivación**: existencia de cita APS generada desde la urgencia.
- **Unidad**: atención (principal); persona como sensibilidad.
- **Meta**: no aportada → no se juzga cumplimiento.

## Advertencias metodológicas

- **Censura a la derecha** en nov–dic (citas de atenciones recientes aún pendientes): usar la ventana madura.
- **Tiempo de Atención** ambiguo (no distingue espera de duración) → no se calcula la meta C2 ≤30 min.
- Sin variable **sexo** (no hay pirámide por sexo) ni **denominador poblacional** por establecimiento.
- La base es la **red completa**, no solo el SUR Tongoy.

## Privacidad (Ley 19.628 / 20.584)

- La columna **Domicilio llegó sin anonimizar** (calle y número) → **se eliminó**; el territorio se aproxima por Establecimiento de Inscripción.
- Identificadores ya venían seudonimizados (`ID_PERSONA`, `ID_PROFESIONAL`).
- **No subir datos a nivel de fila a un repositorio público.** Estos HTML publican solo agregados (celdas con n < 5 suprimidas). La base depurada a nivel de registro, si se usa, debe mantenerse privada (añadir a `.gitignore`).

## Reproducibilidad

Procesamiento en Python (pandas); IC95 % por método de Wilson. Pipeline: perfilado → auditoría de calidad → variables derivadas → agregados (`analysis.json`, `dash.json`) → generación de HTML con Chart.js local.

---
*Elaboración propia. Documento para validación técnica interna.*
