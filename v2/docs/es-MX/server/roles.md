# Roles y permisos

Un rol dice lo que puede hacer un admin en la ventana y con comandos en el chat. El servidor revisa cada acción.

![Los admins y roles de un servidor](../../assets/client/admins.png)

## Los roles {#roles}

| Rol | Para |
| --- | --- |
| `Owner` | Tú. Puedes hacer todo. Este rol no se puede cambiar, y el servidor siempre conserva un dueño. |
| `Admin` | Personas en las que confías. Casi todo, menos invitar admins, editar roles y usar trampas. |
| `Moderator` | Ayudantes. Observan, advierten, expulsan, banean, teletransportan y atienden reportes, pero no dan nada. |
| `Viewer` | Solo mira: jugadores, mapa, gremios y estadísticas. |
| `Game admin` | Quien inicia sesión con la contraseña de administrador del juego y no tiene otro rol, consulta [más abajo](#game-admin). |

*Nuevo rol* en la página *Admins* crea un rol propio: un nombre y una lista de acciones marcadas. Un cambio se aplica de inmediato, también para los admins que están en línea.

![Crear un rol](../../assets/client/role-editor.png)

- Nadie puede dar un permiso que no tiene, ni cambiar un rol que puede hacer más que el suyo.
- Al principio solo el dueño puede editar roles. `Roles.Manage` permite que otro rol también lo haga.
- Un rol que alguien tiene no se puede eliminar.

## Dar un rol a alguien {#giving}

Hay dos maneras. Ambas están en la página *Admins*.

**Con una contraseña de un solo uso** (funciona para todos los que tienen el cliente): *Invitar a alguien*, elige el rol y comparte la contraseña. El otro jugador entra, presiona `Insert` y la escribe. Funciona una sola vez, y solo durante el tiempo que elegiste.

**A una cuenta** (jugadores de Steam, también sin el cliente): *Dar un rol a una cuenta*, y elige un jugador o escribe un UserId. Tiene el rol en cuanto entra.

!!! warning "Los roles para cuentas necesitan la verificación de la cuenta"
    PalDefender solo da un rol así después de que el juego haya confirmado la cuenta. Eso no ocurre con los jugadores de la app de Xbox, ni en los servidores que se ejecutan con `-NoSteam` o `bUseAuth=False`, donde cualquiera podría hacerse pasar por otra persona. En esos casos usa una contraseña de un solo uso, o una contraseña propia. Esto no le impide jugar a nadie.

## Una contraseña propia {#passwords}

*Pide a todos los que lo tienen una contraseña propia* hace más seguro un rol: sus admins inician sesión cada vez que entran, y hasta entonces el rol no permite nada.

- Con el cliente, la ventana la pide.
- Sin el cliente: `/setlogin <password>` la primera vez, `/login <password>` a partir de ahí.
- Después de cinco contraseñas incorrectas, el jugador tiene que volver a entrar.
- ¿La olvidó? *Restablecer contraseña* en la página *Admins*. El servidor solo guarda un hash Argon2id con sal y no puede mostrársela a nadie.

## Admins del juego {#game-admin}

Quien inicia sesión con `/AdminPassword` o `/adminlogin` y no tiene un rol propio recibe el rol `Game admin`. Puedes cambiar lo que permite, pero no cambiarle el nombre ni eliminarlo. Es solo para comandos: la contraseña de administrador no abre la ventana.

Quien tiene un rol propio solo obtiene lo que ese rol permite, también con la contraseña de administrador. `useAdminWhitelist` y `adminIPs` dicen desde qué direcciones funciona la contraseña.

## Trampas de los admins {#cheats}

Las comprobaciones de trampas nunca expulsan ni banean a un admin. Aun así, la trampa se detiene y se avisa a los demás admins. Para que un rol pueda usar realmente una trampa, márcala en *Trampas que PalDefender les permite*. Entonces la comprobación los deja en paz y no se avisa a nadie.

Nadie puede desactivar las comprobaciones de solicitudes que hacen caer el servidor o que llegan en nombre de otro jugador.

## Nunca permitido {#denied}

*Nunca permitido* en el editor de roles tiene prioridad sobre todo lo que concede el rol. Un rol que tiene todo de *Jugadores* pero nunca debe dar objetos: marca *Jugadores* y prohíbe *Dar objetos*.

## En el archivo {#file}

Los roles están en `PalDefender/AdminClient.json`. `Players.*` significa todo lo que empieza con `Players.`, y `*` significa todo.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` en este archivo desactiva la ventana para todos en este servidor.

## Todos los permisos {#permissions}

Las marcas muestran lo que tienen los roles en un servidor nuevo. El dueño los tiene todos. Algunos incluyen otro: quien puede banear también puede quitar baneos, y quien puede cambiar algo también puede verlo.

La [REST API](../api/index.md#permissions) tiene sus propios permisos, que empiezan con `REST.`

### Jugadores {#p-players}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Ver jugadores y sus perfiles | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Ver ID y direcciones IP | ✓ | ✓ | |
| `Players.Kick` | Expulsar jugadores | ✓ | ✓ | |
| `Players.Ban` | Banear jugadores | ✓ | ✓ | |
| `Players.Unban` | Desbanear jugadores | ✓ | ✓ | |
| `Players.ViewBans` | Ver quién está baneado | ✓ | ✓ | |
| `Players.Warn` | Advertir a jugadores | ✓ | ✓ | |
| `Players.ViewNotes` | Leer notas y advertencias sobre jugadores | ✓ | ✓ | |
| `Players.AddNote` | Escribir notas sobre jugadores | ✓ | ✓ | |
| `Players.DeleteNote` | Borrar notas y retirar advertencias | ✓ | | |
| `Players.SaveReason` | Guardar motivos para todos los administradores | ✓ | | |
| `Players.DeleteReason` | Borrar motivos guardados | ✓ | | |
| `Players.ViewGifts` | Ver regalos para jugadores desconectados | ✓ | | |
| `Players.CancelGift` | Retirar regalos para jugadores desconectados | ✓ | | |
| `Players.TeleportTo` | Teletransportarse a jugadores | ✓ | ✓ | |
| `Players.Watch` | Observar a jugadores | ✓ | ✓ | |
| `Players.Bring` | Traer jugadores hasta uno mismo | ✓ | ✓ | |
| `Players.Hurt` | Herir a jugadores | ✓ | | |
| `Players.Kill` | Matar a jugadores | ✓ | | |
| `Players.GiveItem` | Dar objetos | ✓ | | |
| `Players.DeleteItem` | Borrar objetos | ✓ | | |
| `Players.GivePal` | Dar Pals | ✓ | | |
| `Players.GiveEgg` | Dar huevos | ✓ | | |
| `Players.DeletePal` | Eliminar Pals | ✓ | | |
| `Players.Undo` | Deshacer lo que los admins dieron y borraron | ✓ | | |
| `Players.GiveExp` | Dar experiencia | ✓ | | |
| `Players.SetMoney` | Cambiar dinero | ✓ | | |
| `Players.SetRelic` | Cambiar estatuas de Lifmunk | ✓ | | |
| `Players.ChangeStatusPoints` | Cambiar puntos de estado | ✓ | | |
| `Players.ChangeTechnologyPoints` | Cambiar puntos de tecnología | ✓ | | |
| `Players.ChangeAncientPoints` | Cambiar puntos de tecnología antigua | ✓ | | |
| `Players.LearnTechnology` | Dar tecnologías | ✓ | | |
| `Players.ForgetTechnology` | Quitar tecnologías | ✓ | | |

### Registro en vivo {#p-log}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Ver quién entra, sale y hace trampas | ✓ | ✓ | ✓ |

### Bases {#p-bases}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Ver bases y construcciones | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Destruir bases enteras | ✓ | | |
| `Bases.DestroyInactive` | Destruir bases que ya nadie usa | ✓ | | |
| `Bases.DestroyBuilding` | Destruir construcciones individuales | ✓ | | |
| `Bases.ViewStored` | Ver las bases guardadas | ✓ | | |
| `Bases.Store` | Guardar bases | ✓ | | |
| `Bases.PutBack` | Restaurar bases guardadas | ✓ | | |
| `Bases.PlaceCopy` | Levantar copias de bases guardadas | ✓ | | |
| `Bases.DeleteStored` | Eliminar bases guardadas | ✓ | | |

### Mapa {#p-map}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Ver el mapa | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Teletransportarse a bases | ✓ | ✓ | |
| `Map.TeleportToPoint` | Teletransportarse a cualquier lugar del mapa | ✓ | ✓ | |
| `Map.GoBack` | Volver tras un teletransporte | ✓ | ✓ | |

### Historial {#p-history}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Leer el historial y el chat | ✓ | ✓ | |

### Estadísticas {#p-statistics}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Ver estadísticas | ✓ | ✓ | ✓ |

### Creativo {#p-creative}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Generar Pals | ✓ | | |
| `Creative.SpawnNpc` | Generar NPC | ✓ | | |
| `Creative.Summon` | Ejecutar invocaciones | ✓ | | |
| `Creative.GiveKit` | Dar kits | ✓ | | |
| `Creative.SaveKit` | Crear y cambiar kits | ✓ | | |
| `Creative.DeleteKit` | Borrar kits | ✓ | | |
| `Creative.ResetOilrig` | Restablecer plataformas petrolíferas y lo destruido en ellas | ✓ | | |
| `Creative.RestoreLaunchers` | Volver a poner los lanzamisiles destruidos del mundo abierto | ✓ | | |

### Gremios {#p-guilds}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Ver gremios | ✓ | ✓ | ✓ |
| `Guilds.Create` | Crear gremios | ✓ | | |
| `Guilds.Rename` | Cambiar el nombre de gremios | ✓ | | |
| `Guilds.SetRank` | Cambiar rangos de gremio | ✓ | | |
| `Guilds.Join` | Meter jugadores en gremios | ✓ | | |
| `Guilds.Leave` | Sacar jugadores de gremios | ✓ | | |
| `Guilds.ViewStorage` | Ver cofres de gremio y contenedores | ✓ | | |
| `Guilds.AddItem` | Meter objetos en ellos | ✓ | | |
| `Guilds.DeleteItem` | Borrar objetos de ellos | ✓ | | |

### Mensajes {#p-messages}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Escribir a un jugador | ✓ | ✓ | |
| `Messages.Broadcast` | Escribir a todos | ✓ | ✓ | |
| `Messages.Alert` | Mostrar una alerta a todos | ✓ | ✓ | |

### Chat del equipo {#p-staffchat}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Leer el chat del equipo | ✓ | ✓ | |
| `StaffChat.Write` | Escribir en el chat del equipo | ✓ | ✓ | |

### Reportes {#p-reports}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Ver lo que reportan los jugadores | ✓ | ✓ | |
| `Reports.Handle` | Atender y cerrar reportes | ✓ | ✓ | |

### Eventos {#p-events}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Ver los eventos, lo que el servidor hace por sí solo | ✓ | | |
| `Events.Manage` | Crear y cambiar eventos que hagan lo que el rol permite | ✓ | | |

### Zonas {#p-zones}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Ver las zonas en el mapa | ✓ | ✓ | ✓ |
| `Zones.Manage` | Dibujar, cambiar y eliminar zonas | ✓ | | |
| `Zones.Bypass` | Desactivar para sí mismos las reglas de las zonas con /bypass | ✓ | ✓ | |

### Reglas para jugadores {#p-rules}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Ver las reglas sobre lo que los jugadores no pueden hacer | ✓ | ✓ | |
| `Rules.Manage` | Crear, cambiar y eliminar esas reglas | ✓ | | |
| `Rules.Bypass` | Desactivar para sí mismos esas reglas con /bypass | ✓ | ✓ | |

### Servidor {#p-server}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Ver cómo va el servidor | ✓ | ✓ | ✓ |

### Ajustes del servidor {#p-settings}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Ver los ajustes de PalDefender | ✓ | | |
| `Settings.Change` | Cambiar los ajustes de PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Cambiar los nombres con los que nadie puede entrar | | | |

### Lista blanca {#p-whitelist}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Ver la lista blanca | ✓ | | |
| `Whitelist.Add` | Añadir jugadores a la lista blanca | ✓ | | |
| `Whitelist.Remove` | Quitar jugadores de la lista blanca | ✓ | | |
| `Whitelist.Switch` | Activar y desactivar la lista blanca | | | |

### Admins {#p-admins}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Ver a los administradores | ✓ | | |
| `Admins.Invite` | Invitar administradores | | | |
| `Admins.CancelInvite` | Cancelar invitaciones | | | |
| `Admins.Revoke` | Quitar el acceso a administradores | | | |
| `Roles.Manage` | Editar roles y asignarlos a cuentas | | | |
| `Audit.View` | Leer lo que hicieron los administradores | ✓ | | |

### Comandos del chat y trampas {#p-commands}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Usar los comandos de admin para los que no hay otro permiso, como /setadmin | | | |
| `Cheats.GodMode` | Activar el modo dios para sí mismo | | | |

### Trampas que PalDefender les permite {#p-cheats-bypass}

| Permiso | Qué permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Trampas de objetos | | | |
| `Cheats.Bypass.Spawn` | Generar Pals y funciones de desarrollo | | | |
| `Cheats.Bypass.Spheres` | Palesferas prohibidas o faltantes | | | |
| `Cheats.Bypass.PalStats` | Estadísticas de Pal y habilidades de ataque imposibles | | | |
| `Cheats.Bypass.ImportPals` | Importar Pals prohibidos | | | |
| `Cheats.Bypass.Damage` | Trampas de daño | | | |
| `Cheats.Bypass.Ammo` | Trampas de munición | | | |
| `Cheats.Bypass.Stamina` | Trampas con la energía | | | |
| `Cheats.Bypass.Fly` | Volar sin un Pal | | | |
| `Cheats.Bypass.Distance` | Recoger y abrir desde lejos | | | |
| `Cheats.Bypass.Craft` | Fabricar lo que no está desbloqueado | | | |
| `Cheats.Bypass.Technology` | Tecnologías sin puntos suficientes | | | |
| `Cheats.Bypass.Dupe` | Duplicar objetos | | | |
| `Cheats.Bypass.Containers` | Contenedores e inventarios de otros jugadores | | | |
| `Cheats.Bypass.OthersPals` | Levantar y mover Pals de otros jugadores | | | |
| `Cheats.Bypass.Dismantle` | Desmontar construcciones de otros jugadores | | | |
| `Cheats.Bypass.Rename` | Cambiar el nombre de otros jugadores | | | |
| `Cheats.Bypass.Surgery` | Cirugía de Pals sin el médico | | | |
| `Cheats.Bypass.Rewards` | Recompensas que el juego no debe | | | |
| `Cheats.Bypass.Fishing` | Trampas de pesca | | | |
| `Cheats.Bypass.FleaMarket` | Trampas del mercado de pulgas | | | |
