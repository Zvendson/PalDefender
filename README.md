![PalDefender Logo](/.github/images/LOGO.jpg)
*LOGO made by [Jia](<https://www.fiverr.com/javeriahjaved/design-a-unique-sports-mascot-esports-and-gaming-logo>)* !

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/T6T014OZZB)
[![Discord Server](https://img.shields.io/badge/-Join%20our%20Discord-111111?style=for-the-badge&logo=discord)](https://discord.gg/bdTxPbwSEW)
[![Static Badge](https://img.shields.io/badge/-Nexus%20Mods-111111?style=for-the-badge&logo=nexusmods)](https://www.nexusmods.com/palworld/mods/451)

# PalDefender

PalDefender protects dedicated Palworld servers from cheats, exploits and crashes. It checks what players do before the server does it, on Windows and on Linux.

## Wiki

**https://zvendson.github.io/PalDefender/**

It covers **PalDefender 1.10.2**, the stable version: installation, commands, settings, file types and the REST API.

### Version 2 (beta)

Version 2 adds roles, events, zones, stored bases and an optional admin window inside the game. It can still have bugs, so try it on a copy of your server first. It has a wiki of its own, one click away in the bar above every page: https://zvendson.github.io/PalDefender/v2/

## Credits

PalDefender 1.X was originally created by [Ultimeit](https://github.com/Ultimeit). PalDefender 2.X is created by [Zvendson](https://github.com/Zvendson).

## Servers at [Physgun](https://phs.gg/paldefender) *(affiliate link)*

[![30% off Palworld servers with the code PALDEFENDER](https://billing.physgun.com/index.php?m=InfralyAffiliate&action=b&id=b53ea5bbdc57f0ad)](https://phs.gg/paldefender)

Physgun rents out game servers, also for Palworld. You can reach all files of your server over SFTP. With the promo code `PALDEFENDER` you pay 30% less on your first payment. The discount counts once; after that you pay the regular price.

## Working on the wiki

`v1` is the wiki of version 1.10.2, `v2` the one of version 2. Both are built into one site.

The English pages in `v2/docs/en` are written by hand, one paragraph to a line. The pages of the other languages are made from them and from `v2/translations/<language>.json`, so do not edit those by hand. In `v1`, every language is written by hand.

```sh
pip install -r requirements.txt
python v2/tools/translate.py --gaps fr gaps.json   # what is missing in French
python v2/tools/translate.py --merge fr gaps.json  # takes it over once it is translated
python v2/tools/translate.py --build               # writes v2/docs/<language>
mkdocs serve -f v2/mkdocs.yml                      # version 2 alone, follows your changes
mkdocs serve -f v1/mkdocs.yml                      # both together
```

A push to `main` publishes both.
