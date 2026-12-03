# Anexo III. Documentación técnica de diseño

Este anexo resume la trazabilidad y los estados de una cita. Los diagramas completos están en `docs/diagramas` del repositorio.

## III.1 Trazabilidad

La tabla III.1 cubre RF-01 a RF-29 y la cita manual. RF-30 corresponde a `/api/salud`, sin pantalla ni caso de uso, y se comprueba en el anexo I.

| Caso de uso | Pantalla | Requisitos |
|---|---|---|
| UC01 Registrarse con código | A2 y luego A3 | RF-01, RF-02, RF-03, RF-04, RF-08 |
| UC02 Iniciar sesión | A1 (C3 y D4 para salir) | RF-04, RF-05, RF-06, RF-07, RF-08 |
| UC03 Consultar disponibilidad | C2 | RF-09, RF-10, RF-11 |
| UC04 Solicitar cita | C2 | RF-12, RF-13, RF-14 |
| UC05 Gestionar mis citas | C1 | RF-15, RF-16 |
| UC06 Generar invitación | D4 | RF-17, RF-18 |
| UC07 Aprobar o bloquear cliente | D4 | RF-08, RF-19, RF-20, RF-21 |
| UC08 Gestionar solicitudes | D1 | RF-22, RF-23, RF-24 |
| UC09 Gestionar la agenda | D2 | RF-25, RF-26, RF-27 |
| UC10 Configurar horarios y vacaciones | D3 | RF-11, RF-28, RF-29 |
| Cita a mano (P2, ligada a UC08 y UC09) | D5, diálogo sobre D2 | RF-P2-02 |

*Tabla III.1. Trazabilidad entre casos de uso, pantallas y requisitos. Fuente: elaboración propia.*

## III.2 Estados de una cita

Los estados son pendiente, confirmada, hecha, no vino, cancelada, rechazada y caducada. Solo los dos primeros ocupan hueco y cupo. La caducidad automática está pendiente.
