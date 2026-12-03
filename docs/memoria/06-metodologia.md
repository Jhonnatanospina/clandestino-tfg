# 6. Metodología y planificación

## 6.1 Ciclo de vida

El proyecto sigue un ciclo de vida incremental. Primero diseñé todo el sistema (datos, casos de uso, pantallas y contrato de la API) y después lo construí por piezas que se podían probar solas: la base de datos con sus pruebas, la API con las suyas y, por último, la app contra la API real. Cada incremento terminaba con algo que funcionaba y que el siguiente usaba sin cambios.

De Scrum (Schwaber y Sutherland, 2020) tomé la lista de trabajo por prioridad, los ciclos cortos y la revisión al terminar cada uno, todo adaptado a una sola persona. Eso me dejó ajustar los requisitos sobre la marcha. La **P1** cubría el ciclo completo de la cita, la **P2** ampliaciones como la cita manual, la caducidad de solicitudes y las copias de seguridad, y la **P3** el resumen de ingresos y la caché. Está terminada la P1 y, de la P2, la cita manual. Los requisitos salieron de mi trabajo diario y de la aplicación web, y las 14 decisiones que el plan no resolvía quedaron anotadas en el documento de reglas de negocio.

## 6.2 Planificación y tareas

Repartí el trabajo en las cuatro etapas que pide la guía (figura 5 y tabla 4). El diagrama resume el calendario registrado hasta el 17 de octubre de 2026, y el cierre discontinuo es la previsión que hice entonces. El cierre real se alargó hasta diciembre por las correcciones de la entrega de seguimiento.

![Figura 5. Diagrama de Gantt](figuras/08-gantt-resumen.png "alto 4.5")

*Figura 5. Diagrama de Gantt del proyecto. Fuente: elaboración propia.*

| Etapa | Tareas | Horas |
|---|---|---|
| Inicio | Estudio de la aplicación original, alcance e instalación del entorno | 6 |
| Diseño | Esquema SQL y sus pruebas, entidad-relación, casos de uso, requisitos, mockups, diagramas y contrato de la API | 14 |
| Desarrollo | API con sus pruebas, app de cliente y de barbero, recorrido en el emulador y cita a mano | 40 |
| Cierre | Memoria, anexos, presentación y vídeo de la defensa | 18 |
| **Total** | | **78** |

*Tabla 4. Estimación de dedicación por etapas. Fuente: elaboración propia.*

Compaginé el proyecto con el trabajo, con unas 3 horas al día entre semana y entre 2 y 4 en total durante cada fin de semana, es decir, entre 17 y 19 horas semanales. Para unos 30 días eso da entre 74 y 82 horas, y la tabla usa 78 como estimación central. El reparto por etapas es aproximado, no sale de un registro horario. El diario de desarrollo, con los problemas que más me enseñaron, se resume en el apartado 7.5.

## 6.3 Control de versiones y copias de seguridad

El código está en un repositorio público de GitHub y se trabaja siempre sobre la rama `main`. La dirección es https://github.com/Jhonnatanospina/clandestino-tfg. Las claves están en un `.env` excluido con `.gitignore` y solo se sube un `.env.example`. La base de datos se reconstruye desde `database/schema.sql` y `database/seed.sql`, pero eso no recupera las citas y los clientes añadidos después, así que antes de usar la aplicación con datos reales habrá que guardar exportaciones periódicas con `mysqldump` fuera de la carpeta de trabajo. Esa automatización queda para la segunda fase.

## 6.4 Módulos del ciclo aplicados

El proyecto toca casi todos los módulos del ciclo, y la tabla 5 indica dónde se aplica cada uno.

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

*Tabla 5. Aplicación de los módulos del ciclo en el proyecto. Fuente: elaboración propia.*
