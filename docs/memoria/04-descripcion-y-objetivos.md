# 4. Descripción y objetivos

## 4.1 Descripción del prototipo

El prototipo tiene tres piezas. La **app Android** está escrita en Java con vistas XML, Material 3 y el patrón MVVM, y funciona desde Android 8.0 (API 26). La **API REST**, en Java 21 sobre el servidor HTTP del JDK y sin frameworks, aplica las reglas del negocio y es la única que accede a **MySQL 9.7**, donde se guardan usuarios, invitaciones, horarios, excepciones y citas en cinco tablas.

El **cliente** se registra con una invitación, espera a que lo aprueben, consulta sus citas y reserva dentro de las dos próximas semanas. El **barbero** aprueba o bloquea clientes, confirma o rechaza solicitudes, mira la agenda, registra si el cliente vino y crea citas a mano. También fija horarios, cupos, vacaciones y aperturas extra. Solo las citas pendientes y confirmadas ocupan hueco y cuentan para el cupo, así que cancelar o rechazar una cita libera su hora. Las pantallas se explican en el anexo II, y los estados y las restricciones en el III.

## 4.2 Objetivo general

Desarrollar una aplicación Android, con su API y su base de datos, que permita a un barbero que trabaja desde casa gestionar las citas de su propia clientela con acceso por invitación, cupo diario y sin riesgo de reservas duplicadas, de forma más sencilla que las plataformas del mercado.

## 4.3 Objetivos específicos

1. Diseñar una base de datos relacional en MySQL que impida por sí misma dos citas activas a la misma hora del mismo día.
2. Programar una API REST en Java, sin frameworks, que autentique a los usuarios con contraseñas protegidas y tokens firmados y que separe lo que puede hacer cada rol.
3. Asegurar que el cupo diario se respeta aunque varios clientes pidan cita a la vez, y demostrarlo con una prueba automática de hilos concurrentes.
4. Construir una app Android en Java con arquitectura MVVM que cubra las pantallas de cliente y barbero sin bloquear el hilo principal con la red.
5. Comprobar el funcionamiento con pruebas unitarias y de integración y con un recorrido completo en el emulador, documentado con capturas.
