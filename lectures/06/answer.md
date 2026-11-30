# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_materials / glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：glossary_search_glossary({'query': 'MCP'})
※https://modelcontextprotocol.io/へのアクセスエラーが生じた為, https://github.com/modelcontextprotocol/modelcontextprotocol/に変えて実行した.
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
- 気づき・疑問：MCPサーバは便利な一方, 意図しない外部通信を発生させる等危険性も感じた.

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：第3回で作成したmake_quizをmcp_server.pyに貼り付けた. その際, 第3回のmake_quizにはinputのlecture(講義回)の判定を用意していなかったので作成した.
- 結果：
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[server] aws: URL に接続（https://knowledge-mcp.global.api.aws）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
申し訳ありませんが、本講座は全13回のため、第99回の講義や確認問題は存在しません。

第1回から第13回までの間で確認問題を作りたい回がありましたら、改めて指定してください！

--- trace ---
[tool call]   glossary_make_quiz({'lecture': 99})
[tool return] glossary_make_quiz -> 講義は全13回です。99回の講義は存在しません。…
[usage] 入力 5,618 tokens / 出力 68 tokens / モデル応答 2 回
- 気づき・疑問：今の日時を取得するtoolと, 講義の開講日を返すtoolを作成し, 第N回の講義は何日後かに答える様にした.

uv run python -m app.mcp_agent --trace "第7回の講義は何日後ですか?"
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[server] aws: URL に接続（https://knowledge-mcp.global.api.aws）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
現在の日時は 2026年11月30日 で、第7回の講義は 2026年12月7日 に行われます。
したがって、第7回の講義は **7日後** です。

関係する回：第7回

--- trace ---
[tool call]   glossary_now({})
[tool call]   glossary_lecture_dates({'lecture': 7})
[tool return] glossary_now -> {"now": "2026年11月30日 03:02:20"}…
[tool return] glossary_lecture_dates -> 第7回の講義は2026-12-7に行われます。…
[usage] 入力 5,969 tokens / 出力 90 tokens / モデル応答 2 回

uv run python -m app.mcp_agent --trace "第2回の講義は何日後ですか?"
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[server] aws: URL に接続（https://knowledge-mcp.global.api.aws）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
現在の日時は 2026年11月30日 ですが、第2回の講義日は 2026年11月2日ですので、既に終了しているか日程が過去の日付になっています。

関係する回：第2回

--- trace ---
[tool call]   glossary_now({})
[tool call]   glossary_lecture_dates({'lecture': 2})
[tool return] glossary_now -> {"now": "2026年11月30日 03:18:46"}…
[tool return] glossary_lecture_dates -> 第2回の講義は2026-11-2に行われます。…
[usage] 入力 5,969 tokens / 出力 84 tokens / モデル応答 2 回
