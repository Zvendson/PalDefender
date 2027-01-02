# Instalar PalDefender

Necesitas un servidor dedicado de Palworld en Windows o en Linux de 64 bits. Si todavía buscas uno, mira nuestro [socio](../partnerships.md).

!!! warning "La versión 2 está en beta"
    Todavía puede tener errores. Pruébala primero en una copia de tu servidor y cuéntanos qué no funciona. La versión estable es la 1.10.2 y tiene [su propia wiki](https://ultimeit.github.io/PalDefender/).

Descarga la beta más reciente de la versión 2 desde [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).

## Windows {#windows}

1. Detén el servidor.
2. Descomprime `PalDefender_Windows.zip`. Contiene `PalDefender.dll` y `d3d9.dll`.
3. Pon ambos archivos en `Pal/Binaries/Win64`, junto a `PalServer-Win64-Shipping.exe`.
4. Inicia el servidor como siempre.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Necesitas `libcurl4` para Discord y para la señal de actividad (`sudo apt install libcurl4` en Debian y Ubuntu). Sin él, todo lo demás funciona igual. Los servidores ARM no son compatibles.

1. Detén el servidor.
2. Descomprime `PalDefender_Linux.zip` y pon `PalDefender.so` en `Pal/Binaries/Linux`.
3. Asegúrate de que el usuario que ejecuta el servidor pueda escribir en esa carpeta.
4. Inicia el servidor de modo que PalDefender se cargue primero. La ruta debe ser completa:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Con systemd, agrega esto a la parte `[Service]` de la unidad:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Inicia el servidor con `exec` si lo hace un script de shell. Solo así `docker stop` llega al servidor, y PalDefender guarda el mundo antes de que termine.

## Servidor de Windows en Linux {#windows-server-on-linux}

La versión de Windows también funciona con Wine o Proton. Sigue los pasos para Windows. La configuración de Wine o Proton queda por tu cuenta.

## ¿Está funcionando? {#is-it-running}

La consola lo dice cuando se inicia el servidor:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` significa casi siempre que no pudo crear su carpeta. Revisa si el servidor puede escribir junto al archivo. De forma predeterminada, el servidor se detiene entonces para no funcionar nunca sin protección.

## Actualizar {#update}

1. Lee las notas de la versión nueva. Si pasas desde la versión 1, lee [esta página](upgrade.md).
2. Detén el servidor y haz una copia de la carpeta `PalDefender`.
3. Reemplaza los archivos por los nuevos e inicia el servidor.

Una actualización nunca cambia los ajustes que hiciste. Los ajustes nuevos se agregan con su valor predeterminado.

## Quitar {#remove}

Detén el servidor y elimina `PalDefender.dll` y `d3d9.dll`, o quita `LD_PRELOAD`. La carpeta `PalDefender` contiene tus ajustes, baneos e historial. Elimínala solo si ya no los necesitas.
