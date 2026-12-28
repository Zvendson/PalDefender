# Bases

PalDefender can store a whole base and put it back later. That saves you when a base was destroyed by mistake.

![A base is destroyed and put back](../../assets/client/undo-base.mp4)

## Stored bases {#stored}

Before an admin destroys a base, in whatever way, PalDefender stores it. You can also store one at any time. A stored base holds its buildings, what is in its chests and machines, and the Pals working there. The guild chest is not part of a base.

![The stored bases](../../assets/client/stored-bases.png)

Bases that players take down or raids destroy are **not** stored.

### Put it back {#put-back}

*Put back* under *Guilds > Stored bases*, or `/putbackbase last`. The server keeps running, and nobody of the guild has to be online.

- Nothing is made twice: Pals, weapons and armor that are somewhere else by now stay there.
- Ordinary items that somebody took out before the base was destroyed do come back.
- It is refused while the base still stands, when the guild is gone or has all the bases it may have, and when another base is too close.

### Put up a copy {#copy}

*Copy* puts the same buildings up at another place, for any guild. That is good for starter bases and event places. It also works in another world: copy the file from `PalDefender/StoredBases` there.

![Copying a base for another guild](../../assets/client/copy-base.png)

- You choose the place and the direction. The ground is not checked: a base from a slope fits only a slope like it.
- Pals are never copied. What the chests hold comes along only when you tick it, and then exists twice.
- The base limits of the guild and the world count for copies as well.

### How long they are kept {#kept}

What PalDefender stored by itself goes after 90 days, or when there are 200 newer ones. What you stored yourself stays until you delete it.

## Inactive bases {#inactive}

*Guilds > Inactive bases* lists the bases of guilds nobody of whom was online for a number of days. Tick those you want to remove. PalDefender never destroys a base by itself.

- Before each base, PalDefender looks again whether somebody of the guild was online in the meantime.
- Each one is stored first, so it can be put back.
- If PalDefender does not know for every member when they were last online, the base cannot be ticked.
