# クライアントをインストールする

クライアントは、自分のゲームに入れる 2 つのファイルです。サーバーには PalDefender 2.0 が必要です。

1. [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases) から `PalDefenderClient.zip` をダウンロードします。
2. ゲームを終了します。
3. `d3d9.dll` と `PalDefenderClient.dll` をゲームのフォルダーに入れます：

| ゲーム | フォルダー |
| --- | --- |
| Steam | `Pal/Binaries/Win64`（`Palworld-Win64-Shipping.exe` と同じ場所） |
| Xbox アプリ | `Pal/Binaries/WinGDK`（`Palworld-WinGDK-Shipping.exe` と同じ場所） |

4. ゲームを起動します。ウェルカム画面が表示されます。

![ウェルカム画面](../../assets/client/welcome.png)

!!! tip "フォルダーの見つけ方"
    **Steam**：Palworld を右クリックし、「管理」から「ローカルファイルを閲覧」を選びます。**Xbox アプリ**：ゲームの横にある 3 つの点から「管理」、「ファイル」、「参照」の順に選びます。

!!! warning "同じ名前の別のファイルに注意"
    サーバーにも `d3d9.dll` がありますが、中身は別のものです。ゲームには `PalDefenderClient.zip` のものを、サーバーには `PalDefender_Windows.zip` のものを使ってください。

## 初期設定 {#setup}

ウェルカム画面で、ホットキー、コントローラー、言語、見た目を選びます。どれもあとから*設定*で変更できます。

![ホットキー、コントローラー、見た目の選択](../../assets/client/welcome-setup.png)

## Xbox アプリ版のゲームの場合 {#xbox}

同じ 2 つのファイルが使えます。サーバーから見ると、Steam 版と Xbox アプリ版は別々のアカウントなので、それぞれに招待が必要です。

![Xbox アプリ版のゲームで開いたウィンドウ](../../assets/client/xbox.png)

## ゲームのアップデート後 {#update}

クライアントは、決まったバージョンのゲームにだけ対応しています。新しいバージョンのゲームでは、対応するクライアントが出るまで無効のままになり、ゲームと同じ場所の `PalDefenderClient.log` にそのことが書かれます。ゲーム自体はいつもどおり動きます。新しいバージョンをダウンロードして、2 つのファイルを置き換えてください。

## 外す {#remove}

`d3d9.dll` と `PalDefenderClient.dll` を削除します。設定は同じ場所の `PalDefenderClient.json` にあります。
