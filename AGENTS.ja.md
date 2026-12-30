# Repository Guidelines

[English](AGENTS.md)

## Purpose

AtCoderのコンテスト参加、問題演習、競技プログラミング用ライブラリ、ヒューリスティックの実験をまとめる個人用リポジトリ。

## README Authority

ユーザーが確定した公開方針は `README.md` で確認する。リポジトリの目的、ディレクトリ概要、記録と保守の範囲、使用環境、コードの所有と出典、生成AIの利用方針、ライセンスと免責はREADMEを優先する。

- ユーザーがREADMEの再編集を明示的に依頼しない限り、READMEを変更しない。
- READMEと`AGENTS.md`、`REVIEW.md`、その他の文書が競合する場合は、READMEを維持し、従属する規則や文書を修正する。
- READMEのディレクトリ構成はツリー形式で記す。構成変更時はtreeを実際のtop-level directoryと整合させ、表への置換を提案しない。
- 過去の提出・練習codeへ、READMEが目的としていないportfolio品質、模範解答としての正しさ、現在のstyleへの統一を要求しない。
- `heuristic/`に現時点でcodeがないことや、過去codeに改善余地があることをrepository不備として扱わない。

## AI Assistance Boundary

このリポジトリでの競技プログラミングは、ユーザー本人の問題解決力、コーディング力、アルゴリズムとデータ構造への理解を高めることが目的。AIは、その能力形成を代替または補助する役割を持たない。この境界は、過去問の練習にも適用する。

AIは次の作業を行わない。

- 問題文の要約、問題理解の補助、着眼点の提示
- 解法、アルゴリズム、データ構造、証明、計算量の提案や説明
- 提出コードや練習コードの作成、補完、書き換え、最適化
- 提出コードや練習コードのデバッグ、テスト、実行結果の分析
- ユーザー本人が考えた解法の正誤判定や改善案の提示
- コンテスト成績やスコアへ直接影響する支援

AIの作業範囲は次に限定する。

- ディレクトリやファイルの移動、命名、分割、分類
- README、AGENTS.md、設定ファイルなどの整備
- 過去コードのロジックを変えない機械的な整理
- スニペット管理を目的とした`mylib/`の構成整理、保守、テスト
- `mylib/`を原本とするVS Codeスニペットの生成と同期
- 生成物、仮想環境、Git管理対象の整理

依頼が許可範囲か曖昧な場合は、競技力への支援を行わず、ユーザーへ境界を確認する。`algorithm/`、`training/`、`heuristic/`のコードへ機械的でない変更を加えない。

### Contest Rules

開催中のコンテストでは、ユーザーの個人方針に加えて最新の公式規則を必ず優先する。生成AIの使用が禁止されるコンテストでは、生成AIを一切使用しない。問題文、コード、エラー、実行結果、スコアをAIへ入力しない。

2026年11月8日に公式本文を確認。以下は公式規則の要約であり、READMEとAI Assistance Boundaryに定めた個人方針を緩和しない。

| 対象 | 確認した版・追記 | 公式規則の要点 |
| --- | --- | --- |
| ABC・ARC・AGC | 20261014版 | 開催中は原則禁止。ARCの全DivisionとUnrated参加者も対象。例外は公式の入力条件を守る問題文の翻訳。AIコード補完やコードの言語変換は禁止。 |
| 短期AHC | 20260818版、2026年10月26日・30日の追記 | 開催中は原則禁止。条件付きの問題文翻訳、配布ツール・サンプルプログラムの言語変換、公式に列挙されたコード補完機能だけが例外。 |
| 2部門制の長期AHC：Human Only | 20261026版、2026年10月30日の追記 | 開催中は原則禁止。短期AHCと同種の例外を適用。 |
| 2部門制の長期AHC：With AI | 20261026版 | 生成AIの利用を認め、旧20250616版の自動生成・評価・選別に関する制限は廃止。ただし、他者が開発に関わった非公開のAIモデル・ハーネスは使用不可。本人だけが開発したものや、誰でも利用できるもの（有料を含む）は使用可能。 |

