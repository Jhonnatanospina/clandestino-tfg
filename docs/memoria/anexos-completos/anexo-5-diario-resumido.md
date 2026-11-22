# Anexo V. Diario de desarrollo

| Fecha (2026) | Etapa | Qué hice y qué aprendí |
|---|---|---|
| 30-09 a 09-10 | Inicio y diseño | Cerré el alcance y dejé fuera métricas, nóminas y avisos. MySQL no tiene índices únicos parciales y lo resolví con la columna `hora_ocupada`. Una revisión de coherencia entre diagramas, mockups y requisitos encontró 12 fallos, como un mockup que enseñaba el precio al cliente, y los corregí antes de programar. |
| 10-10 a 14-10 | API | `HttpServer` atiende en un solo hilo si no se le da un `Executor` y solo reparte por prefijo, lo que me obligó a escribir un `Enrutador` propio. La prueba de cinco hilos metió cinco citas en un día con cupo uno y me hizo entender la condición de carrera. |
| 15-10 | App en el emulador | Recorrí el flujo completo con datos reales y aparecieron ocho fallos, como las horas pegadas a la izquierda porque el manifiesto tenía `supportsRtl="false"`. |
| 16-10 y 17-10 | Memoria, defensa y cita a mano | Escribí la memoria y la presentación e hice la primera función de la segunda fase. Lo más delicado fue el giro de pantalla, porque el diálogo tenía que conservar lo elegido sin que el desplegable filtrara la lista de clientes. |

*Tabla V.1. Diario de desarrollo. Fuente: elaboración propia.*

La estimación central suma 78 horas (6 de inicio, 14 de diseño, 40 de desarrollo y 18 de cierre). Las comprobaciones de concurrencia y el uso del emulador detectaron errores que no se veían al revisar las pantallas o el esquema por separado.
