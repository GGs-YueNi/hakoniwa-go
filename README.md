# 箱庭囲碁シリーズ 分離版

- src/index.template.html : ゲーム本体（コード・HTML・CSS）。画像や音の場所には @@ASSET:...@@ の目印が入っています。消さないでください。
- assets/hana/ : 花庭の画像
- assets/sora/ : 宙箱の画像・BGM・効果音
- assets/MANIFEST.md : コード内の名前とファイルの対応表
- build.py : python build.py  → dist/index.html

動きやUIを変えるときは src/index.template.html だけを編集します。
