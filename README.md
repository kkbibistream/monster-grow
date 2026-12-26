# 怪獸成長記
2D 網頁遊戲，電腦、手機和平板都能玩：https://kkbibistream.github.io/monster-grow/

- 遊戲數字在 `index.html` 的 `SET`；小怪在 `KIND`，35 隻 BOSS 在 `BL`，裝備材料在 `MAT`；題目在 `BANK` 和 `mathQ`。
- 改了中文字以後，要跑 `tools/build_zhuyin.py` 重做注音字型；破音字在 `PHR`。
- 每次更新，`index.html` 的 `VER`、字型網址的 `?v=` 和 `version.txt` 要一起加 1。
- 注音字型 `zhuyin.woff2` 取自字嗨注音 BpmfHuninn（ButTaiwan/bpmfvs），以 SIL Open Font License 1.1 授權，見 `OFL.txt`。

## 和朋友連線
- 開房間的人的裝置負責算怪獸，其他人直接連過去（WebRTC）。最多 4 人，要有 6 位數號碼，而且開房間的人要按「好」。
- 用 [PeerJS](https://peerjs.com/) 1.5.5（MIT 授權，見 `PEERJS-LICENSE.txt`）和它免費的公開連線服務 `0.peerjs.com` 找到對方。
- 只傳遊戲資料，沒有真名、沒有打字聊天。

## 第 9 版的新東西（數字都在 index.html 最上面）
- 普通攻擊會自動打；`ITEM` 是藥水、食物和手榴彈，`SKILL` 是五種技能，`PRICE` 是弓、夥伴、馬和翅膀的價錢，`HARM` 是馬的防具，`enCost` 是附魔的價錢。
