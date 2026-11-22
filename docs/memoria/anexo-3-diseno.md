# Anexo III. Documentación técnica de diseño

Este anexo resume la trazabilidad, las clases, la reserva y las tablas. Los diagramas completos están en `docs/diagramas` del repositorio.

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

## III.2 Diagramas de clases y de secuencia

La figura III.1 resume las clases de negocio y sus dependencias. La figura III.2 muestra la reserva con bloqueo por fecha (apartado 7.4). Los nombres proceden del código.

![Figura III.1](figuras/04-clases-resumen.png "alto 5.5")

*Figura III.1. Diagrama de clases de negocio de la API. Fuente: elaboración propia.*

![Figura III.2](figuras/06-secuencia-resumen.png "alto 5.8")

*Figura III.2. Secuencia de la reserva: bloqueo por fecha, cuenta, inserción y confirmación. Fuente: elaboración propia.*

## III.3 Estados de una cita y tablas

Los estados son pendiente, confirmada, hecha, no vino, cancelada, rechazada y caducada. Solo los dos primeros ocupan hueco y cupo. La caducidad automática está pendiente.

| Tabla | Qué guarda | Relaciones y restricciones principales |
|---|---|---|
| `usuarios` | Cuenta, contraseña protegida, rol, estado y precio | Usuario y teléfono únicos |
| `invitaciones` | Código, estado y caducidad | `creada_por` y `usada_por` referencian `usuarios` |
| `citas` | Fecha, horas, estado y precio | Cliente como clave foránea; fecha y hora ocupada únicas |
| `horarios_semanales` | Tramo y cupo semanal | Un registro por día, del 1 al 7 |
| `excepciones_dia` | Cierre o apertura en una fecha | Fecha única; `CHECK` de coherencia entre tipo y horas |

*Tabla III.2. Tablas de la base de datos. Fuente: elaboración propia.*

## III.4 Módulos del ciclo

| Módulo | Dónde se aplica |
|---|---|
| Programación multimedia y dispositivos móviles | Ciclo de vida, fragmentos, `RecyclerView`, `LiveData`, red en segundo plano y almacenamiento local |
| Programación de servicios y procesos | Servidor HTTP, hilos, `synchronized`, `CountDownLatch`, PBKDF2 y HMAC |
| Bases de datos | Modelo relacional, restricciones, índice único y transacciones |
| Acceso a datos | JDBC, `PreparedStatement`, repositorios y JSON |
| Programación | Clases, interfaces, `enum`, `record`, excepciones y colecciones |
| Desarrollo de interfaces | Mockups, vistas XML, temas y validación |
| Entornos de desarrollo | Android Studio, Gradle, JUnit, UML y lint |
| Empresa e iniciativa emprendedora | Análisis de mercado (apartado 3.3) |

*Tabla III.3. Aplicación de los módulos del ciclo en el proyecto. Fuente: elaboración propia.*
