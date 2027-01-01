# 小芽勇者：怪獸來襲
倖存者類的網頁遊戲，電腦、手機和平板都能玩。只有一個 `index.html` 加上注音字型。

- 可以改的數字在 `index.html` 最上面的 `SET`、`COOL`、`KIND`（怪獸）、`CARD`（升級卡片）；數學題在 `MATH`，唐詩在 `POEM`。
- 商店和價錢在 `SHOP`，坐騎在 `RIDE`，鐵巨人等級在 `GOLEM`，節日在 `holiday()`（農曆用瀏覽器算；2027 年正月另外寫死，因為瀏覽器差一天）。
- 改了中文字以後：跑 `tools/build_zhuyin.py <bpmfvs 資料夾>` 重做字型，再用 `tools/multi.py <bpmfvs 資料夾>` 檢查破音字（寫在 `PHR`）。
- 存檔在瀏覽器的 localStorage（`save`、`load`），五種發瘋的秒數在 `RAGE`。
- 每次更新，`VER`、字型網址的 `?v=` 和 `version.txt` 一起加 1。
- 注音字型取自字嗨注音 BpmfHuninn（ButTaiwan/bpmfvs），SIL Open Font License 1.1，見 `OFL.txt`。
