# 7. Desarrollo

## 7.1 Tecnologías y versiones

La API está en Java 21 y la app en Java 17, con Android Studio Panda 4 (JBR 21) y Gradle 9.4.1. La app compila con compileSdk 36.1 y minSdk 26, así que funciona desde Android 8.0, y usa AndroidX appcompat 1.8.0 y Material 1.14.0 para los componentes de Material 3 y MVVM. La base de datos es MySQL 9.7.2 LTS con Connector/J 9.7.0, las pruebas usan JUnit 6.1.3 (API) y 4.13.2 (app) y los diagramas están hechos con draw.io 31.5.3.

La API no usa ningún framework web. El servidor es el `HttpServer` que trae el JDK (Oracle, s. f.-a) y los datos se leen con JDBC y `PreparedStatement` (Oracle, s. f.-b). Lo elegí así para programar a mano lo que un framework daría hecho (rutas, filtros, JSON y transacciones) y poder explicarlo en la defensa. Por lo mismo, la app usa `HttpURLConnection` en lugar de Retrofit.

## 7.2 Arquitectura

El sistema tiene tres capas (figura 6). La app solo conoce la API, y la API entra en la base de datos con un usuario de MySQL que puede leer y modificar filas pero no crear ni borrar tablas.

En la API, una petición entra por el `Enrutador`, que comprueba el token, el rol y el estado del usuario y llama al servicio, y este al repositorio. Si una regla no se cumple, el servicio lanza un `ErrorNegocio` con su código HTTP y el `Enrutador` lo convierte en un JSON con los campos `error` y `mensaje`, así que la app recibe siempre el mismo formato.

La app sigue el patrón MVVM que recomienda Android (Android Developers, 2026c): cada pantalla observa un `ViewModel` que guarda el estado en `LiveData` y pide los datos a un repositorio que usa `ClienteApi` en un hilo secundario, porque Android no permite usar la red en el hilo de la interfaz (Android Developers, 2026b). La figura 4 (apartado 5.4) resume las clases de negocio y los diagramas completos están en `docs/diagramas`.

![Figura 6. Arquitectura](figuras/01-arquitectura-resumen.png "alto 4.4")

*Figura 6. Arquitectura del sistema en tres capas. Fuente: elaboración propia.*

## 7.3 Requisitos y seguridad

Escribí los requisitos en la fase de diseño, cada uno con su identificador. Hay **30 funcionales** de la primera fase (RF-01 a RF-30), todos implementados, y de los 13 de segunda fase está hecha la cita a mano (RF-P2-02). Los **53 no funcionales** se reparten en seguridad, rendimiento, usabilidad, compatibilidad, mantenibilidad y privacidad, y los que no he cumplido se indican en el apartado 8.2.

Para los de seguridad tomé como referencia OWASP MASVS 2.1.0 (OWASP Mobile Application Security, 2024) y la guía de OWASP sobre contraseñas (OWASP Cheat Sheet Series, s. f.). Las contraseñas se guardan con PBKDF2-HMAC-SHA256 y 600.000 iteraciones, y el token de sesión es un JWT que programé a mano con la clase `Mac` siguiendo la RFC 7519 (Jones et al., 2015) y la RFC 8725 (Sheffer et al., 2020), de modo que la API solo acepta HS256. La app guarda el token cifrado con una clave del Android Keystore (Android Developers, 2026a), y tras 5 intentos fallidos en 15 minutos la API responde 429. En el equipo de desarrollo, cada cálculo de PBKDF2 tardó unos 0,75 s, así que el servidor atiende con 8 hilos para que un inicio de sesión no deje en espera a las demás peticiones.

## 7.4 Concurrencia: el cupo diario

El caso más delicado aparece cuando dos clientes piden cita para el mismo día a la vez. El índice único impide dos citas activas a la misma hora (apartado 5.2), pero ningún índice cuenta filas, así que no puede impedir que se supere el cupo: si dos peticiones cuentan las citas del día al mismo tiempo, las dos ven sitio y las dos insertan.

`ServicioCitas` lo resuelve con un bloque `synchronized` sobre un cerrojo por fecha guardado en un `ConcurrentHashMap`. Dentro van, en una sola transacción, la cuenta de citas activas, la inserción y el `COMMIT`. Las peticiones del mismo día se ponen en fila y las de días distintos no se esperan. Si aun así llegaran dos citas a la misma hora, MySQL las frena con el error 1062, que la API traduce a `409 hueco_ocupado`. El núcleo está en `ServicioCitas`, donde el bloque `synchronized` toma el cerrojo de la fecha y, ya dentro de la transacción, se cuenta antes de insertar.

