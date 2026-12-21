"""四语言界面文案。

仓库描述不在这里——它们存在 descriptions.json 里，由脚本自动维护：
新仓库第一次出现时会调用 GitHub Models 自动翻译并写回该文件。
"""

LANGS = ["zh-cn", "zh-tw", "en", "ja"]

LANG_LABEL = {
    "zh-cn": "简体中文",
    "zh-tw": "繁體中文",
    "en": "English",
    "ja": "日本語",
}

# 自我介绍（四语言）。想改措辞直接改这里，不会被自动生成覆盖。
INTRO = {
    "zh-cn": (
        "你好，我是 Alan，一名独立开发者。\n\n"
        "我热爱开源，专注构建**轻量、可靠、可验证**的工具——从 AI Agent 框架、"
        "上下文压缩技术，到 WebGPU 渲染与各种本地优先的小工具。"
        "AXIMA 是我维护的开源系列，全部免费、开放源代码。"
    ),
    "zh-tw": (
        "你好，我是 Alan，一名獨立開發者。\n\n"
        "我熱愛開源，專注打造**輕量、可靠、可驗證**的工具——從 AI Agent 框架、"
        "脈絡壓縮技術，到 WebGPU 渲染與各種本機優先的小工具。"
        "AXIMA 是我維護的開源系列，全部免費、開放原始碼。"
    ),
    "en": (
        "Hi, I'm Alan — an independent developer.\n\n"
        "I love open source and focus on building **lightweight, reliable, "
        "verifiable** tools — from AI agent frameworks and context-compression "
        "tech to WebGPU rendering and local-first utilities. AXIMA is the "
        "open-source series I maintain: all free, all open source."
    ),
    "ja": (
        "こんにちは、Alan です。個人開発者です。\n\n"
        "オープンソースが大好きで、**軽量で信頼でき、検証可能**なツールづくりに"
        "力を入れています——AI エージェント基盤やコンテキスト圧縮技術から、"
        "WebGPU レンダリング、ローカルファーストな小道具まで。AXIMA は私が"
        "保守するオープンソース・シリーズで、すべて無料・オープンソースです。"
    ),
}

UI = {
    "zh-cn": {
        "title": "AXIMA · 开源系列",
        "featured": "代表项目",
        "all_repos": "查看全部开源仓库",
        "footer": "每 15 分钟由 GitHub Actions 自动同步",
    },
    "zh-tw": {
        "title": "AXIMA · 開源系列",
        "featured": "代表專案",
        "all_repos": "查看全部開源倉庫",
        "footer": "每 15 分鐘由 GitHub Actions 自動同步",
    },
    "en": {
        "title": "AXIMA · Open Source",
        "featured": "Featured Projects",
        "all_repos": "View all repositories",
        "footer": "Auto-synced every 15 min by GitHub Actions",
    },
    "ja": {
        "title": "AXIMA · オープンソース",
        "featured": "注目プロジェクト",
        "all_repos": "すべてのリポジトリを見る",
        "footer": "GitHub Actions が 15 分ごとに自動同期",
    },
}
