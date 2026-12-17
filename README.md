# SUR_stats — COMGES 9.1 (Urgencia → APS en ENT) · Tongoy–Guanaqueros

Continuidad de cuidados desde urgencia hacia APS en enfermedades no transmisibles (ENT), con foco en el **SAPU Tongoy y la Posta de Salud Rural Guanaqueros**, y cotejo con la red completa del Servicio de Salud Coquimbo. Fuente: *Reporte COMGES 9_1* (Gestor de Reportes de Urgencia), base anonimizada, ene–dic 2026.

## ⚠️ Nota de vigencia normativa

El indicador "COMGES 9.1" (proceso de urgencia → derivación de ENT a APS con atención efectiva) **ya no forma parte del COMGES 2026**: las *Orientaciones Técnicas COMGES 2026* reorganizan los compromisos en **N°1 a N°6** y no lo incluyen (verificado en el documento oficial, 146 páginas). Se calcula aquí como **indicador interno de gestión del establecimiento**, siguiendo el criterio histórico (marco 2021–2024). No existe meta ministerial 2026.

## Contenido

| Archivo | Descripción |
|---|---|
| `index.html` | Portada del repositorio (enlaza los tres informes). |
| `informe_tongoy_guanaqueros_comges91.html` | **Informe del establecimiento** (Tongoy–Guanaqueros) con criterio de **pertinencia clínica**. Resultado principal. |
| `informe_comges91_sur_tongoy.html` | Informe de la **red completa** (40 establecimientos, criterio crudo). Cotejo con el total. |
| `dashboard_comges91_sur_tongoy.html` | Dashboard interactivo de la red, filtrable por dispositivo. |
| `calcular_comges91.py` | Script reproducible: calcula el 9.1 (+ mensual, por patología, QA) sobre un reporte ya depurado. |
| `criterios_pertinencia.json` | Guía editable de pertinencia (qué seguimiento es atingente por grupo) + lista "a revisar". |
| `.gitignore` | Ignora `*.csv`/`*.xlsx`/`data/` — la base a nivel de registro no se versiona. |

Todos los HTML son **autocontenidos** (Chart.js embebido), con tema claro/oscuro y botón de impresión; funcionan en GitHub Pages sin dependencias externas y publican **solo datos agregados**.

## Resultados

**Tongoy–Guanaqueros (criterio de pertinencia clínica):**
- **COMGES 9.1 = 50,3 %** (IC95 % 42,6–58,0; 80/159 ENT). Madura ene–oct: 54,2 %.
- Con criterio **crudo** (cualquier cita "VISITADO") daba 61,0 %; la depuración por pertinencia (descartar seguimientos no atingentes como la "toma de muestra") baja ~11 puntos.
- Por patología: **HTA 37,9 %** (brecha principal), Diabetes 43,8 %, Asma/EPOC 60,0 %.
- Fuga principal: 61 ENT sin derivación pertinente registrada.

**Red completa (cotejo):** 66,8 % (IC95 % 65,7–67,9; 4.610/6.901 ENT), madura ene–oct 69,1 %; índice de urgencialización C4–C5 = 61,4 %.

## Definiciones operacionales

- **ENT**: HTA (I10–I15), Diabetes (E10–E14), Asma/EPOC (J40–J47).
- **Atención efectiva pertinente**: cita de seguimiento "VISITADO" cuyo tipo de prestación es atingente al diagnóstico de la urgencia (crisis hipertensiva → control cardiovascular/médico; lesión autoinfligida/violencia → salud mental/social; etc.). Depuración caso a caso por el equipo local.
- **Derivación pertinente**: existencia de cita atingente generada desde la urgencia.
- **IC95 %**: método de Wilson.

## Advertencias metodológicas

- **Censura a la derecha** en nov–dic (citas de atenciones recientes aún pendientes): usar la ventana madura.
- **n local bajo** (159 ENT): intervalos amplios; cautela en cortes mensuales/subgrupos.
- Pertinencia definida por **revisión manual**: conviene formalizarla como regla escrita para reproducibilidad.
- La base es el reporte comunal; el foco local se obtiene filtrando Establecimiento de Atención a SAPU Tongoy + PSR Guanaqueros.

## Reproducibilidad mensual

La pertinencia de la atención efectiva es **caso a caso** (una misma prestación puede ser pertinente o no según el diagnóstico), así que no se puede automatizar del todo: el número autoritativo es la **depuración manual** del equipo. El flujo reproducible es:

1. Depurar el reporte del mes siguiendo `criterios_pertinencia.json` (dejar en blanco la cita de seguimiento cuando no es atingente al diagnóstico).
2. Ejecutar: `python3 calcular_comges91.py reporte_depurado.csv` (requiere `pandas`). Entrega el 9.1 con IC95 %, el desglose mensual y por patología, y un **pre-chequeo QA** que marca las prestaciones "a revisar" que hayan quedado como efectivas.

La **carta de control (p-chart)** del informe ayuda a distinguir señal de ruido: con el n local, casi toda la variación mensual es común (no hay que reaccionar a un mes aislado). En 2026, **enero** quedó bajo el límite inferior de control (causa especial a revisar).

## Privacidad (Ley 19.628 / 20.584)

Se publican solo agregados (celdas con n < 5 suprimidas). La columna *Domicilio* del reporte original llegó sin anonimizar y se eliminó. **No subir datos a nivel de registro a este repositorio público** (protegido por `.gitignore`).

---
*Elaboración propia. Documento para validación técnica interna.*
