# Bases

PalDefender puede guardar una base completa y restaurarla más tarde. Eso te salva cuando una base se destruyó por error.

![Una base se destruye y se restaura](../../assets/client/undo-base.mp4)

## Bases guardadas {#stored}

Antes de que un admin destruya una base, sin importar cómo, PalDefender la guarda. También puedes guardar una en cualquier momento. Una base guardada contiene sus construcciones, lo que hay en sus cofres y máquinas, y los Pals que trabajan ahí. El cofre de gremio no es parte de una base.

![Las bases guardadas](../../assets/client/stored-bases.png)

Las bases que los jugadores desmontan o que las invasiones destruyen **no** se guardan.

### Restaurarla {#put-back}

*Restaurar* en *Gremios > Bases guardadas*, o `/putbackbase last`. El servidor sigue funcionando, y nadie del gremio tiene que estar en línea.

- Nada se crea dos veces: los Pals, las armas y las armaduras que ya están en otro lugar se quedan ahí.
- Los objetos comunes que alguien sacó antes de que se destruyera la base sí vuelven.
- Se rechaza si la base sigue en pie, si el gremio ya no existe o ya tiene todas las bases que puede tener, y si hay otra base demasiado cerca.

### Colocar una copia {#copy}

*Copiar* coloca las mismas construcciones en otro lugar, para cualquier gremio. Es útil para bases iniciales y lugares de eventos. También funciona en otro mundo: copia ahí el archivo de `PalDefender/StoredBases`.

![Copiar una base para otro gremio](../../assets/client/copy-base.png)

- Tú eliges el lugar y la dirección. No se revisa el terreno: una base de una ladera solo encaja en una ladera parecida.
- Los Pals nunca se copian. Lo que hay en los cofres solo viene incluido si lo marcas, y entonces existe dos veces.
- Los límites de bases del gremio y del mundo también cuentan para las copias.

### Cuánto tiempo se conservan {#kept}

Lo que PalDefender guardó por sí solo se borra después de 90 días, o cuando hay 200 más recientes. Lo que guardaste tú se queda hasta que lo elimines.

## Bases inactivas {#inactive}

*Gremios > Bases inactivas* muestra las bases de los gremios en los que nadie estuvo en línea durante cierto número de días. Marca las que quieras eliminar. PalDefender nunca destruye una base por sí solo.

- Antes de cada base, PalDefender vuelve a revisar si alguien del gremio estuvo en línea entretanto.
- Cada una se guarda primero, así que se puede restaurar.
- Si PalDefender no sabe de todos los miembros cuándo estuvieron en línea por última vez, la base no se puede marcar.
