# 5. Contenidos

Este apartado recoge el diseño previo al código: cómo se iban a ver las pantallas, cómo se guardan los datos, qué puede hacer cada usuario y qué clases sostienen la lógica. Dibujé los diagramas en draw.io y los actualicé al terminar para que coincidan con lo programado.

## 5.1 Mockups

Antes de escribir los layouts dibujé once mockups, uno por pantalla y variante. La figura 1 muestra «Pedir cita» y «Agenda», y los once están en el repositorio (`docs/mockups`). La identidad visual es la de la versión web, con el rojo de la marca en la acción principal, blanco y grises en lo demás y la fuente Anton solo en los títulos. Cada pantalla tiene una sola tarea y los botones principales miden al menos 48 dp. La app final respeta los mockups casi por completo, con dos cambios. El calendario de «Pedir cita» enseña solo las dos semanas reservables y la agenda del barbero se quedó en vista semanal.

| | |
|---|---|
| ![Pedir cita](../mockups/C2-pedir-cita.png "alto 7") | ![Agenda](../mockups/D2-agenda.png "alto 7") |

*Figura 1. Mockups de «Pedir cita» y «Agenda». Fuente: elaboración propia.*

## 5.2 Modelo de datos

La base de datos tiene cinco tablas relacionadas (figura 2). Clientes y barbero comparten `usuarios` y se distinguen por el rol. `invitaciones` guarda los códigos de alta de un solo uso, `citas` cada cita con su hora pedida, su hora final, su estado y su precio, `horarios_semanales` el tramo y el cupo de cada día y `excepciones_dia` las vacaciones y los días sueltos de apertura. La tabla 2 resume lo que guarda cada una y sus restricciones principales.

| Tabla | Qué guarda | Relaciones y restricciones principales |
|---|---|---|
| `usuarios` | Cuenta, contraseña protegida, rol, estado y precio | Usuario y teléfono únicos |
| `invitaciones` | Código, estado y caducidad | `creada_por` y `usada_por` referencian `usuarios` |
| `citas` | Fecha, horas, estado y precio | Cliente como clave foránea; fecha y hora ocupada únicas |
| `horarios_semanales` | Tramo y cupo semanal | Un registro por día, del 1 al 7 |
| `excepciones_dia` | Cierre o apertura en una fecha | Fecha única; `CHECK` de coherencia entre tipo y horas |

*Tabla 2. Tablas de la base de datos. Fuente: elaboración propia.*

Quería que no pudiera haber dos citas activas a la misma hora, pero sí varias canceladas o rechazadas en esa hora. PostgreSQL, que usa la aplicación original, lo resuelve con un índice único parcial y MySQL no lo tiene. Lo resolví con una columna generada, `hora_ocupada`, que vale la hora de la cita mientras está pendiente o confirmada y pasa a `NULL` cuando deja de estarlo. Como MySQL admite varios `NULL` en un índice único, el índice `uq_citas_hueco_activo (fecha, hora_ocupada)` solo vigila las citas activas (Oracle, 2026).

Así está definido en `database/schema.sql`:

```sql
hora_ocupada TIME GENERATED ALWAYS AS (
    IF(estado IN ('pendiente','confirmada'),
       COALESCE(hora_final, hora_pedida), NULL)
) VIRTUAL,
UNIQUE KEY uq_citas_hueco_activo (fecha, hora_ocupada),
```

## 5.3 Casos de uso

Hay tres actores (figura 3): el visitante, que aún no tiene cuenta, y el cliente y el administrador (el barbero), que heredan de «usuario registrado». Los diez casos de uso son registrarse con código, iniciar sesión, consultar disponibilidad, solicitar cita, gestionar mis citas, generar invitación, aprobar o bloquear cliente, gestionar solicitudes, gestionar la agenda y configurar horarios. Pedir cita incluye siempre consultar antes la disponibilidad. El anexo III relaciona los casos con pantallas y requisitos. Los flujos completos y las rutas están en `docs/diseno/casos-de-uso.md` del repositorio.

Las figuras 2 y 3 resumen los diagramas; las versiones completas están en `docs/diagramas` del repositorio.

| | |
|---|---|
| ![Diagrama entidad-relación](figuras/02-er-resumen.png) | ![Diagrama de casos de uso](figuras/03-casos-resumen.png) |
| *Figura 2. Diagrama entidad-relación* | *Figura 3. Casos de uso (síntesis)* |

*Fuente de las figuras 2 y 3: elaboración propia.*

## 5.4 Clases y métodos principales

La API se organiza en paquetes por capa y la app en pantallas, modelos de vista y repositorios. El proyecto entero cabe en cinco carpetas:

```
api/       http, servicio, repositorio, modelo, seguridad, herramientas
android/   ui (acceso, cliente, admin), modelovista, datos, modelo, utilidades
database/  schema.sql, seed.sql, pruebas-esquema.sql
scripts/   arranque de MySQL y de la base de datos (Windows)
docs/      memoria, diagramas, mockups, capturas y presentación
```

La tabla 3 recoge las clases que llevan la lógica, y la figura 4 resume las clases de negocio de la API. Los diagramas completos están en `docs/diagramas`.

| Clase | Métodos clave | Qué hace |
|---|---|---|
| `Enrutador` (API) | `registrar`, `despachar` | Busca la ruta de cada petición, comprueba rol y estado y convierte los errores en JSON |
| `ServicioCitas` (API) | `pedir`, `confirmar`, `rechazar`, `crearManual` | Reglas de la cita, con el cerrojo por fecha que protege el cupo |
| `ClienteApi` (app) | `enviar` | Hace la petición HTTP en un hilo aparte y devuelve el resultado al hilo principal |
| `ModeloVistaPedirCita` (app) | carga de días y huecos, envío | Guarda el estado de la pantalla en `LiveData` y sobrevive al giro |

*Tabla 3. Clases y métodos principales. Fuente: elaboración propia.*

![Figura 4. Diagrama de clases](figuras/04-clases-resumen.png "alto 5")

*Figura 4. Diagrama de clases de negocio de la API. Fuente: elaboración propia.*