```java
synchronized (cerrojos.computeIfAbsent(fecha, f -> new Object())) {
    return reservar(clienteId, fecha, hora);
}
// dentro de reservar(), en una sola transacción:
if (citas.contarActivas(conexion, fecha) >= tramo.cupo()) {
    throw new ErrorNegocio("dia_lleno", 409, "Ese día ya está completo.");
}
```

La prueba `PruebaConcurrenciaCupo` lanza 5 hilos a la vez con un `CountDownLatch` y un repositorio «lento» que espera 300 ms después de contar, para favorecer la condición de carrera (tabla 6).

| Caso | Resultado |
|---|---|
| Cupo 1, horas distintas, sin `synchronized` | Se crean 5 citas en un día con cupo 1 |
| Cupo 1, horas distintas, con `synchronized` | Se crea 1 cita y las otras 4 reciben `dia_lleno` |
| Cupo 5, misma hora, sin `synchronized` | Se crea 1 cita y las otras 4 reciben `hueco_ocupado` gracias al índice único |

*Tabla 6. Resultados de la prueba de concurrencia del cupo. Fuente: elaboración propia.*

El cerrojo vive en la memoria del proceso. Con dos copias de la API habría que llevar el bloqueo a la base de datos, por ejemplo con `SELECT ... FOR UPDATE` sobre una fila por fecha. La figura 7 recoge la secuencia completa de la reserva.

![Figura 7. Secuencia de la reserva](figuras/06-secuencia-resumen.png "alto 4.6")

*Figura 7. Secuencia de la reserva: bloqueo por fecha, cuenta, inserción y confirmación. Fuente: elaboración propia.*

## 7.5 Diario de desarrollo

Llevé un diario durante todo el desarrollo. La tabla 7 resume los problemas que más me costaron y cómo los resolví, y el diario completo está en `docs/memoria/anexos-completos` del repositorio.

| Fecha (2026) | Etapa | Problema y solución |
|---|---|---|
| 30-09 a 09-10 | Inicio y diseño | Cerré el alcance y dejé fuera métricas, nóminas y avisos. MySQL no tiene índices únicos parciales y lo resolví con la columna `hora_ocupada`. Una revisión de coherencia entre diagramas, mockups y requisitos encontró 12 fallos, como un mockup que enseñaba el precio al cliente, y los corregí antes de programar. |
| 10-10 a 14-10 | API | `HttpServer` atiende en un solo hilo si no se le da un `Executor` y solo reparte por prefijo, lo que me obligó a escribir un `Enrutador` propio. La prueba de cinco hilos metió cinco citas en un día con cupo uno y me hizo entender la condición de carrera. |
| 15-10 | App en el emulador | Recorrí el flujo completo con datos reales y aparecieron ocho fallos, como las horas pegadas a la izquierda porque el manifiesto tenía `supportsRtl="false"`. |
| 16-10 y 17-10 | Cita a mano | Hice la primera función de la segunda fase. Lo más delicado fue el giro de pantalla, porque el diálogo tenía que conservar lo elegido sin que el desplegable filtrara la lista de clientes. |

*Tabla 7. Diario de desarrollo resumido. Fuente: elaboración propia.*

## 7.6 Pruebas

Las 144 pruebas automáticas y el recorrido manual en el emulador se resumen en la tabla 8.

| Conjunto | Qué comprueba | Resultado |
|---|---|---|
| Esquema (21 pruebas SQL) | Índice único de citas activas, restricciones `CHECK` y claves foráneas | 21 de 21 correctas |
| API, unitarias e integración contra MySQL | Contraseñas, token, limitador, huecos, horarios, servicio de citas, concurrencia y la API completa por HTTP | 97 de 97 en verde |
| App, unitarias | Modelos desde JSON, calendario, fechas y validaciones | 26 de 26 en verde |
| Recorrido manual en el emulador | Flujo completo de cliente y barbero, cita a mano, tema oscuro y cierre de sesión | Correcto, con 17 capturas |

*Tabla 8. Resumen de las pruebas. Fuente: elaboración propia.*

Las pruebas de integración usan una base de datos aparte y un reloj que se puede mover, para comprobar reglas como «no se puede pedir una hora pasada» sin depender de la hora real. Los casos manuales, con sus pasos y su resultado, están en el anexo IV. Lint no da errores. No llegué a hacer pruebas instrumentadas con Espresso ni a medir la consulta de huecos con `EXPLAIN`, y lo recojo como mejora en las conclusiones.
