# Instalar el cliente

El cliente son dos archivos para tu propio juego. El servidor necesita PalDefender 2.0.

1. Descarga `PalDefenderClient.zip` de [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).
2. Cierra el juego.
3. Pon `d3d9.dll` y `PalDefenderClient.dll` en la carpeta del juego:

| Juego | Carpeta |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, junto a `Palworld-Win64-Shipping.exe` |
| Aplicación Xbox | `Pal/Binaries/WinGDK`, junto a `Palworld-WinGDK-Shipping.exe` |

4. Inicia el juego. Una ventana te da la bienvenida.

![La ventana de bienvenida](../../assets/client/welcome.png)

!!! tip "Encontrar la carpeta"
    **Steam**: haz clic derecho en Palworld y luego en Administrar y Ver archivos locales. **Aplicación Xbox**: los tres puntos junto al juego y luego Administrar, Archivos y Examinar.

!!! warning "Dos archivos distintos con el mismo nombre"
    El servidor también tiene un `d3d9.dll`, pero es otro. Usa el de `PalDefenderClient.zip` para tu juego y el de `PalDefender_Windows.zip` para el servidor.

## Tu configuración {#setup}

La ventana de bienvenida te pregunta por el atajo de teclado, el mando, el idioma y el aspecto. Más tarde puedes cambiarlo todo en *Ajustes*.

![Elegir el atajo de teclado, el mando y el aspecto](../../assets/client/welcome-setup.png)

## En el juego de la aplicación Xbox {#xbox}

Ahí funcionan los mismos dos archivos. Para un servidor, tu juego de Steam y tu juego de Xbox son dos cuentas, así que cada una necesita su propia invitación.

![La ventana en el juego de la aplicación Xbox](../../assets/client/xbox.png)

## Después de una actualización del juego {#update}

El cliente conoce determinadas versiones del juego. En una nueva se queda desactivado hasta que haya un cliente nuevo, y así lo indica `PalDefenderClient.log`, junto al juego. El juego en sí funciona como siempre. Descarga la nueva versión y sustituye los dos archivos.

## Quitar {#remove}

Elimina `d3d9.dll` y `PalDefenderClient.dll`. Tus ajustes están en `PalDefenderClient.json`, junto a ellos.
