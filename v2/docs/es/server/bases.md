# Bases

PalDefender puede guardar una base entera y restaurarla más tarde. Eso te salva cuando una base se ha destruido por error.

![Una base se destruye y se restaura](../../assets/client/undo-base.mp4)

## Bases guardadas {#stored}

Antes de que un admin destruya una base, sea como sea, PalDefender la guarda. También puedes guardar una en cualquier momento. Una base guardada contiene sus construcciones, lo que hay en sus cofres y máquinas, y los Pals que trabajan en ella. El cofre de gremio no forma parte de una base.

![Las bases guardadas](../../assets/client/stored-bases.png)

Las bases que desmontan los jugadores o destruyen las incursiones **no** se guardan.

### Restaurarla {#put-back}

*Restaurar* en *Gremios > Bases guardadas*, o `/putbackbase last`. El servidor sigue en marcha, y no hace falta que haya nadie del gremio conectado.

- Nada se duplica: los Pals, las armas y las armaduras que ahora están en otro sitio se quedan allí.
- Los objetos corrientes que alguien sacó antes de que se destruyera la base sí vuelven.
- Se rechaza si la base sigue en pie, si el gremio ya no existe o ya tiene todas las bases que puede tener, y si hay otra base demasiado cerca.

### Colocar una copia {#copy}

*Copiar* coloca las mismas construcciones en otro lugar, para cualquier gremio. Viene bien para bases iniciales y lugares de eventos. También funciona en otro mundo: copia allí el archivo de `PalDefender/StoredBases`.

![Copiar una base para otro gremio](../../assets/client/copy-base.png)

- Tú eliges el lugar y la orientación. El terreno no se comprueba: una base de una ladera solo encaja en una ladera parecida.
- Los Pals nunca se copian. Lo que hay en los cofres solo se incluye si lo marcas, y entonces existe dos veces.
- Los límites de bases del gremio y del mundo también cuentan para las copias.

### Cuánto tiempo se conservan {#kept}

Lo que PalDefender ha guardado por sí solo desaparece a los 90 días, o cuando hay 200 más recientes. Lo que has guardado tú se queda hasta que lo elimines.

## Bases inactivas {#inactive}

*Gremios > Bases inactivas* muestra las bases de los gremios de los que nadie se ha conectado en un número de días. Marca las que quieras eliminar. PalDefender nunca destruye una base por sí solo.

- Antes de cada base, PalDefender vuelve a mirar si entretanto se ha conectado alguien del gremio.
- Cada una se guarda antes, así que se puede restaurar.
- Si PalDefender no sabe de todos los miembros cuándo se conectaron por última vez, la base no se puede marcar.
