"""The official statement of a problem on its page of the 10-23 site: the English text from LiveCodeBench release_v6,
exactly as the models were sent it (fetch_statements.py checks this), and for LeetCode the function to complete.

Used by site.py (problem pages) and by inject_statements.py (adds the block to the published archive pages, which
site.py can no longer rebuild without the run copies). The text is shown as is: LiveCodeBench keeps AtCoder's math
as bare LaTeX commands (1 \\leq N \\leq 10^{18}), without delimiters a renderer could find.
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "data", "statements100.json")  # written by fetch_statements.py (data/ is not in git)
MARK = "<!-- statement -->"
FOOTER_OLD = "题面版权归 AtCoder 与 LeetCode，本站只给出概述与原题链接。"
FOOTER_NEW = ("题面版权归 AtCoder 与 LeetCode，本站转载评测时发给模型的英文原文（取自 LiveCodeBench release_v6）"
              "并附原题链接。")
NOTE_OLD = "点击一行查看题意概述与原题链接；"
NOTE_NEW = "点击一行查看题面原文、题意概述与原题链接；"
CSS = """
/* official statement (statement_block.py) */
.stmt-h { margin: 40px 0 6px; font-size: 24px; }
.stmt-src { font-size: 12px; line-height: 1.5; color: var(--text-2); margin: 0 0 12px; max-width: 860px; }
.stmt { white-space: pre-wrap; overflow-wrap: anywhere; font-size: 15px; line-height: 1.6; max-width: 860px;
  background: var(--bg-alt); border: 1px solid var(--hairline); border-radius: 12px; padding: 16px 18px; margin: 0; }
.stmt.fn { font-family: var(--mono); font-size: 13px; margin-top: 8px; }
@media (max-width: 734px) { .stmt { font-size: 14px; padding: 12px 14px; } }
"""


def load(path=PATH):
    return json.load(open(path, encoding="utf-8"))


def render(st):
    """HTML of one statement record {platform, title, content, starter_code}."""
    text = st["content"].replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    parts = [MARK, '<h2 class="stmt-h">题面 · 英文原文</h2>',
             '<p class="stmt-src">评测时发给模型的原文（LiveCodeBench release_v6），数学记号保留数据集里的 LaTeX 写法。</p>',
             f'<pre class="stmt">{html.escape(text)}</pre>']
    code = (st.get("starter_code") or "").strip("\n")
    if code:
        parts += ['<p class="stmt-src" style="margin-top:16px">要补全的函数：</p>',
                  f'<pre class="stmt fn">{html.escape(code)}</pre>']
    return "\n".join(parts)