- 翻訳・言語変換の指定プロンプトと入力条件は公式本文で確認する。短期AHCとHuman Onlyの補完機能の例外は、同じサービスのChat・Agent機能まで許可するものではない。
- 短期AHCとHuman Onlyでは、コンテストと無関係な仕事・学業・私生活でのAI利用を公式に許可している。この記載を根拠に、本リポジトリの解法支援へ範囲を広げない。
- ABC・ARC・AGCで事前にAI生成したコードを使う場合は、開始前のWeb公開と、コピー時の参照URL添付が必要。他者がAI生成したコードにも適用され、AI生成と知らなかった場合も例外にならない。公開内容と開始前のタイムスタンプを第三者が確認できることが必要。短期AHCとHuman Onlyでも、事前にAI生成したコードは開始前に公開し、提出コードの該当箇所にURLを記載する。
- ABC・ARC・AGC、短期AHC、Human Onlyでは、検索結果のAIによる概要を閲覧せず、対話型のAI検索を使わない。
- 長期AHCのWith AIは、コンテストのためにAIを使う前に選択する。With AIからHuman Onlyへ変更できるのは開始前だけ。逆方向はコンテストごとの期限まで変更可能。対象コンテストの部門と期限を確認する。
- 過去問練習はこれらの開催中ルールの対象外だが、このリポジトリでは個人方針を適用する。

長期AHCのWith AIなど、公式にAIを利用できる場合も利用を自動的に許可しない。参加時点の公式規則・部門を再確認し、ユーザーがそのコンテストでのAI利用を明示的に決めた場合だけ、READMEとAI Assistance Boundaryに照らして許可範囲を個別に定める。

