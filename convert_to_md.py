import os
from typing import Optional

from markitdown import MarkItDown

md = MarkItDown()


def convert_to_md(file_path, output_dir=None):
    """
    ファイルをMarkdownファイルに変換して保存する。
    出力先フォルダが指定されない場合は、入力元と同じフォルダに保存する。
    ファイルパス前後の "" を削除する。

    Args:
        file_path (str): 変換元のファイルのパス。
        output_dir (str, optional): Markdownファイルの出力先ディレクトリ。
                                    指定されない場合は、入力元と同じフォルダ。
    """
    try:
        # ファイルパス前後の "" を削除
        file_path = file_path.strip('"')

        # 出力先フォルダが指定されていない場合は、入力元と同じフォルダを設定
        if output_dir is None:
            output_dir = os.path.dirname(file_path)

        # ファイルをMarkdownに変換
        result = md.convert(file_path)

        # 出力ファイルパスを生成
        file_name = os.path.splitext(os.path.basename(file_path))[0] + ".md"
        output_file_path = os.path.join(output_dir, file_name)

        # Markdownファイルを保存
        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(result.text_content)

        print(f"変換完了: {file_path} -> {output_file_path}")

    except Exception as e:
        print(f"エラー: {e}")


if __name__ == "__main__":
    file_path = input("変換するファイルのパスを入力してください: ")
    output_dir_input = input(
        "Markdownファイルの出力先ディレクトリを入力してください (未指定の場合はEnter): "
    )

    # 出力先ディレクトリが指定されていない場合は、Noneを設定
    output_dir: Optional[str] = output_dir_input or None

    # 出力先ディレクトリが存在しない場合は作成
    if output_dir is not None and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    convert_to_md(file_path, output_dir)
