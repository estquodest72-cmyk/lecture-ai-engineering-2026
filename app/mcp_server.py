"""第6回: 用語集と各回の要点を MCP サーバーとして公開する。

使い方:
    uv run python -m app.mcp_agent --list-tools     # このサーバーが公開するツールを一覧する（APIキー不要）
    uv run python -m app.mcp_server --http          # Streamable HTTP で起動する（http://127.0.0.1:8000/mcp）

引数なしで実行すると stdio（標準入出力）で待ち受ける。これは MCP クライアント（app.mcp_agent など）が
サブプロセスとして起動する使い方なので、手で実行すると入力待ちのまま止まって見える。

第3回では tools.py の関数を agent.py に直接登録した。MCP サーバーにすると、同じ関数を
エージェントのプログラム（app/mcp_agent.py）からも、MCP に対応したほかのソフトウェアからも、
共通の手順で使えるようになる。
"""

import argparse

from mcp.server.mcpserver import MCPServer

from app import tools

# サーバーの名前と説明。クライアントに表示される（設定ファイル側のキー "glossary" とは別物）
server = MCPServer(
    "aie2026-glossary",
    instructions="AIE2026（AIエンジニアリング実践講座）の用語集と各回の要点を提供する。",
)

# 第3回と同じ関数を、そのまま MCP のツールとして公開する。docstring と型ヒントが説明文になる
server.tool()(tools.search_glossary)

# TODO(宿題・基礎): get_lecture_summary も公開しよう
server.tool()(tools.get_lecture_summary)

import json
import random
from app.tools import load_glossary
@server.tool()
def make_quiz(lecture: int) -> str:
    """指定した回の用語から 1つを選び、
    確認問題と答えを返す。
    「第2回の確認問題を出して」のように、
    復習用の問題を求められたときに使う。
    """
    if lecture < 1 or lecture > 13:
        return f"講義は全13回です。{lecture}回の講義は存在しません。"
    # 1. load_glossary() から lecture が一致する用語を集める
    glossary = load_glossary()
    glossary = [g for g in load_glossary() if g["lecture"] == lecture]
    if not glossary:
        return "クイズを作成できません。用語集に項目がありません。"
    # 2. 1 つ選ぶ（random.choice ）
    choice = random.choice(glossary)
    # 3. 問題と答えを文字列で返す（ json.dumps など）
    return json.dumps(
        {
            "term": choice["term"],
            "definition": choice["definition"]
        },
        ensure_ascii=False,
    )

import datetime
@server.tool()
def now() -> str:
    """今の日時を%Y年%m月%d日 %H:%M:%S形式で返す。
    今の日時を尋ねらた時や、今の日時を基準に判断する必要があるときに用いる。
    """
    return json.dumps(
        {
            "now": datetime.datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
        },
        ensure_ascii=False
    )

@server.tool()
def lecture_dates(lecture: int) -> str:
    """指定した回が行われる日付を返す。
    「第2回の講義はいつですか」のように、
    開講日を求められたときに使う。
    """
    L = [
        '2026-10-19',
        '2026-10-26',
        '2026-11-2',
        '2026-11-9',
        '2026-11-16',
        '2026-11-23',
        '2026-11-30',
        '2026-12-7',
        '2026-12-14',
        '2026-12-21',
        '2027-1-12',
        '2027-1-18',
        '2027-1-25'
    ]
    if lecture < 1 or lecture > 13:
        return f"講義は全13回です。{lecture}回の講義は存在しません。"
    else:
        return f"第{lecture}回の講義は{L[lecture]}に行われます。"

def main() -> None:
    parser = argparse.ArgumentParser(description="用語集 MCP サーバー")
    parser.add_argument("--http", action="store_true", help="Streamable HTTP で起動する（既定は stdio）")
    args = parser.parse_args()
    if args.http:
        print("MCP サーバーを http://127.0.0.1:8000/mcp で起動します（Ctrl+C で停止）")
        server.run(transport="streamable-http")
    else:
        # stdio では標準出力がプロトコルの通信路になるので、print してはいけない
        server.run()


if __name__ == "__main__":
    main()
