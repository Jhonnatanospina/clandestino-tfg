# Anexo IV. Casos de prueba manuales

Las pruebas manuales las hice entre el 15 y el 17 de octubre de 2026 en un emulador con Android 16 (API 36), contra la API y la base de datos locales. El recorrido permitió corregir ocho fallos visuales. Las pruebas automáticas están en el apartado 7.5.

| Id | Caso | Resultado esperado | Resultado |
|---|---|---|---|
| CP-01 a 04 | Configurar horarios, generar invitación, registrar y aprobar al cliente | Horarios guardados; código de 12 caracteres; acceso tras aprobación | Correcto |
| CP-05 y 06 | Pedir cita a las 15:00 y confirmarla a las 15:30 | De pendiente a confirmada a las 15:30 | Correcto |
| CP-07 | Tema oscuro y cerrar sesión | Colores oscuros y vuelta a la entrada | Correcto |
| CP-08 a 15 | Ocho peticiones con `curl`: sin token, token falso, ruta o método inexistentes, JSON roto, cuerpo de 20 KB y usuario inexistente | 200 en la comprobación de salud; 400, 401, 404 o 405 en errores, con código como `no_autenticado` | Correcto |
| CP-16 a 18 | Cita a mano sin datos, en un día cerrado con giro de pantalla y en una hora ya cogida | Aviso, cita confirmada con la selección intacta y `409 hueco_ocupado` | Correcto |

*Tabla IV.1. Casos de prueba manuales. Fuente: elaboración propia.*
