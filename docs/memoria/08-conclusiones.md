# 8. Conclusiones y proyección a futuro

## 8.1 Cumplimiento de los objetivos

Los cinco objetivos específicos se han cumplido en lo esencial (tabla 9).

| Objetivo | Cumplimiento |
|---|---|
| 1. Base de datos contra la doble reserva | Cumplido: `hora_ocupada` con índice único y 21 pruebas del esquema |
| 2. API REST en Java sin frameworks | Cumplido: 24 rutas, PBKDF2, token HMAC y rol comprobado en cada petición |
| 3. Cupo seguro ante peticiones simultáneas | Cumplido: con 5 hilos, 5 citas sin cerrojo y 1 con él |
| 4. App Android con MVVM | Cumplido: pantallas de cliente y barbero, con la red en hilos secundarios |
| 5. Pruebas y recorrido en el emulador | Cumplido: 97 y 26 pruebas en verde y recorrido con capturas |

*Tabla 9. Grado de cumplimiento de los objetivos. Fuente: elaboración propia.*

## 8.2 Limitaciones

El prototipo funciona solo en local. Antes de usarlo con clientes reales habría que resolver varias cosas:

- **No hay HTTPS:** la app habla con la API por HTTP sin cifrar, algo aceptable en el emulador pero no en una red real.
- **El cerrojo del cupo vive en la memoria de la API:** con dos copias habría que pasarlo a la base de datos.
- **Faltan pruebas de interfaz con Espresso, `EXPLAIN` y diseño para tableta**, las solicitudes no caducan solas y no hay copia de seguridad automática.
- **Dos citas pueden solaparse media hora**, porque el índice único solo impide la misma hora exacta (regla de la aplicación original).

## 8.3 Trabajo futuro

De la segunda fase ya está hecha la cita que el barbero crea para quien llama por teléfono. Lo siguiente serían las demás funciones P2 (cambio de @usuario, borrado de clientes, caducidad de solicitudes y copia con `mysqldump`), los avisos al cliente, el resumen mensual de ingresos (el precio ya se guarda en cada cita) y publicar la API con HTTPS.

## 8.4 Valoración personal

Este proyecto me ha servido para entender lo que hay debajo de las herramientas que uso a diario. En la versión web Supabase me daba casi todo hecho, y aquí he tenido que programar a mano las rutas, la autenticación y las transacciones. Lo que más me costó fue el cupo diario. Hasta que la prueba con cinco hilos no metió cinco citas en un día con cupo de una, no entendí de verdad qué es una condición de carrera. Si empezara de nuevo, probaría antes la app en el emulador y prepararía el HTTPS desde el principio. Quiero usar Clandestino con mis clientes y, más adelante, ofrecérsela a otros barberos.
