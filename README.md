# tool-python-markdown-converter

PDFやMicrosoft Office形式（Word, Excel, PowerPointなど）のファイルをMarkdownファイルに変換するツールです。
変換処理には [MarkItDown](https://github.com/microsoft/markitdown) を利用しています。

## 概要

- 対応入力形式：PDF、Word、Excel、PowerPointなど、MarkItDownがサポートする各種ファイル形式
- 出力：入力ファイルと同名の `.md` ファイル
- 出力先フォルダを指定しない場合は、入力ファイルと同じフォルダに保存されます

## 動作環境

- OS: Windows
- Python: 3.13 以上（`.python-version` で固定）
- パッケージ管理: [uv](https://docs.astral.sh/uv/)

## セットアップ（利用者向け）

1. [uv](https://docs.astral.sh/uv/getting-started/installation/) をインストールします。
2. 依存パッケージをインストールします。

   ```powershell
   uv sync
   ```

## 使い方

以下のコマンドでスクリプトを実行します。

```powershell
uv run convert_to_md.py
```

実行すると対話形式で入力を求められます。

1. `変換するファイルのパスを入力してください:` → 変換したいファイルのパスを入力します（前後に `"` が付いていても自動的に除去されます）。
2. `Markdownファイルの出力先ディレクトリを入力してください (未指定の場合はEnter):` → 出力先フォルダを指定します。未入力の場合は入力ファイルと同じフォルダに保存されます。

変換が完了すると、以下のようなメッセージが表示されます。

```text
変換完了: C:\path\to\input.pdf -> C:\path\to\input.md
```

エラーが発生した場合は `エラー: <エラー内容>` が表示されます。

## メンテナンス（開発者向け）

### 開発環境の準備

```powershell
uv sync
```

### コードフォーマット

本リポジトリでは [Ruff](https://docs.astral.sh/ruff/) をフォーマッタ／リンタとして使用します。
Ruff は開発依存関係として `pyproject.toml` と `uv.lock` に記録されています。

```powershell
uv run ruff format .
uv run ruff check .
```

### 依存パッケージの自動更新

GitHub Dependabot が `main` ブランチを対象に、毎週月曜日の 09:00（JST）に更新を確認します。
対象は `uv` で管理している Python 依存関係と、GitHub Actions のバージョンです。

- minor / patch 更新をまとめて1件のPRにします。
- major 更新は依存関係ごとの個別PRとして作成します。
- PR は自動マージせず、Windows CI の成功を確認してからレビューします。
- Python 依存関係は既存の `uv lock --upgrade` と同様に、主に `uv.lock` を更新します。

### 主なファイル構成

| ファイル                    | 内容                                          |
| --------------------------- | --------------------------------------------- |
| `convert_to_md.py`          | 変換処理本体（CLIエントリポイント）           |
| `pyproject.toml`            | プロジェクト設定・依存パッケージ定義（uv管理）|
| `uv.lock`                   | 依存パッケージのロックファイル                |
| `.python-version`           | 使用するPythonバージョンの固定（uvが参照）    |
| `.github/dependabot.yml`    | Dependabot の週次更新設定                     |
| `.github/workflows/ci.yml`  | Windows 上での依存関係・Ruff検証              |
| `AGENTS.md`                 | 開発時のエージェント向けTips（Dev Tip）       |
| `.agents/skills`            | エージェント用スキル定義                      |

### 依存パッケージの追加・更新

```powershell
uv add <package-name>
uv lock --upgrade
```

### 開発上の注意点

- Host OS は Windows を前提としています。
- Python は 3.12 以上（本リポジトリでは 3.13 を使用）。
- パッケージ管理には必ず `uv` を使用してください（`pip` 直接利用は避ける）。
- コード整形には必ず `Ruff` を使用してください。