- [ABC・ARC・AGCの生成AI対策ルール（20261014版）](https://info.atcoder.jp/entry/llm-rules-ja)
- [短期AHCの生成AI利用ルール（20260818版、本文追記あり）](https://info.atcoder.jp/entry/short-ahc-llm-rules-ja)
- [長期AHCの生成AI利用ルール（20261026版、本文追記あり）](https://info.atcoder.jp/entry/long-ahc-llm-rules-ja)

## Local-only Context

- 開催中は対象コンテストの最新の公式規則を先に確認し、許可用途に該当すると確認できないAI、外部Context、Agent toolを使用しない。
- ローカル専用の設定と外部から取得した非公開の情報は、Git 管理対象に複写しない。実装はコード、テスト、README で確認する。
- Commit前にstaged diffを確認し、credential、個人の絶対path・識別子、未承認のprivate materialを除外する。

## Cross-Agent Review

Cross-Agent基盤は、このリポジトリのAI利用境界を緩和しない。Codexを主実装Agent、Claude Codeを独立reviewerとして利用できるのは、上記の許可範囲に限る。最終判断はユーザーが行う。

共通の実装規律は、[Karpathy Guidelinesの固定revision](https://github.com/multica-ai/andrej-karpathy-skills/blob/64723a49ea6117894304eb491f0d32a60570bf45/skills/karpathy-guidelines/SKILL.md)を直接参照する。原則本文はこのリポジトリへ複製しない。このリポジトリではAI Assistance BoundaryとContest Rulesが常に優先し、外部ガイドラインを理由に解法codeの生成、評価、改善へscopeを広げない。

- Reviewの一次資料は、requirement、repository、Git diff、test結果とする。
- Claude Codeは`REVIEW.md`に従い、明示的に修正を依頼されない限りfileを変更しない。
- Claude Codeのfindingはそのまま採用しない。Codexがrepository evidenceとrequirementを確認し、`VALID`、`PARTIALLY_VALID`、`INVALID`に分類してから、成立する問題だけを修正する。
- `algorithm/`、`training/`、`heuristic/`の解法codeは、Cross-Agentによるsemantic reviewの対象外とする。File移動等の機械的変更は、内容をAIへ評価させず、layout test、Git diff、生成物検査で確認する。
- `mylib/`のreviewは、開催中コンテストと無関係であり、ユーザーが明示的に依頼した保守、test、snippet同期に限る。Contest問題を入力として新しい解法やalgorithmを作らせない。
- 開催中コンテストの問題文、code、error、実行結果、scoreを含むdiffは、Claude Codeへ渡さない。該当する可能性がある場合はreviewを開始せず、ユーザーへ確認する。
- Review対象と無関係な過去の提出codeをClaude Codeのcontextへ追加しない。
- Repositoryの公開、public release、第三者由来fileの追加時は、`REVIEW.md`のPublication Readiness Reviewを適用する。解法のsemantic reviewは行わず、authorship、source、license、利用規約、再配布条件、Git historyだけを確認する。

### Shared and Local Agent Files

- `AGENTS.md`、`CLAUDE.md`、`REVIEW.md`は、repository共通の契約としてGit管理する。
- `.claude/settings.json`を追加する場合は、共有すべきpermission、hook、pluginだけを置く。Credential、個人path、private endpoint、任意commandを許可するbroad permissionを含めない。
- `CLAUDE.local.md`、`.claude/settings.local.json`、`.agent-handoff.md`はlocal-onlyとし、Git管理しない。
- Agent instructionとshared permissionを変更するときは、Agentが読めるfile、実行できるcommand、外部送信先が増えないか確認する。
- Securityをinstructionの非公開性へ依存させず、必要な制約はtest、hook、CI、permissionでも強制する。

## General Policy

- 新しいディレクトリ名は小文字で統一する。
- `algorithm/`と`training/`の既存コードは、当時の提出・練習記録として扱う。
- 継続的な保守対象は主に`mylib/`、`scripts/`、`snippets/`、`tests/`とし、再利用codeの変更時は関連testとVS Code snippetの同期を確認する。
- `algorithm/`、`training/`、`heuristic/`へ置く解法codeは、ユーザー本人が作成したものに限定する。
- 公式解説や第三者解説はsource URLだけを記録し、本文、画像、sample code、写経、言語翻訳をGit管理しない。
- 過去コードの一括整形、リファクタリング、解法変更は、明示的な依頼がない限り行わない。
- 1つのPythonファイルには、原則として1つの実行可能な解法だけを置く。
- `.DS_Store`、`*.out`、仮想環境、入力・出力・ログなどの生成物をGit管理へ追加しない。
- Python仮想環境はルートの`.venv/`を使用し、別名の仮想環境をリポジトリ内に作らない。
- コミットは明示的に依頼された場合だけ作成する。

## Directory Roles

- `algorithm/`: アルゴリズム系コンテストの提出コードと別解
- `training/`: 問題集・学習コース単位の練習コード
- `mylib/`: 継続的に保守・テストする再利用コード
- `heuristic/`: AtCoder Heuristic Contestの提出コードと実験記録
- `scripts/`: リポジトリ整備と生成処理
- `snippets/`: `mylib/`から生成したVS Codeスニペット
- `tests/`: `mylib/`と整備スクリプトのテスト

`training/topics/`のようなテーマ別分類は常設しない。必要になった場合だけ、既存コードを調査してから追加する。

## Solution Files

提出コードまたは最初の自作解法は`<problem>.py`へ保存し、追加の自作解法には次の接尾辞を使う。

- `_alternative`: 別解
- `_reimplementation`: 解説を理解した後、code表現をコピーせず独立して書いた実装

同種の解法が複数ある場合は`_1`、`_2`を追加する。詳細は`algorithm/README.md`を参照。

`_official`、`_evima`、`_user`、`_commentary`、`_original_author`は第三者由来codeと誤認しやすいため使用しない。参考資料がある場合は、codeを転載せずsource URLをコメントまたはREADMEへ記録する。

明示的な見出しで連結された解法の確認には次を使う。

```bash
uv run python scripts/split_solution_sections.py --check
```

見出しのないコードを機械的に分割しない。入力処理の回数だけでは、複数解法か1つの解法かを安全に判定できない。

## Library

`mylib/`だけを継続的なリファクタリング対象とする。

- ディレクトリ名、モジュール名、関数名はスネークケースを基本とする。
- 各モジュールは、可能な限り単体で提出コードへコピーできる形にする。
- 入力条件、返り値、計算量をdocstringへ記載する。
- 新規実装や仕様変更には`tests/library_tests/`のテストを追加する。
- 空のプレースホルダファイルは作らない。
- 実装されていないアルゴリズムは、必要になった時点でコードとテストを同時に追加する。

## VS Code Snippets

スニペット本体の原本は`mylib/`のPythonファイル。生成済みJSONを直接編集しない。

- スニペット名、prefix、対象ファイルは`mylib/snippets.toml`で管理する。
- `mylib/`を変更したらスニペットを再生成する。
- 生成後は`--check`で同期を確認する。

```bash
uv run python scripts/generate_vscode_snippets.py
uv run python scripts/generate_vscode_snippets.py --check
```

生成先は`snippets/atcoder.code-snippets`。ローカルのVS Codeグローバルスニペットは、この生成ファイルへのシンボリックリンクを使用する。

## Heuristic Contests

コンテストごとに`heuristic/ahc/ahcxxx/`を作り、基本構成を次の形にする。

```text
ahcxxx/
  main.py
  README.md
  tools/
  in/
  out/
  logs/
```

- `main.py`: 提出コード
- `README.md`: 方針、スコア、試した改善、最終提出の記録
- `tools/`: ローカルテスタや補助スクリプト
- `in/`、`out/`、`logs/`、`target/`: Git管理外の生成物

## Documentation Style

- このリポジトリは個人開発・競技記録用のプロジェクトである。リポジトリ自身や成果物を`product`、プロダクト、製品と呼ばず、プロジェクト、記録、実装、ライブラリを使う。外部仕様の正式名称等、別概念のcanonical termは維持する。
- README、説明文、作業指示は英語を既定とし、日本語版は対応する `.ja.md` に分けて相互にリンクする。方針の変更は両方に反映する。保守対象のコメントと docstring は英語で書き、提出記録、例、識別子を保つ。
- 日本語版 README は、公開時に初めて読む利用者へ向けた文書として`です・ます`調で記載する。
- README以外の開発文書は、常体または体言止めで統一する。
- `〜している`、`〜していく`を繰り返さず、簡潔な説明にする。

## Verification

変更後は、対象に応じて次を実行する。

```bash
uv run python -m unittest discover -s tests
uv run mypy mylib scripts tests
uv run ruff check mylib scripts tests
uv run ruff format --check mylib scripts tests
uv run ruff check --select F821,F822,F823 algorithm training
uv run python scripts/generate_vscode_snippets.py --check
uv run python scripts/split_solution_sections.py --check
git diff --check
git diff --cached --check
```

`algorithm/`と`training/`全体へフォーマッタを適用しない。これらには過去の提出コードをそのまま残す。

## 可読性と日本語の推敲

AI Assistance Boundary と Contest Rules の許可範囲だけに適用する。管理文書・整備スクリプトと、明示的に依頼されたコンテストと無関係なライブラリ保守を対象とする。解法コードの semantic review は行わない。

### コードと説明の照合

- 整備スクリプトの検査と書き込み、原本と生成済み snippet を名前と説明で区別する。過去の提出記録は現在の文体へ一括変換しない。
- 関連する型、呼び出し元・呼び出し先、仕様、テストを確認してから、命名の不一致や不要な防御を指摘する。管理用の入力ファイル、設定、生成先への検査は、呼び出し側と生成契約を確認してから評価する。許可範囲外の解法コードを根拠収集のために読まない。
- 閾値、上限、retry、fallback の採用理由を推測でコメントへ補わない。根拠が見つからない理由は未確認事項として報告する。
- 名前、コメント、テスト名と実際の動作、複雑な式を毎回確認する。分岐、変数の寿命、責務分割、テストの準備と期待値は変更内容に応じて確認し、短い式やガード節を一律に展開しない。
- Formatter、lint、型検査で検出済みの内容を可読性の指摘として重ねない。レビューだけの依頼ではコードを変更せず、根拠と具体的な誤読・失敗の影響を示す。根拠不足は `Areas not verified`、好みだけの提案は任意事項へ分ける。

### 日本語の意味を保つ推敲

- 主張、条件、例外、否定の対象、数量、順序、比較対象、確実性を保つ。許可・能力・義務・保証、完了した変更・現在の動作・予定を言い換えで入れ替えない。
- 主体、原因、担当、数値、設計意図を資料にないまま補わない。曖昧な箇所は確定できる範囲だけ直し、確認事項は読者向け本文と分けて報告する。
- 技術説明の擬人化や抽象名詞は、実装で確認できる入力・処理・出力・条件へ直す。定着した専門語、数式、識別子、引用は保ち、単語の一律置換は行わない。
- 元の常体・敬体と指定された見出しを保つ。読点や文長の数値目標を強制せず、修飾関係が変わる読点と必要な対比を残す。理由、導出、例、制約を短文化のために削らない。
- 推敲後は原文・資料・diff を照合し、意味の追加・欠落、見出しや参照の破損がないか確認する。既存の表記・コメント規約を優先し、推敲だけを理由に実装や検証の保証範囲を変更しない。

参考は[可読性レビューの記事](https://qiita.com/ZHAOJIAYI/items/cac18ca08732455c0f7d)と [yomiyasu 2.5.0 の固定コミット](https://github.com/nanaism/yomiyasu/blob/8394e099486aaa2e28cf89992e46f5ebe5ed839d/skills/yomiyasu/SKILL.md)。外部スキルの全文・スクリプト・権限設定は導入せず、このプロジェクトに必要な判断基準を記載した。参照先の更新は差分を確認してから採用する。

### 応答終了前の自己レビュー hook

Codex の `.codex/hooks.json` と Claude Code の `.claude/settings.json` は、`Stop` で `scripts/agent_review_stop.py` を実行する。最初の終了要求で同じセッションに可読性と日本語推敲の確認を要求し、`stop_hook_active` が真の継続では再要求しない。対象はその依頼で自分が変更した箇所と最終回答案に限定する。

これは既存の規則を再確認するための hook であり、独立レビューや意味保持の自動判定ではない。yomiyasu の upstream 検査スクリプトは実行しない。ファイルの一括読取・自動書換え・会話ログ保存・別 Agent の起動・外部送信を行わず、既存の Git hook と検証を維持する。

Codex は新規・変更した hook の信頼確認を必要とする。設定後は対象プロジェクトを開き直し、`/hooks` または Settings > Hooks で定義を確認して有効化する。信頼確認前は設定済みでも実行されない。Claude Code もセッションを開き直して `/hooks` で登録を確認する。
