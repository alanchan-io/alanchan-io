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
        "你好，我是 Alan Chan（@alanchan-io），澳门的独立开发者，还在学习中，"
        "只有基础。已开源 **{repo_count} 个公开项目**，其中包括 **{axima_count} 个 AXIMA 模块**。\n\n"
        "我做的东西比较杂：**本地优先的小工具**、**学习类项目**（日语学习、电子书库、"
        "中英翻译）、文章记录，以及 **AI 与 WebGPU 方面的实验**（其中包括 Axima 系列——"
        "上下文压缩、Agent 与 PrismRT 渲染）。\n\n"
        "我偏爱**零依赖、可离线、多语言界面**的设计，相信工具应当轻量、可靠。"
        "下面是几个精选项目，欢迎查看我的全部仓库。"
    ),
    "zh-tw": (
        "你好，我是 Alan Chan（@alanchan-io），澳門的獨立開發者，還在學習中，"
        "只有基礎。已開源 **{repo_count} 個公開專案**，其中包括 **{axima_count} 個 AXIMA 模組**。\n\n"
        "我做的東西比較雜：**本機優先的小工具**、**學習類項目**（日語學習、電子書庫、"
        "中英翻譯）、文章記錄，以及 **AI 與 WebGPU 方面的實驗**（其中包括 Axima 系列——"
        "脈絡壓縮、Agent 與 PrismRT 渲染）。\n\n"
        "我偏愛**零依賴、可離線、多語言介面**的設計，相信工具應當輕量、可靠。"
        "以下是幾個精選項目，歡迎查看我的全部倉庫。"
    ),
    "en": (
        "Hi, I'm Alan Chan (@alanchan-io) — an independent developer in Macau, "
        "still learning, with just the basics. I have **{repo_count} public "
        "open-source projects**, including **{axima_count} AXIMA modules**.\n\n"
        "My projects are a mix: **local-first small tools**, **learning projects** "
        "(Japanese study, an e-book library, bilingual translation), articles, and "
        "**AI & WebGPU experiments** — including the Axima series (context "
        "compression, agents and PrismRT rendering).\n\n"
        "I favour **zero-dependency, offline-capable, multi-language** designs and "
        "believe tools should be lightweight and reliable. A few featured projects "
        "are below; feel free to browse all my repos."
    ),
    "ja": (
        "こんにちは、Alan Chan（@alanchan-io）です。マカオの個人開発者で、"
        "まだ勉強中、基礎レベルです。**{repo_count} の公開オープンソースプロジェクト**"
        "（うち **{axima_count} の AXIMA モジュール**）を公開しています。\n\n"
        "作っているものは様々です。**ローカルファーストな小ツール**、**学習系プロジェクト**"
        "（日本語学習、電子書庫、日英翻訳）、記事、そして **AI と WebGPU の実験**"
        "（Axima シリーズを含む——コンテキスト圧縮、エージェント、PrismRT レンダリング）。\n\n"
        "**依存ゼロ・オフライン対応・多言語 UI** の設計を好み、ツールは軽量で信頼できる"
        "べきだと考えています。以下は注目のプロジェクトです。全リポジトリもご覧ください。"
    ),
}

UI = {
    "zh-cn": {
        "title": "独立开发者 · 开源工具、AI 与 WebGPU 实验、学习项目",
        "series_label": "精选项目",
        "featured": "代表项目",
        "all_repos": "查看全部开源仓库",
        "footer": "每 15 分钟由 GitHub Actions 自动同步",
    },
    "zh-tw": {
        "title": "獨立開發者 · 開源工具、AI 與 WebGPU 實驗、學習項目",
        "series_label": "精選項目",
        "featured": "代表專案",
        "all_repos": "查看全部開源倉庫",
        "footer": "每 15 分鐘由 GitHub Actions 自動同步",
    },
    "en": {
        "title": "Independent developer · open-source tools, AI & WebGPU experiments, learning projects",
        "series_label": "Featured projects",
        "featured": "Featured Projects",
        "all_repos": "View all repositories",
        "footer": "Auto-synced every 15 min by GitHub Actions",
    },
    "ja": {
        "title": "独立開発者 · オープンソースツール、AI と WebGPU の実験、学習プロジェクト",
        "series_label": "注目のプロジェクト",
        "featured": "注目プロジェクト",
        "all_repos": "すべてのリポジトリを見る",
        "footer": "GitHub Actions が 15 分ごとに自動同期",
    },
}
