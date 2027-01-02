# PalDefender をインストールする

Windows または 64 ビット版 Linux で動く、Palworld の専用サーバーが必要です。まだサーバーを探している方は、私たちの[パートナー](../partnerships.md)をご覧ください。

!!! warning "バージョン 2 はベータ版です"
    まだ不具合がある可能性があります。まずサーバーのコピーで試し、動かないところをお知らせください。安定版は 1.10.2 で、[専用の Wiki](https://zvendson.github.io/PalDefender/) があります。

[GitHub Releases](https://github.com/Zvendson/PalDefender/releases) からバージョン 2 の最新ベータ版をダウンロードします。

## Windows {#windows}

1. サーバーを停止します。
2. `PalDefender_Windows.zip` を展開します。中に `PalDefender.dll` と `d3d9.dll` があります。
3. 両方のファイルを `Pal/Binaries/Win64` に入れます。`PalServer-Win64-Shipping.exe` と同じ場所です。
4. いつもどおりサーバーを起動します。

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

Discord への通知と稼働状況の送信には `libcurl4` が必要です（Debian と Ubuntu では `sudo apt install libcurl4`）。なくても、ほかの機能はすべて動きます。ARM サーバーには対応していません。

1. サーバーを停止します。
2. `PalDefender_Linux.zip` を展開し、`PalDefender.so` を `Pal/Binaries/Linux` に入れます。
3. サーバーを実行するユーザーが、そのフォルダーに書き込めることを確認します。
4. PalDefender が最初に読み込まれるようにして、サーバーを起動します。パスはフルパスで指定します：

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

systemd を使う場合は、ユニットの `[Service]` の部分に次の行を追加します：

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    シェルスクリプトからサーバーを起動する場合は、`exec` を使ってください。そうしないと `docker stop` がサーバーに届かず、PalDefender が終了前にワールドを保存できません。

## Linux で Windows 版サーバーを使う {#windows-server-on-linux}

Windows 版は、Wine や Proton でも動きます。Windows の手順に従ってください。Wine や Proton の準備はご自身でお願いします。

## 動いているか確認する {#is-it-running}

サーバーの起動時に、コンソールに次のように表示されます：

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` と表示された場合、たいていは PalDefender がフォルダーを作れなかったことが原因です。サーバーがファイルと同じ場所に書き込めるか確認してください。初期設定では、保護なしで動かないように、サーバーが停止します。

## アップデート {#update}

1. 新しいバージョンのリリースノートを読みます。バージョン 1 から移行する場合は、[このページ](upgrade.md)をお読みください。
2. サーバーを停止し、`PalDefender` フォルダーのコピーを作ります。
3. ファイルを新しいものに置き換え、サーバーを起動します。

自分で変えた設定が、アップデートで変わることはありません。新しい設定は、初期値で追加されます。

## 外す {#remove}

サーバーを停止し、`PalDefender.dll` と `d3d9.dll` を削除します。Linux では `LD_PRELOAD` の指定を外します。`PalDefender` フォルダーには、設定、BAN、履歴が入っています。もう必要ない場合だけ削除してください。
