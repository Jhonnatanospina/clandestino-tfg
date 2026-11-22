# Anexo I. Manual de instalación

El prototipo requiere Windows 10 u 11 de 64 bits, 8 GB de RAM, Android Studio Panda 4 con JDK 21, un emulador Android 16 (API 36) y MySQL Community Server 9.7.2 LTS en ZIP. El manual completo, con `my.ini` y los problemas frecuentes, está en `docs/memoria/anexos-completos` del repositorio.

## I.1 Base de datos y configuración

1. Obtener el proyecto:

```
git clone https://github.com/Jhonnatanospina/clandestino-tfg.git C:\Dev\clandestino-tfg
cd C:\Dev\clandestino-tfg
```

2. Descomprimir MySQL en `C:\Dev\mysql-9.7.2-winx64`, crear `C:\Dev\mysql-data\my.ini` según el manual completo, con `bind-address=127.0.0.1`, e inicializar los datos con `mysqld.exe --initialize`.
3. Copiar `.env.example` a `.env` y completar `DB_USER`, `DB_PASSWORD`, `DB_ROOT_PASSWORD` y `JWT_SECRET`, con una clave aleatoria de al menos 32 caracteres. No subir `.env` al repositorio.
4. Arrancar MySQL, crear las tablas y dar de alta el usuario limitado de la API:

```
scripts\mysql.cmd iniciar
scripts\bd.cmd cargar -Confirmo
scripts\bd.cmd usuario-app
```

## I.2 API y app

Desde `api`, crear el barbero y arrancar la API en PowerShell:

```
$env:JAVA_HOME = 'C:\Program Files\Android\Android Studio\jbr'
.\gradlew.bat crearAdmin --args="barbero +34600111222"
.\gradlew.bat run
```

Comprobar `http://127.0.0.1:8080/api/salud`: debe devolver `{"estado":"ok","base_de_datos":"ok"}`. MySQL escucha en el puerto 3306 y la API en el 8080, solo en `127.0.0.1`.

Abrir `android` en Android Studio y ejecutar la app en un emulador Android 16 con zona Europe/Madrid. La API debe seguir encendida; la app la alcanza en `http://10.0.2.2:8080`.

Las pruebas se lanzan con `scripts\bd.cmd probar` (21 del esquema), `gradlew.bat test` desde `api` (97) y `gradlew.bat testDebugUnitTest` desde `android` (26).
