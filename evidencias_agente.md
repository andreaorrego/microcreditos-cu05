# Evidencia de uso del agente IA — CU05 Consultar listas restrictivas

**Proyecto:** App de Microcréditos — Caso de uso CU05  
**Integrantes:** Manuel Alejandro Bolaños, Miguel Gallego Soto, Andrea Orrego, Alejandro Ospina Mejía  
**Herramientas asistidas:** Gemini / Cursor  

## 1. Resumen del flujo asistido (TDD)
El agente se utilizó como apoyo en tres etapas clave del entregable:
1. **Reestructuración documental:** Organización del informe técnico de pruebas según los seis apartados exigidos (Especificación, Pruebas, Construcción, Validación, Recomendaciones y Conclusiones), conservando intactas las 34 tablas, figuras y casos de prueba (CP10–CP39).
2. **Configuración y verificación de pruebas en rojo (TDD):** Preparación de la suite en `pytest` (`tests/test_solicitud.py`, `tests/test_componente.py`, `tests/test_sistema.py`) y diagnóstico inicial antes de escribir el código productivo (`3 errors during collection` por módulos inexistentes).
3. **Implementación mínima y depuración hasta el verde:** Construcción de `solicitud.py`, `componente.py` y `sistema.py`, y resolución de funciones auxiliares (`va` y `Consultor`) para completar los 6 caminos independientes (`21 passed`).

## 2. Prompts principales utilizados y decisiones técnicas

### Etapa A: Organización del documento técnico
* **Prompt utilizado:** *"¿Podrías organizar el documento Word conforme a lo que me piden en la imagen? (Especificación, Pruebas, Construcción, Validación, Recomendaciones y Conclusiones)"*
* **Resultado y validación humana:** El agente reordenó los capítulos manteniendo las tablas originales y redactó la sección de *Recomendaciones* a partir de las dudas abiertas (`[VALIDAR]`) y los hallazgos de interfaz. Se ajustó manualmente la numeración consecutiva de las figuras e ilustraciones en Word.

### Etapa B: Ejecución de pruebas antes del código (Fase Rojo)
* **Prompt utilizado:** *"¿Cómo ejecuto pytest?" / "PS ...\tests> pytest: El término 'pytest' no se reconoce..."*
* **Resultado y validación humana:** Se ejecutó `python -m pytest -v` desde la raíz del proyecto, obteniendo la evidencia inicial en rojo antes de subir `tests/` a GitHub en el primer commit.

### Etapa C: Implementación de lógica y ajuste de pruebas de camino (Fase Verde)
* **Prompt utilizado:** *"Dame el código completo de solicitud.py, componente.py y sistema.py para que todas las pruebas pasen en verde"* y diagnóstico de fallo en `test_c1_cp10` a `test_c6_cp11`.
* **Resultado y validación humana:** Se implementaron las reglas de negocio (falla segura de ENT03 hacia `"En revisión manual"` y persistencia de trazabilidad antes de notificar en `CP26`). Al ejecutar `pytest`, 15 de 21 pruebas pasaron y fallaron 6 pruebas de camino por falta de los ayudantes `va` y `Consultor`; el agente generó dichos ayudantes y se logró el `21 passed in 0.08s`.