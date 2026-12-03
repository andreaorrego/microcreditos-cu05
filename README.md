# CU05: Consultar Listas Restrictivas — App de Microcréditos

Implementación y suite de pruebas automatizadas bajo enfoque **TDD (Test-Driven Development)** para el caso de uso **CU05 (Consultar listas restrictivas)**, desarrollado en el marco de la Unidad 4 de Ingeniería del Software I (Universidad Tecnológica de Pereira).

## Autores
* Manuel Alejandro Bolaños
* Miguel Gallego Soto
* Andrea Orrego

## Profesor
* Alejandro Ospina Mejía

## Estructura del repositorio
```text
microcreditos-cu05/
├── tests/
│   ├── test_solicitud.py      # Pruebas de unidad, parametrizadas y camino básico (CP10–CP18, C1–C6)
│   ├── test_componente.py     # Prueba de integración de componentes y falla de correo (CP26)
│   └── test_sistema.py        # Pruebas de sistema de punta a punta, carga y esfuerzo (CP29, CP34–CP35)
├── solicitud.py               # Lógica de dominio de la clase Solicitud y consulta de listas
├── componente.py              # Componente integrado (VerificacionListas, ConsultorListas, RegistroConsultas, Notificador)
├── sistema.py                 # Flujo completo de solicitud de crédito y control de falla segura (ENT03)
├── evidencias_agente.md       # Registro de prompts y trazabilidad del uso de asistente IA
└── README.md