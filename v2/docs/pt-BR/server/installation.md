# Instalar o PalDefender

Você precisa de um servidor dedicado de Palworld no Windows ou no Linux de 64 bits. Se ainda está procurando um, veja o nosso [parceiro](../partnerships.md).

!!! warning "A versão 2 está em beta"
    Ela ainda pode ter bugs. Teste primeiro em uma cópia do seu servidor e conte para nós o que não funciona. A versão estável é a 1.10.2 e tem [sua própria wiki](https://zvendson.github.io/PalDefender/).

Baixe o beta mais recente da versão 2 em [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).

## Windows {#windows}

1. Pare o servidor.
2. Descompacte `PalDefender_Windows.zip`. Ele contém `PalDefender.dll` e `d3d9.dll`.
3. Coloque os dois arquivos em `Pal/Binaries/Win64`, ao lado de `PalServer-Win64-Shipping.exe`.
4. Inicie o servidor como sempre.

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

Você precisa de `libcurl4` para o Discord e para o sinal de atividade (`sudo apt install libcurl4` no Debian e no Ubuntu). Sem ele, todo o resto funciona mesmo assim. Servidores ARM não são compatíveis.

1. Pare o servidor.
2. Descompacte `PalDefender_Linux.zip` e coloque `PalDefender.so` em `Pal/Binaries/Linux`.
3. Confira se o usuário que roda o servidor pode gravar nessa pasta.
4. Inicie o servidor com o PalDefender carregado primeiro. O caminho precisa ser completo:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Com systemd, adicione isto à seção `[Service]` da unit:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Se um script de shell inicia o servidor, use `exec` nele. Só assim o `docker stop` chega ao servidor, e o PalDefender salva o mundo antes de encerrar.

## Servidor Windows no Linux {#windows-server-on-linux}

A versão para Windows também roda com Wine ou Proton. Siga os passos para Windows. A configuração do Wine ou do Proton fica por sua conta.

## Está rodando? {#is-it-running}

O console avisa quando o servidor inicia:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` significa, na maioria das vezes, que ele não conseguiu criar a pasta dele. Verifique se o servidor pode gravar ao lado do arquivo. Nesse caso, por padrão, o servidor é encerrado, e assim nunca roda sem proteção.

## Atualizar {#update}

1. Leia as notas da nova versão. Se você vem da versão 1, leia [esta página](upgrade.md).
2. Pare o servidor e faça uma cópia da pasta `PalDefender`.
3. Substitua os arquivos pelos novos e inicie o servidor.

Uma atualização nunca altera as configurações que você fez. As novas são adicionadas com o valor padrão.

## Remover {#remove}

Pare o servidor e exclua `PalDefender.dll` e `d3d9.dll`, ou retire o `LD_PRELOAD`. A pasta `PalDefender` contém as suas configurações, banimentos e histórico. Exclua-a só se não precisar mais deles.
