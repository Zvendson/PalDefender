# Events

An event does something by itself at the time you choose, also while no admin is online: a boss every evening, a message every hour, gifts on a holiday.

![The events of a server](../../assets/client/events.png)

## Making one {#make}

Open *Events* in the window and press *New event*. It asks for three things:

1. **A name.**
2. **When it runs**: once, again and again, or at a time on certain days of the week. Every time counts to the second. What comes again can have a first run and an end.
3. **What it does**: up to 10 steps, such as writing in the chat, showing a notice, running a [summon](summons.md), spawning a Pal, or giving items, Pals or a kit to everyone online.

![A boss for the weekends of January](../../assets/client/event-form.png)

*Run now* tries an event out at once.

!!! tip "Whose clock?"
    You type the times of your own PC. If the server is in another time zone, the window converts them and shows what the server's clock will say.

## Good to know {#rules}

- An event can wait until enough players are online. If there are too few, that run is left out.
- An event that spawns something runs every 10 minutes at most and needs at least one player online, so that Pals do not pile up.
- If the server was off, a run is made up for when it is less than 10 minutes late.
- You can only make events that do what your own role allows. `Events.Manage` is needed to make them, `Events.View` to see them.
- A server has 50 events at most.

## Ideas {#ideas}

| Event | When | Steps |
| --- | --- | --- |
| Boss of the evening | Every day at 20:00 | A notice, then a summon |
| Restart warning | Every day, 10 minutes before your restart | A notice |
| Rules | Every 2 hours | A line in the chat |
| Winter gift | Once, on 24 December | A kit for everyone online |
| Double weekend | Every 30 minutes, from Friday to Sunday | Experience for everyone online |

??? note "The file Events.json"
    PalDefender reads it again within seconds. `Schedule` has a `Rhythm`:

    | `Rhythm` | Other fields |
    | --- | --- |
    | `Once` | `At`: seconds since 1970 |
    | `Every` | `Minutes` and `Seconds` between two runs, at least 10 seconds together |
    | `Daily` | `MinuteOfDay` and `Seconds` by the clock of the server (`1200` is 20:00), and `Days`: 1 for Sunday, 2 for Monday, 4 for Tuesday and so on, added up. 127 is every day. |

    `Every` and `Daily` may have `From` and `Until`, both in seconds since 1970. For `Every`, `From` is the first run.
