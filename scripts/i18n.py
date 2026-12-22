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
        "你好，我是 Alan Chan（@alanchan-io），一名独立开发者，已开源 **{repo_count} 个公开项目**，其中包括 **{axima_count} 个 AXIMA 模块**。\n\n"
        "我的兴趣横跨三条主线：**AI Agent 与可验证上下文压缩**（Python）、"
        "**WebGPU 实时图形渲染**（JavaScript + WGSL，零依赖的路径追踪、"
        "后处理、程序化几何与材质），以及**本地优先的桌面与网页工具**"
        "（C# / C / Python / TypeScript / Astro）——从 Windows 小工具、"
        "剪贴板与文件管理，到日语学习、电子书库与中英翻译。\n\n"
        "我偏爱**零依赖、可离线、多语言界面（简中 / 繁中 / 英 / 日）**的设计，"
        "相信工具应当轻量、可靠、可验证。下面是我维护的 **AXIMA 开源系列**"
        "（全部免费、开放源代码）；除此之外还有不少独立小工具，欢迎查看我的全部仓库。"
    ),
    "zh-tw": (
        "你好，我是 Alan Chan（@alanchan-io），一名獨立開發者，已開源 **{repo_count} 個公開專案**，其中包括 **{axima_count} 個 AXIMA 模組**。\n\n"
        "我的興趣橫跨三條主線：**AI Agent 與可驗證脈絡壓縮**（Python）、"
        "**WebGPU 即時圖形渲染**（JavaScript + WGSL，零依賴的路徑追蹤、"
        "後處理、程序化幾何與材質），以及**本機優先的桌面與網頁工具**"
        "（C# / C / Python / TypeScript / Astro）——從 Windows 小工具、"
        "剪貼簿與檔案管理，到日語學習、電子書庫與中英翻譯。\n\n"
        "我偏愛**零依賴、可離線、多語言介面（簡中 / 繁中 / 英 / 日）**的設計，"
        "相信工具應當輕量、可靠、可驗證。以下是我維護的 **AXIMA 開源系列**"
        "（全部免費、開放原始碼）；除此之外還有不少獨立小工具，歡迎查看我的全部倉庫。"
    ),
    "en": (
        "Hi, I'm Alan Chan (@alanchan-io) — an independent developer with "
        "**{repo_count} public open-source projects**, including "
        "**{axima_count} AXIMA modules**.\n\n"
        "My work spans three threads: **AI agents and verifiable context "
        "compression** (Python), **real-time WebGPU graphics** (JavaScript + "
        "WGSL — zero-dependency path tracing, post-processing, procedural "
        "geometry and materials), and **local-first desktop & web tools** "
        "(C# / C / Python / TypeScript / Astro) — from Windows utilities and "
        "clipboard/file management to Japanese study, an e-book library and "
        "bilingual translation.\n\n"
        "I favour **zero-dependency, offline-capable, multi-language (Simplified "
        "Chinese / Traditional Chinese / English / Japanese)** designs, and "
        "believe tools should be lightweight, reliable and verifiable. Below are "
        "the **AXIMA open-source series** I maintain (all free, all open source) "
        "— plus plenty of standalone utilities, so feel free to browse all my repos."
    ),
    "ja": (
        "こんにちは、Alan Chan（@alanchan-io）です。個人開発者で、"
        "**{repo_count} の公開オープンソースプロジェクト**（うち "
        "**{axima_count} の AXIMA モジュール**）を公開しています。\n\n"
        "関心は三つの軸に広がっています。**AI エージェントと検証可能なコンテキスト"
        "圧縮**（Python）、**リアルタイム WebGPU グラフィックス**（JavaScript + "
        "WGSL — 依存ゼロのパストレーシング、ポストエフェクト、手続き型ジオメトリと"
        "マテリアル）、そして**ローカルファーストなデスクトップ／Web ツール**"
        "（C# / C / Python / TypeScript / Astro）——Windows ユーティリティや"
        "クリップボード・ファイル管理から、日本語学習、電子書庫、日英翻訳まで。\n\n"
        "**依存ゼロ・オフライン対応・多言語 UI（簡体字／繁体字／英語／日本語）**"
        "の設計を好み、ツールは軽量で信頼でき、検証可能であるべきだと考えています。"
        "以下は私が保守する **AXIMA オープンソース・シリーズ**（すべて無料・"
        "オープンソース）です。そのほかにも多くの独立ツールがありますので、"
        "全リポジトリもご覧ください。"
    ),
}

UI = {
    "zh-cn": {
        "title": "开源开发者 · AI Agent、可验证上下文压缩与 WebGPU",
        "series_label": "AXIMA 开源系列",
        "featured": "代表项目",
        "all_repos": "查看全部开源仓库",
        "footer": "每 15 分钟由 GitHub Actions 自动同步",
    },
    "zh-tw": {
        "title": "開源開發者 · AI Agent、可驗證脈絡壓縮與 WebGPU",
        "series_label": "AXIMA 開源系列",
        "featured": "代表專案",
        "all_repos": "查看全部開源倉庫",
        "footer": "每 15 分鐘由 GitHub Actions 自動同步",
    },
    "en": {
        "title": "Open-source developer · AI agents, verifiable context compression & WebGPU",
        "series_label": "AXIMA open-source series",
        "featured": "Featured Projects",
        "all_repos": "View all repositories",
        "footer": "Auto-synced every 15 min by GitHub Actions",
    },
    "ja": {
        "title": "オープンソース開発者 · AI エージェント、検証可能な圧縮、WebGPU",
        "series_label": "AXIMA オープンソース・シリーズ",
        "featured": "注目プロジェクト",
        "all_repos": "すべてのリポジトリを見る",
        "footer": "GitHub Actions が 15 分ごとに自動同期",
    },
}
