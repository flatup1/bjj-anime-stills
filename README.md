# 寝技素材からアニメ調静止画を作るプロジェクト

MY PASSPORTにある柔術・寝技の写真や動画を探した、このチャットの作業を保存するリポジトリです。最初の制作対象は、写真・画像を元にしたアニメ調の静止画です。

GitHub（公開）：https://github.com/flatup1/bjj-anime-stills

## 他のAIから読む入口

- [READMEの本文](https://raw.githubusercontent.com/flatup1/bjj-anime-stills/main/README.md)
- [素材台帳（JSON）](https://raw.githubusercontent.com/flatup1/bjj-anime-stills/main/catalog/media.json)
- [静止画11枚の制作候補（JSON）](https://raw.githubusercontent.com/flatup1/bjj-anime-stills/main/batches/001-anime-stills.json)
- [作業記録](https://raw.githubusercontent.com/flatup1/bjj-anime-stills/main/docs/SESSION.md)

プレビュー画像も公開しています。素材IDを2桁にした `01.jpg`〜`25.jpg` が `outputs/寝技の素材一覧/プレビュー/` にあります。大きな元動画・元写真は外付けドライブへの参照なので、GitHubから原本は取得できません。画像生成は未実行です。

## 現在の状態

- 素材25件を選定：実写動画12本、写真・切り出し静止画11枚、既存の解説アニメ2本。
- 写真・静止画11枚を制作候補として登録。新規のアニメ調画像はまだ生成していません。
- 絵柄・出力サイズ・1素材あたりの生成枚数は未指定です。
- 海外の方との練習を探す手掛かりは既存の「外国人ゲスト」というファイル名です。人物の国籍は未確認です。

## ファイル

| 場所 | 内容 |
|---|---|
| `catalog/media.json` | 選定した25素材の参照先・説明・動画内の位置 |
| `batches/001-anime-stills.json` | 静止画11枚の制作候補と進捗。未生成 |
| `prompts/anime-still.txt` | 寝技の姿勢を保つための生成指示のひな形 |
| `scripts/rebuild_gallery.py` | 素材を確認し、画像付き一覧を再作成 |
| `outputs/寝技の素材一覧/一覧.html` | ローカルで開く画像付き一覧 |
| `docs/SESSION.md` | このチャットで決まった内容と残っている作業 |
| `AGENTS.md` | オーナー指定のColab・Google Cloud料金ルール |

## 一覧の確認・再作成

macOS、Python 3.9以降、ffmpeg・ffprobeを使用します。画像付き一覧はブラウザで開けます。

```sh
python3 -m venv work/media-venv
work/media-venv/bin/pip install -r requirements.txt
work/media-venv/bin/python scripts/rebuild_gallery.py --check-only
work/media-venv/bin/python scripts/rebuild_gallery.py
```

原本の標準位置は `/Volumes/MY PASSPORT` です。別のマウント位置では `--media-root '/別の場所'` を付けます。原本への読み取りだけを行い、出力はこのリポジトリの `outputs/` に作成します。

動画・写真の原本はGitに複製せず、シンボリックリンクとして参照します。原本を開くにはPASSPORTが必要です。Gitには素材台帳、プレビュー、一覧、スクリプト、作業記録を保存します。仮想環境・ドライブ全体の探索ログ・生成画像の大容量保存先は除外します。

## 静止画量産の進め方

1. `batches/001-anime-stills.json` に絵柄・縦横比・枚数を設定する。
2. 選んだ原本を見て、`prompts/anime-still.txt` を基に試作する。
3. 腕・脚・関節、人物同士の接触、寝技の姿勢を確認する。
4. 同じ絵柄で残りの素材を作り、各項目に出力パスと実行結果を記録する。

生成先は `outputs/anime-batches/001/` を想定しています。ここはGit管理外です。完成画像を別途保存した上で、生成指示と結果の台帳をコミットしてください。自動生成サービスへの接続や画像生成の実行は、今回のGit化には含まれていません。
