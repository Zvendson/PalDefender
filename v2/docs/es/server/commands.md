# Comandos

Escribe los comandos en el chat del juego, o envíalos por [RCON](rcon.md) sin la barra.

- `<this>` es obligatorio, `[this]` se puede omitir.
- **Player** es un UserId, como `steam_76561190000000000` o `gdk_2535400000000000`, o un PlayerUId. `/iwantplayerlist` los muestra en la lista de jugadores del juego, y también aparecen en los perfiles de la ventana.
- **RCON** indica si un comando también funciona ahí. RCON no tiene un personaje en el juego, así que siempre necesita un lugar o un jugador.
- **Permiso** es lo que necesita un [rol](roles.md) para el comando.

!!! tip "¿Dónde encuentro los ids?"
    [paldeck.cc](https://paldeck.cc/) recoge los ids de [objetos](https://paldeck.cc/items), [Pals](https://paldeck.cc/pals), [tecnologías](https://paldeck.cc/technology), [construcciones](https://paldeck.cc/buildings), [técnicas pasivas](https://paldeck.cc/passives) y [habilidades](https://paldeck.cc/skills). En la ventana lo eliges todo por su nombre.

![Respuestas de PalDefender en el chat](../../assets/server/chat.png)

## Para todos los jugadores {#players}

| Comando | Qué hace |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Escribe solo a un jugador. Aquí también sirve el nombre. |
| `/r <message>`, `/reply` | Responde al último que te ha escrito. |
| `/report <player> <reason>` | Denuncia a un jugador ante los admins. |
| `/setlogin <password>` | Para jugadores con un rol: elige la contraseña. |
| `/login <password>` | Para jugadores con un rol: inicia sesión. |
| `/adminlogin <password>` | Inicia sesión con la contraseña de admin del servidor, como `/AdminPassword`. |

## Moderación {#moderation}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Expulsa a un jugador. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Banea a un jugador para siempre. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Banea durante un tiempo, como `30m`, `12h`, `7d` o `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Banea la dirección IP de un jugador conectado. | ✓ | `Players.Ban` |
| `/banip <address>` | Banea una dirección IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Retira un baneo. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Retira el baneo de una dirección IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Muestra la dirección IP de un jugador. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Añade a un jugador a la lista blanca. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Quita a un jugador de la lista blanca. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Muestra la lista blanca. | ✓ | `Whitelist.View` |
| `/spectate` | Activa el modo espectador del juego. | | `Commands.UseOthers` |
| `/imcheater` | Prueba en ti mismo lo que les pasa a los tramposos. | | `Commands.UseOthers` |

## Jugadores {#characters}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/tp …` | Teletransporta, consulta [más abajo](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Muestra dónde estás tú o dónde está un jugador. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Quita salud: puntos, como `50`, o una parte, como `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Mata a un jugador. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Da experiencia. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Da puntos de estadísticas sin usar. Un número negativo los quita. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Da puntos de tecnología. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Da puntos de tecnología antigua. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Enseña una tecnología, o todas con `all`. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Quita una tecnología, o todas con `all`. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Le pone otro nombre a un jugador. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Convierte a un jugador en maestro de su gremio. | ✓ | `Guilds.SetRank` |

Estos hacen lo mismo para ti y no necesitan un jugador: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Objetos {#items}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Da un objeto. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Da varios objetos, como `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Te da un objeto a ti. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Elimina un objeto. `all` elimina todas las unidades. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Elimina varios objetos. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Vacía `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` o `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Da efigies de un [tipo](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Te da efigies a ti. | | `Players.SetRelic` |

## Pals {#pals}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Da un Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Te da un Pal a ti. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Da un Pal a partir de una [plantilla](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Te da a ti un Pal a partir de una plantilla. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Da un [huevo](#eggs) con ese Pal dentro. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Te da a ti un huevo así. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Da un huevo con un Pal a partir de una plantilla. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Te da a ti un huevo así. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Te da a ti un Jetragon muy fuerte, o un Pal que hace más fuerte a tu personaje. | | `Players.GivePal` |
| `/exportpals [player]` | Guarda todos los Pals de un jugador como plantillas. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Elimina Pals, consulta [más abajo](#deletepals). | ✓ | `Players.DeletePal` |

## Hacer aparecer {#spawning}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Hace aparecer un Pal cerca de ti o en un lugar. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Lo mismo, y cuenta quién hace cuánto daño. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Hace aparecer un Pal a partir de una [plantilla](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Lo mismo, y cuenta el daño. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Hace aparecer un NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Ejecuta una [invocación](summons.md) con sus recompensas. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Restablece plataformas petrolíferas, consulta [más abajo](#resetoilrig). | | `Creative.ResetOilrig` |

## Bases {#bases}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Dice de quién es la base más cercana. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Te teletransporta hasta ella. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | La destruye. PalDefender la guarda antes. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Guarda](bases.md) la base más cercana. | ✓ | `Bases.Store` |
| `/storedbases` | Muestra las 10 bases guardadas más recientes. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Restaura una base guardada. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Coloca una copia donde estás, para tu gremio. | | `Bases.PlaceCopy` |
| `/findbases …` | Encuentra bases que no usa nadie, consulta [más abajo](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Escribe todos los gremios en `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Servidor {#server}

| Comando | Qué hace | RCON | Permiso |
| --- | --- | :-: | --- |
| `/version` | Muestra las versiones del juego y de PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Vuelve a leer los ajustes, la lista blanca y los baneos. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Escribe a todos en el chat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Muestra un aviso grande a todos. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Escribe a un jugador: `msg`, `log`, `ilog`, `vilog` o `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Cambia la hora: de `0` a `23`, `day` o `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Activa o desactiva el PvP hasta que se reinicie el servidor. | | `Commands.UseOthers` |
| `/setting …` | Lee y cambia ajustes del juego en marcha, consulta [más abajo](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Convierte a un jugador en admin del juego, o le retira ese derecho. Termina cuando se va. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Añade una dirección a `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Muestra los ids de todos los jugadores en el menú del juego. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Muestra los ids de las tecnologías o de los aspectos. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Muestra los comandos para RCON. | solo | |

![Una alerta](../../assets/server/alert.webp)

## Tú mismo {#self}

| Comando | Qué hace | Permiso |
| --- | --- | --- |
| `/godmode [on or off]` | Nada te hace daño y no necesitas comida. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Te da un arma que destruye todo lo que alcanza. Desaparece cuando mueres o te vas. Agáchate mientras disparas a un cofre para eliminar también lo que hay dentro. | `Commands.UseOthers` |
| `/bypass [on or off]` | Desactiva para ti las [reglas de las zonas y las reglas para jugadores](zones-and-rules.md#bypass). | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Termina con tus derechos de admin. | |

## Más sobre algunos comandos {#more-about-some-commands}

### /tp {#tp}

| Comando | Quién va adónde |
| --- | --- |
| `/tp <player>` | Tú, hasta el jugador |
| `/tp <player> <player>` | El primer jugador, hasta el segundo |
| `/tp <X> <Y> [Z]` | Tú, a ese lugar del mapa |
| `/tp <player> <X> <Y> [Z]` | El jugador, a ese lugar |
| `/tp home` | Tú, a la base más cercana de tu gremio |
| `/tp oilrig`, `/tp oilrig:Lv60` | Tú, a una plataforma petrolífera: `Lv30`, `Lv55` o `Lv60` |

Sin `Z`, PalDefender busca el suelo.

### /deletepals {#deletepals}

!!! danger "Sin un filtro se eliminan todos los Pals del jugador"
    Un filtro que PalDefender no entiende no elimina nada.

| Filtro | Ejemplo |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` elimina tres como máximo |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` es `lv30`, `lv55`, `lv60` o `all`. `[part]` es `cannons`, `gastanks`, `enemies` o `helicopter`; si falta, toda la plataforma empieza de cero. `/resetoilrig launchers` vuelve a colocar los lanzamisiles destruidos del mundo abierto, algo que el juego nunca hace.

Los jugadores que están en la plataforma solo ven un tanque de gas nuevo después de haberse alejado.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` te lleva a la primera base encontrada, `next` a la siguiente, y `kill` destruye la que estás viendo. La ventana hace lo mismo con una lista, consulta [bases inactivas](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Solo cambia el juego en marcha y se pierde al reiniciar. Los juegos de los jugadores pueden mostrar el valor antiguo. Para cambios permanentes, usa `PalWorldSettings.ini`.

### Huevos {#eggs}

El nombre de un huevo se forma con `PalEgg_`, su elemento y su tamaño, de `01` a `05`, como `PalEgg_Dragon_05`. Los elementos son `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` y `Dragon`.

### Efigies {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
