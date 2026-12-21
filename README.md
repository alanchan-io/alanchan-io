<div align="center">

# 项目合集 · 專案合集 · Projects · プロジェクト

<a href="#user-content-zh-cn">简体中文</a> · <a href="#user-content-zh-tw">繁體中文</a> · <a href="#user-content-en">English</a> · <a href="#user-content-ja">日本語</a>

[![Repos](https://img.shields.io/badge/repos-57-blue?style=flat-square)](https://github.com/alanchan-io?tab=repositories)

</div>

---

<a id="zh-cn"></a>

## 简体中文

自制工具与实验项目 · 全部开源 · 共 57 个

| # | 项目 | 说明 | 语言 | 版本 | 最近更新 |
|:-:|:--|:--|:--|:-:|:--|
| 1 | [axima-rt-texture-atlas](https://github.com/alanchan-io/axima-rt-texture-atlas) `MIT` | RGBA8 shelf-packing texture atlas with CPU mip chain + manual 4-tap bilinear WGSL sampling (zero-dep JS + WGSL… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 2 | [axima-rt-temporal-reprojection](https://github.com/alanchan-io/axima-rt-temporal-reprojection) `MIT` | PrismRT M18: temporal reprojection for progressive path tracing (history UBO, world-pos reprojection, depth re… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 3 | [axima-rt-single-file-bundler](https://github.com/alanchan-io/axima-rt-single-file-bundler) `MIT` | Zero-dependency single-file bundler for WebGPU ES module apps: import graph topo sort, WGSL inlining, standalo… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 4 | [axima-rt-scene-tools](https://github.com/alanchan-io/axima-rt-scene-tools) `MIT` | Scene graph toolkit: raycaster (BVH cache), frustum culling, collision (AABB/sphere/capsule + sweep/resolve)… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 5 | [axima-rt-procedural-materials](https://github.com/alanchan-io/axima-rt-procedural-materials) `MIT` | Uber PBR material system + 13 procedural micro-texture WGSL shaders + 3D noise volume + weathering params (zer… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 6 | [axima-rt-procedural-geometry](https://github.com/alanchan-io/axima-rt-procedural-geometry) `MIT` | Parametric geometry generators for WebGPU scenes: beveled box, lathe, sweep/tube, beveled extrude with holes… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 7 | [axima-rt-procedural-builders](https://github.com/alanchan-io/axima-rt-procedural-builders) `MIT` | Procedural scene builders: architecture pavilion/staircase/window/wall, botany trees/sakura/leaves, East-Asian… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 8 | [axima-rt-postfx](https://github.com/alanchan-io/axima-rt-postfx) `MIT` | Unified post-processing WGSL: AgX / Khronos PBR Neutral tone mapping + sRGB, soft-knee bloom (separable Gaussi… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 9 | [axima-rt-pathtracer](https://github.com/alanchan-io/axima-rt-pathtracer) `MIT` | Progressive WebGPU compute path tracer: Uber BSDF (GGX/aniso/clearcoat/sheen/transmission/dispersion/SSS), NEE… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 10 | [axima-rt-light-cdf](https://github.com/alanchan-io/axima-rt-light-cdf) `MIT` | PrismRT M21: power-weighted Light CDF with O(log n) binary search selection for up to 256 analytic lights (WGS… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 11 | [axima-rt-ibl-prefilter](https://github.com/alanchan-io/axima-rt-ibl-prefilter) `MIT` | Equirectangular GGX specular prefilter (multi-mip) + cosine irradiance from analytic sky (WGSL compute, zero-d… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 12 | [axima-rt-hybrid-renderer](https://github.com/alanchan-io/axima-rt-hybrid-renderer) `MIT` | GPU-instanced forward WebGPU renderer: shadow maps (PCF), spot perspective shadows, SSAO, frustum culling, MSA… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 13 | [axima-rt-heterogeneous-fog](https://github.com/alanchan-io/axima-rt-heterogeneous-fog) `MIT` | PrismRT M17: noise-modulated heterogeneous fog for path tracing (3D-noise density, numeric transmittance & fre… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 14 | [axima-rt-hdri-environment](https://github.com/alanchan-io/axima-rt-hdri-environment) `MIT` | PrismRT M16: Radiance .hdr (RGBE) decoder + half-float conversion for WebGPU HDRI sky/IBL (zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 15 | [axima-rt-gpu-contract](https://github.com/alanchan-io/axima-rt-gpu-contract) `MIT` | PrismRT GPU memory-layout contract: byte-exact CPU/WGSL struct strides, offsets, BufferWriter & buffer registr… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 16 | [axima-rt-fft-ocean](https://github.com/alanchan-io/axima-rt-fft-ocean) `MIT` | PrismRT M24: FFT ocean wave height field (Phillips spectrum + radix-2 2D inverse FFT, pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 17 | [axima-rt-dual-mode-textures](https://github.com/alanchan-io/axima-rt-dual-mode-textures) `MIT` | PrismRT M20: dual-mode texture loading — same scene loads external images in dev and inlined data: URIs in sin… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 18 | [axima-rt-catmull-clark](https://github.com/alanchan-io/axima-rt-catmull-clark) `MIT` | PrismRT M22: Catmull-Clark subdivision surface for triangle meshes (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 19 | [axima-rt-bvh](https://github.com/alanchan-io/axima-rt-bvh) `MIT` | CPU binned-SAH BVH + TLAS with GPU-identical node layout and WGSL stack traversal (zero-dep JS + WGSL). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 20 | [axima-rt-blue-noise](https://github.com/alanchan-io/axima-rt-blue-noise) `MIT` | PrismRT M23: tileable blue-noise dither tiles via Ulichney void-and-cluster (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 21 | [axima-rt-atrous-denoiser](https://github.com/alanchan-io/axima-rt-atrous-denoiser) `MIT` | Edge-stopping À-Trous wavelet denoiser for path-traced images (WGSL compute; | `WGSL` | `v0.1.0` | 2026-12-21 |
| 22 | [axima-rt-asset-io](https://github.com/alanchan-io/axima-rt-asset-io) `MIT` | glTF 2.0 GLB parser/writer + OBJ/MTL loader with textures, animations, skinning, morph targets and KHR_* mater… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 23 | [Axima-RT](https://github.com/alanchan-io/Axima-RT) `MIT` | PrismRT — zero-dependency WebGPU hybrid raster + path tracing 3D rendering library | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 24 | [axima-agent-flux](https://github.com/alanchan-io/axima-agent-flux) `MIT` | Verifiable zero-model context compression for AI agents. 81.6% detail retention on Compact-Bench official data… | `HTML` | `v0.1.0` | 2026-12-21 |
| 25 | [axima-agent-spec](https://github.com/alanchan-io/axima-agent-spec) `MIT` | 跨语言规格书 — 纯文档零代码，定义 Axima 系列行为契约 | — | `v0.1.0` | 2026-12-21 |
| 26 | [axima-agent-bench](https://github.com/alanchan-io/axima-agent-bench) `MIT` | 可重放轨迹评测 — Token/正确率基准，证明压缩真的有效 | `Python` | `v0.1.0` | 2026-12-21 |
| 27 | [axima-agent-guard](https://github.com/alanchan-io/axima-agent-guard) `MIT` | 隔离、安全与容错层 — 路径沙箱、命令黑名单、权限确认、白名单 | `Python` | `v0.1.0` | 2026-12-21 |
| 28 | [axima-agent-map](https://github.com/alanchan-io/axima-agent-map) `MIT` | 代码理解层 — 让 Agent 看懂代码结构与依赖关系 | `Python` | `v0.1.0` | 2026-12-21 |
| 29 | [axima-agent-evolve](https://github.com/alanchan-io/axima-agent-evolve) `MIT` | AI 自动进化与 Skill 自创建 — 从成功轨迹沉淀可复用技能 | `Python` | `v0.1.0` | 2026-12-21 |
| 30 | [axima-agent-kit](https://github.com/alanchan-io/axima-agent-kit) `MIT` | 通用工具与 MCP 插槽 — 工具注册表、SSRF 防护、并发调度 | `Python` | `v0.1.0` | 2026-12-21 |
| 31 | [axima-agent-mem](https://github.com/alanchan-io/axima-agent-mem) `MIT` | 跨项目长期记忆库 — 语义搜索、分层记忆、持久化为 JSON | `Python` | `v0.1.0` | 2026-12-21 |
| 32 | [axima-agent-wire](https://github.com/alanchan-io/axima-agent-wire) `MIT` | 模型 API 统一封装 — 格式差异、串流解析、超时重试、速率限制 | `Python` | `v0.1.0` | 2026-12-21 |
| 33 | [axima-agent](https://github.com/alanchan-io/axima-agent) `MIT` | Axima 主 Agent — 三场景(daily/coding/office)独立智能体、工具循环、MCP、可验证压缩、WebUI | `Python` | `v0.1.0` | 2026-12-21 |
| 34 | [Axima](https://github.com/alanchan-io/Axima) | Axima 系列综合入口 — 可验证上下文压缩技术栈与 Agent 生态 / Umbrella repo for the Axima verifiable compression stack | — | — | 2026-12-21 |
| 35 | [nanotimer](https://github.com/alanchan-io/nanotimer) `MIT` | 无边框透明悬浮的倒计时／秒表／番茄钟，四种显示模式、四语言、内置更新 | `JavaScript` | `v1.1.8` | 2026-12-19 |
| 36 | [kotoba-dojo](https://github.com/alanchan-io/kotoba-dojo) | 日语单词练习器：汉字标假名、四选一、间隔重复、单词簿，含可离线使用的手机版网页 | `Python` | `v1.13.0` | 2026-12-19 |
| 37 | [corpus-canvas](https://github.com/alanchan-io/corpus-canvas) `MIT` | 资料画布 - 一份资料，多种画法。本地优先的思维导图，以语料库为事实来源。 | `JavaScript` | `1.5.8` | 2026-12-19 |
| 38 | [claude-notify](https://github.com/alanchan-io/claude-notify) `MIT` | — | `PowerShell` | — | 2026-12-19 |
| 39 | [bitstudy](https://github.com/alanchan-io/bitstudy) | 位元书房 BitStudy — 开放的信息技术电子书库：Python 入门／进阶，四语（繁中・简中・英文・日文），L1–L4。 | `Astro` | `v3.10` | 2026-12-19 |
| 40 | [Toolbox](https://github.com/alanchan-io/Toolbox) `MIT` | 这是一个多功能工具箱。 | `JavaScript` | `v1.0.6` | 2026-12-19 |
| 41 | [PixelPet](https://github.com/alanchan-io/PixelPet) `MIT` | 像素风宠物养成模拟器 - Pixel Art Pet Raising Simulator (HTML/CSS/JS + C# WebView2, 4 languages) | `JavaScript` | `v1.0.1` | 2026-12-19 |
| 42 | [Password-Generator](https://github.com/alanchan-io/Password-Generator) `MIT` | 纯本地运行的密码生成器、强度分析与密码保险库，中英双语界面，数据完全不上传 | `TypeScript` | `v1.0.0` | 2026-12-19 |
| 43 | [Note-app](https://github.com/alanchan-io/Note-app) `MIT` | 极简、本地优先的桌面笔记软件（Electron），内置回收站与便携版 exe | `JavaScript` | `v1.0.0` | 2026-12-19 |
| 44 | [ModelWorkbench](https://github.com/alanchan-io/ModelWorkbench) `MIT` | 用精炼的图形用户界面从头训练一个小字符级GPT。 | `Python` | `v1.0.0` | 2026-12-19 |
| 45 | [LocalMetaClean](https://github.com/alanchan-io/LocalMetaClean) `MIT` | 本地仅限元数据检查器和清理器，用于JPG、PNG、WebP和PDF文件。Python CLI + Tkinter GUI；无网络访问，无遥测。 | `Python` | `v0.2.0` | 2026-12-19 |
| 46 | [GhostNote](https://github.com/alanchan-io/GhostNote) `MIT` | 把一句话像水印一样刻在桌面上，永远置顶、鼠标穿透的 Windows 小工具（.NET 8 + WPF） | `C#` | `v1.1.0` | 2026-12-19 |
| 47 | [GestureOS](https://github.com/alanchan-io/GestureOS) | GestureOS - 本地手势控制，使用自定义模型 | `Python` | `v1.0.0` | 2026-12-19 |
| 48 | [FileBox](https://github.com/alanchan-io/FileBox) | — | `C#` | `v0.2.1` | 2026-12-19 |
| 49 | [File-Transfer](https://github.com/alanchan-io/File-Transfer) `Apache-2.0` | 免登录、免云端的局域网互传工具。同一 Wi-Fi 下电脑与手机互传文字和任意文件，手机浏览器打开网址即可收发 | `Python` | `v1.0.0` | 2026-12-19 |
| 50 | [CustomTrigger](https://github.com/alanchan-io/CustomTrigger) `MIT` | 构建本地自动化规则以替代重复操作；完全在设备上运行且无需网络访问。 | `C#` | `v1.2.0` | 2026-12-19 |
| 51 | [ClipHist](https://github.com/alanchan-io/ClipHist) `MIT` | 轻量级 Windows 剪贴板历史记录工具 - pure Win32, portable single-file exes, ~600KB total, 4 UI languages | `C` | `v1.0.0` | 2026-12-19 |
| 52 | [Chinese-English-bilingual-translation](https://github.com/alanchan-io/Chinese-English-bilingual-translation) `MIT` | 极简风格的单文件中英双向翻译网页，支持界面切换、一键复制与快速清空 | `HTML` | — | 2026-12-19 |
| 53 | [downloads-organizer](https://github.com/alanchan-io/downloads-organizer) `MIT` | Safe Windows Downloads folder organizer with Typer CLI and PySide6 GUI | `Python` | — | 2026-12-19 |
| 54 | [KeyVault](https://github.com/alanchan-io/KeyVault) | — | `Python` | — | 2026-12-19 |
| 55 | [LocalPicPress](https://github.com/alanchan-io/LocalPicPress) `MIT` | — | `Python` | — | 2026-12-17 |
| 56 | [CoreFactory](https://github.com/alanchan-io/CoreFactory) `MIT` | 用 AI 制作的游戏 | `C#` | `v0.4.0` | 2026-11-09 |
| 57 | [TopMostPin](https://github.com/alanchan-io/TopMostPin) `Apache-2.0` | Windows 托盘小工具：Ctrl+Alt+L 一键把指定窗口锁定置顶，带高亮边框 | `C#` | `v1.0.0` | 2026-11-09 |

> 本页同步于：2026-12-21（UTC+8）

---

<a id="zh-tw"></a>

## 繁體中文

自製工具與實驗專案 · 全部開源 · 共 57 個

| # | 專案 | 說明 | 語言 | 版本 | 最近更新 |
|:-:|:--|:--|:--|:-:|:--|
| 1 | [axima-rt-texture-atlas](https://github.com/alanchan-io/axima-rt-texture-atlas) `MIT` | RGBA8 shelf-packing texture atlas with CPU mip chain + manual 4-tap bilinear WGSL sampling (zero-dep JS + WGSL… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 2 | [axima-rt-temporal-reprojection](https://github.com/alanchan-io/axima-rt-temporal-reprojection) `MIT` | PrismRT M18: temporal reprojection for progressive path tracing (history UBO, world-pos reprojection, depth re… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 3 | [axima-rt-single-file-bundler](https://github.com/alanchan-io/axima-rt-single-file-bundler) `MIT` | Zero-dependency single-file bundler for WebGPU ES module apps: import graph topo sort, WGSL inlining, standalo… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 4 | [axima-rt-scene-tools](https://github.com/alanchan-io/axima-rt-scene-tools) `MIT` | Scene graph toolkit: raycaster (BVH cache), frustum culling, collision (AABB/sphere/capsule + sweep/resolve)… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 5 | [axima-rt-procedural-materials](https://github.com/alanchan-io/axima-rt-procedural-materials) `MIT` | Uber PBR material system + 13 procedural micro-texture WGSL shaders + 3D noise volume + weathering params (zer… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 6 | [axima-rt-procedural-geometry](https://github.com/alanchan-io/axima-rt-procedural-geometry) `MIT` | Parametric geometry generators for WebGPU scenes: beveled box, lathe, sweep/tube, beveled extrude with holes… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 7 | [axima-rt-procedural-builders](https://github.com/alanchan-io/axima-rt-procedural-builders) `MIT` | Procedural scene builders: architecture pavilion/staircase/window/wall, botany trees/sakura/leaves, East-Asian… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 8 | [axima-rt-postfx](https://github.com/alanchan-io/axima-rt-postfx) `MIT` | Unified post-processing WGSL: AgX / Khronos PBR Neutral tone mapping + sRGB, soft-knee bloom (separable Gaussi… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 9 | [axima-rt-pathtracer](https://github.com/alanchan-io/axima-rt-pathtracer) `MIT` | Progressive WebGPU compute path tracer: Uber BSDF (GGX/aniso/clearcoat/sheen/transmission/dispersion/SSS), NEE… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 10 | [axima-rt-light-cdf](https://github.com/alanchan-io/axima-rt-light-cdf) `MIT` | PrismRT M21: power-weighted Light CDF with O(log n) binary search selection for up to 256 analytic lights (WGS… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 11 | [axima-rt-ibl-prefilter](https://github.com/alanchan-io/axima-rt-ibl-prefilter) `MIT` | Equirectangular GGX specular prefilter (multi-mip) + cosine irradiance from analytic sky (WGSL compute, zero-d… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 12 | [axima-rt-hybrid-renderer](https://github.com/alanchan-io/axima-rt-hybrid-renderer) `MIT` | GPU-instanced forward WebGPU renderer: shadow maps (PCF), spot perspective shadows, SSAO, frustum culling, MSA… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 13 | [axima-rt-heterogeneous-fog](https://github.com/alanchan-io/axima-rt-heterogeneous-fog) `MIT` | PrismRT M17: noise-modulated heterogeneous fog for path tracing (3D-noise density, numeric transmittance & fre… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 14 | [axima-rt-hdri-environment](https://github.com/alanchan-io/axima-rt-hdri-environment) `MIT` | PrismRT M16: Radiance .hdr (RGBE) decoder + half-float conversion for WebGPU HDRI sky/IBL (zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 15 | [axima-rt-gpu-contract](https://github.com/alanchan-io/axima-rt-gpu-contract) `MIT` | PrismRT GPU memory-layout contract: byte-exact CPU/WGSL struct strides, offsets, BufferWriter & buffer registr… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 16 | [axima-rt-fft-ocean](https://github.com/alanchan-io/axima-rt-fft-ocean) `MIT` | PrismRT M24: FFT ocean wave height field (Phillips spectrum + radix-2 2D inverse FFT, pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 17 | [axima-rt-dual-mode-textures](https://github.com/alanchan-io/axima-rt-dual-mode-textures) `MIT` | PrismRT M20: dual-mode texture loading — same scene loads external images in dev and inlined data: URIs in sin… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 18 | [axima-rt-catmull-clark](https://github.com/alanchan-io/axima-rt-catmull-clark) `MIT` | PrismRT M22: Catmull-Clark subdivision surface for triangle meshes (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 19 | [axima-rt-bvh](https://github.com/alanchan-io/axima-rt-bvh) `MIT` | CPU binned-SAH BVH + TLAS with GPU-identical node layout and WGSL stack traversal (zero-dep JS + WGSL). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 20 | [axima-rt-blue-noise](https://github.com/alanchan-io/axima-rt-blue-noise) `MIT` | PrismRT M23: tileable blue-noise dither tiles via Ulichney void-and-cluster (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 21 | [axima-rt-atrous-denoiser](https://github.com/alanchan-io/axima-rt-atrous-denoiser) `MIT` | Edge-stopping À-Trous wavelet denoiser for path-traced images (WGSL compute; | `WGSL` | `v0.1.0` | 2026-12-21 |
| 22 | [axima-rt-asset-io](https://github.com/alanchan-io/axima-rt-asset-io) `MIT` | glTF 2.0 GLB parser/writer + OBJ/MTL loader with textures, animations, skinning, morph targets and KHR_* mater… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 23 | [Axima-RT](https://github.com/alanchan-io/Axima-RT) `MIT` | PrismRT — zero-dependency WebGPU hybrid raster + path tracing 3D rendering library | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 24 | [axima-agent-flux](https://github.com/alanchan-io/axima-agent-flux) `MIT` | Verifiable zero-model context compression for AI agents. 81.6% detail retention on Compact-Bench official data… | `HTML` | `v0.1.0` | 2026-12-21 |
| 25 | [axima-agent-spec](https://github.com/alanchan-io/axima-agent-spec) `MIT` | 跨语言规格书 — 纯文档零代码，定义 Axima 系列行为契约 | — | `v0.1.0` | 2026-12-21 |
| 26 | [axima-agent-bench](https://github.com/alanchan-io/axima-agent-bench) `MIT` | 可重放轨迹评测 — Token/正确率基准，证明压缩真的有效 | `Python` | `v0.1.0` | 2026-12-21 |
| 27 | [axima-agent-guard](https://github.com/alanchan-io/axima-agent-guard) `MIT` | 隔离、安全与容错层 — 路径沙箱、命令黑名单、权限确认、白名单 | `Python` | `v0.1.0` | 2026-12-21 |
| 28 | [axima-agent-map](https://github.com/alanchan-io/axima-agent-map) `MIT` | 代码理解层 — 让 Agent 看懂代码结构与依赖关系 | `Python` | `v0.1.0` | 2026-12-21 |
| 29 | [axima-agent-evolve](https://github.com/alanchan-io/axima-agent-evolve) `MIT` | AI 自动进化与 Skill 自创建 — 从成功轨迹沉淀可复用技能 | `Python` | `v0.1.0` | 2026-12-21 |
| 30 | [axima-agent-kit](https://github.com/alanchan-io/axima-agent-kit) `MIT` | 通用工具与 MCP 插槽 — 工具注册表、SSRF 防护、并发调度 | `Python` | `v0.1.0` | 2026-12-21 |
| 31 | [axima-agent-mem](https://github.com/alanchan-io/axima-agent-mem) `MIT` | 跨项目长期记忆库 — 语义搜索、分层记忆、持久化为 JSON | `Python` | `v0.1.0` | 2026-12-21 |
| 32 | [axima-agent-wire](https://github.com/alanchan-io/axima-agent-wire) `MIT` | 模型 API 统一封装 — 格式差异、串流解析、超时重试、速率限制 | `Python` | `v0.1.0` | 2026-12-21 |
| 33 | [axima-agent](https://github.com/alanchan-io/axima-agent) `MIT` | Axima 主 Agent — 三场景(daily/coding/office)独立智能体、工具循环、MCP、可验证压缩、WebUI | `Python` | `v0.1.0` | 2026-12-21 |
| 34 | [Axima](https://github.com/alanchan-io/Axima) | Axima 系列综合入口 — 可验证上下文压缩技术栈与 Agent 生态 / Umbrella repo for the Axima verifiable compression stack | — | — | 2026-12-21 |
| 35 | [nanotimer](https://github.com/alanchan-io/nanotimer) `MIT` | 無邊框透明懸浮的倒數計時／碼錶／番茄鐘，四種顯示模式、四語言、內建更新 | `JavaScript` | `v1.1.8` | 2026-12-19 |
| 36 | [kotoba-dojo](https://github.com/alanchan-io/kotoba-dojo) | 日語單字練習器：漢字標假名、四選一、間隔重複、單字簿，含可離線使用的手機版網頁 | `Python` | `v1.13.0` | 2026-12-19 |
| 37 | [corpus-canvas](https://github.com/alanchan-io/corpus-canvas) `MIT` | Corpus Canvas - 一份資料，多種畫法。Local-first mind mapping with a corpus as the source of truth. | `JavaScript` | `1.5.8` | 2026-12-19 |
| 38 | [claude-notify](https://github.com/alanchan-io/claude-notify) `MIT` | — | `PowerShell` | — | 2026-12-19 |
| 39 | [bitstudy](https://github.com/alanchan-io/bitstudy) | 位元書房 BitStudy — 開放的資訊科技電子書庫：Python 入門／進階，四語（繁中・簡中・英文・日文），L1–L4。 | `Astro` | `v3.10` | 2026-12-19 |
| 40 | [Toolbox](https://github.com/alanchan-io/Toolbox) `MIT` | 這是一個多功能工具箱。 | `JavaScript` | `v1.0.6` | 2026-12-19 |
| 41 | [PixelPet](https://github.com/alanchan-io/PixelPet) `MIT` | 像素風寵物養成模擬器 - Pixel Art Pet Raising Simulator (HTML/CSS/JS + C# WebView2, 4 languages) | `JavaScript` | `v1.0.1` | 2026-12-19 |
| 42 | [Password-Generator](https://github.com/alanchan-io/Password-Generator) `MIT` | 純本機執行的密碼產生器、強度分析與密碼保險庫，中英雙語介面，資料完全不上傳 | `TypeScript` | `v1.0.0` | 2026-12-19 |
| 43 | [Note-app](https://github.com/alanchan-io/Note-app) `MIT` | 極簡、本地優先的桌面筆記軟體（Electron），內建回收筒與可攜版 exe | `JavaScript` | `v1.0.0` | 2026-12-19 |
| 44 | [ModelWorkbench](https://github.com/alanchan-io/ModelWorkbench) `MIT` | 從頭開始訓練一個字元層級的小GPT，搭配精煉的GUI。 | `Python` | `v1.0.0` | 2026-12-19 |
| 45 | [LocalMetaClean](https://github.com/alanchan-io/LocalMetaClean) `MIT` | 本地僅用元数据檢視器與清理工具，用於 JPG、PNG、WebP 與 PDF 檔案。Python CLI + Tkinter GUI；無網路存取，無遙測。 | `Python` | `v0.2.0` | 2026-12-19 |
| 46 | [GhostNote](https://github.com/alanchan-io/GhostNote) `MIT` | 把一句話像浮水印般刻在桌面上，永遠置頂、滑鼠穿透的 Windows 小工具（.NET 8 + WPF） | `C#` | `v1.1.0` | 2026-12-19 |
| 47 | [GestureOS](https://github.com/alanchan-io/GestureOS) | GestureOS - 本地手勢控制搭配自訂模型 | `Python` | `v1.0.0` | 2026-12-19 |
| 48 | [FileBox](https://github.com/alanchan-io/FileBox) | — | `C#` | `v0.2.1` | 2026-12-19 |
| 49 | [File-Transfer](https://github.com/alanchan-io/File-Transfer) `Apache-2.0` | 免登入、免雲端的區域網路互傳工具。同一 Wi-Fi 下電腦與手機互傳文字和任意檔案，手機瀏覽器開啟網址即可收發 | `Python` | `v1.0.0` | 2026-12-19 |
| 50 | [CustomTrigger](https://github.com/alanchan-io/CustomTrigger) `MIT` | 建立本地自動化規則以取代重複動作；完全在設備上運行，無網路存取。 | `C#` | `v1.2.0` | 2026-12-19 |
| 51 | [ClipHist](https://github.com/alanchan-io/ClipHist) `MIT` | 輕量級 Windows � | `C` | `v1.0.0` | 2026-12-19 |
| 52 | [Chinese-English-bilingual-translation](https://github.com/alanchan-io/Chinese-English-bilingual-translation) `MIT` | 極簡風格的單檔案中英雙向翻譯網頁，支援介面切換、一鍵複製與快速清空 | `HTML` | — | 2026-12-19 |
| 53 | [downloads-organizer](https://github.com/alanchan-io/downloads-organizer) `MIT` | Safe Windows Downloads folder organizer with Typer CLI and PySide6 GUI | `Python` | — | 2026-12-19 |
| 54 | [KeyVault](https://github.com/alanchan-io/KeyVault) | — | `Python` | — | 2026-12-19 |
| 55 | [LocalPicPress](https://github.com/alanchan-io/LocalPicPress) `MIT` | — | `Python` | — | 2026-12-17 |
| 56 | [CoreFactory](https://github.com/alanchan-io/CoreFactory) `MIT` | 用 AI 製作的遊戲 | `C#` | `v0.4.0` | 2026-11-09 |
| 57 | [TopMostPin](https://github.com/alanchan-io/TopMostPin) `Apache-2.0` | Windows 托盤小工具：Ctrl+Alt+L 一鍵把指定視窗鎖定置頂，帶高亮邊框 | `C#` | `v1.0.0` | 2026-11-09 |

> 本頁同步於：2026-12-21（UTC+8）

---

<a id="en"></a>

## English

Self-built tools and experiments · All open source · 57 in total

| # | Project | Description | Language | Version | Updated |
|:-:|:--|:--|:--|:-:|:--|
| 1 | [axima-rt-texture-atlas](https://github.com/alanchan-io/axima-rt-texture-atlas) `MIT` | RGBA8 shelf-packing texture atlas with CPU mip chain + manual 4-tap bilinear WGSL sampling (zero-dep JS + WGSL… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 2 | [axima-rt-temporal-reprojection](https://github.com/alanchan-io/axima-rt-temporal-reprojection) `MIT` | PrismRT M18: temporal reprojection for progressive path tracing (history UBO, world-pos reprojection, depth re… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 3 | [axima-rt-single-file-bundler](https://github.com/alanchan-io/axima-rt-single-file-bundler) `MIT` | Zero-dependency single-file bundler for WebGPU ES module apps: import graph topo sort, WGSL inlining, standalo… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 4 | [axima-rt-scene-tools](https://github.com/alanchan-io/axima-rt-scene-tools) `MIT` | Scene graph toolkit: raycaster (BVH cache), frustum culling, collision (AABB/sphere/capsule + sweep/resolve)… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 5 | [axima-rt-procedural-materials](https://github.com/alanchan-io/axima-rt-procedural-materials) `MIT` | Uber PBR material system + 13 procedural micro-texture WGSL shaders + 3D noise volume + weathering params (zer… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 6 | [axima-rt-procedural-geometry](https://github.com/alanchan-io/axima-rt-procedural-geometry) `MIT` | Parametric geometry generators for WebGPU scenes: beveled box, lathe, sweep/tube, beveled extrude with holes… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 7 | [axima-rt-procedural-builders](https://github.com/alanchan-io/axima-rt-procedural-builders) `MIT` | Procedural scene builders: architecture pavilion/staircase/window/wall, botany trees/sakura/leaves, East-Asian… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 8 | [axima-rt-postfx](https://github.com/alanchan-io/axima-rt-postfx) `MIT` | Unified post-processing WGSL: AgX / Khronos PBR Neutral tone mapping + sRGB, soft-knee bloom (separable Gaussi… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 9 | [axima-rt-pathtracer](https://github.com/alanchan-io/axima-rt-pathtracer) `MIT` | Progressive WebGPU compute path tracer: Uber BSDF (GGX/aniso/clearcoat/sheen/transmission/dispersion/SSS), NEE… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 10 | [axima-rt-light-cdf](https://github.com/alanchan-io/axima-rt-light-cdf) `MIT` | PrismRT M21: power-weighted Light CDF with O(log n) binary search selection for up to 256 analytic lights (WGS… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 11 | [axima-rt-ibl-prefilter](https://github.com/alanchan-io/axima-rt-ibl-prefilter) `MIT` | Equirectangular GGX specular prefilter (multi-mip) + cosine irradiance from analytic sky (WGSL compute, zero-d… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 12 | [axima-rt-hybrid-renderer](https://github.com/alanchan-io/axima-rt-hybrid-renderer) `MIT` | GPU-instanced forward WebGPU renderer: shadow maps (PCF), spot perspective shadows, SSAO, frustum culling, MSA… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 13 | [axima-rt-heterogeneous-fog](https://github.com/alanchan-io/axima-rt-heterogeneous-fog) `MIT` | PrismRT M17: noise-modulated heterogeneous fog for path tracing (3D-noise density, numeric transmittance & fre… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 14 | [axima-rt-hdri-environment](https://github.com/alanchan-io/axima-rt-hdri-environment) `MIT` | PrismRT M16: Radiance .hdr (RGBE) decoder + half-float conversion for WebGPU HDRI sky/IBL (zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 15 | [axima-rt-gpu-contract](https://github.com/alanchan-io/axima-rt-gpu-contract) `MIT` | PrismRT GPU memory-layout contract: byte-exact CPU/WGSL struct strides, offsets, BufferWriter & buffer registr… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 16 | [axima-rt-fft-ocean](https://github.com/alanchan-io/axima-rt-fft-ocean) `MIT` | PrismRT M24: FFT ocean wave height field (Phillips spectrum + radix-2 2D inverse FFT, pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 17 | [axima-rt-dual-mode-textures](https://github.com/alanchan-io/axima-rt-dual-mode-textures) `MIT` | PrismRT M20: dual-mode texture loading — same scene loads external images in dev and inlined data: URIs in sin… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 18 | [axima-rt-catmull-clark](https://github.com/alanchan-io/axima-rt-catmull-clark) `MIT` | PrismRT M22: Catmull-Clark subdivision surface for triangle meshes (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 19 | [axima-rt-bvh](https://github.com/alanchan-io/axima-rt-bvh) `MIT` | CPU binned-SAH BVH + TLAS with GPU-identical node layout and WGSL stack traversal (zero-dep JS + WGSL). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 20 | [axima-rt-blue-noise](https://github.com/alanchan-io/axima-rt-blue-noise) `MIT` | PrismRT M23: tileable blue-noise dither tiles via Ulichney void-and-cluster (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 21 | [axima-rt-atrous-denoiser](https://github.com/alanchan-io/axima-rt-atrous-denoiser) `MIT` | Edge-stopping À-Trous wavelet denoiser for path-traced images (WGSL compute; | `WGSL` | `v0.1.0` | 2026-12-21 |
| 22 | [axima-rt-asset-io](https://github.com/alanchan-io/axima-rt-asset-io) `MIT` | glTF 2.0 GLB parser/writer + OBJ/MTL loader with textures, animations, skinning, morph targets and KHR_* mater… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 23 | [Axima-RT](https://github.com/alanchan-io/Axima-RT) `MIT` | PrismRT — zero-dependency WebGPU hybrid raster + path tracing 3D rendering library | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 24 | [axima-agent-flux](https://github.com/alanchan-io/axima-agent-flux) `MIT` | Verifiable zero-model context compression for AI agents. 81.6% detail retention on Compact-Bench official data… | `HTML` | `v0.1.0` | 2026-12-21 |
| 25 | [axima-agent-spec](https://github.com/alanchan-io/axima-agent-spec) `MIT` | 跨语言规格书 — 纯文档零代码，定义 Axima 系列行为契约 | — | `v0.1.0` | 2026-12-21 |
| 26 | [axima-agent-bench](https://github.com/alanchan-io/axima-agent-bench) `MIT` | 可重放轨迹评测 — Token/正确率基准，证明压缩真的有效 | `Python` | `v0.1.0` | 2026-12-21 |
| 27 | [axima-agent-guard](https://github.com/alanchan-io/axima-agent-guard) `MIT` | 隔离、安全与容错层 — 路径沙箱、命令黑名单、权限确认、白名单 | `Python` | `v0.1.0` | 2026-12-21 |
| 28 | [axima-agent-map](https://github.com/alanchan-io/axima-agent-map) `MIT` | 代码理解层 — 让 Agent 看懂代码结构与依赖关系 | `Python` | `v0.1.0` | 2026-12-21 |
| 29 | [axima-agent-evolve](https://github.com/alanchan-io/axima-agent-evolve) `MIT` | AI 自动进化与 Skill 自创建 — 从成功轨迹沉淀可复用技能 | `Python` | `v0.1.0` | 2026-12-21 |
| 30 | [axima-agent-kit](https://github.com/alanchan-io/axima-agent-kit) `MIT` | 通用工具与 MCP 插槽 — 工具注册表、SSRF 防护、并发调度 | `Python` | `v0.1.0` | 2026-12-21 |
| 31 | [axima-agent-mem](https://github.com/alanchan-io/axima-agent-mem) `MIT` | 跨项目长期记忆库 — 语义搜索、分层记忆、持久化为 JSON | `Python` | `v0.1.0` | 2026-12-21 |
| 32 | [axima-agent-wire](https://github.com/alanchan-io/axima-agent-wire) `MIT` | 模型 API 统一封装 — 格式差异、串流解析、超时重试、速率限制 | `Python` | `v0.1.0` | 2026-12-21 |
| 33 | [axima-agent](https://github.com/alanchan-io/axima-agent) `MIT` | Axima 主 Agent — 三场景(daily/coding/office)独立智能体、工具循环、MCP、可验证压缩、WebUI | `Python` | `v0.1.0` | 2026-12-21 |
| 34 | [Axima](https://github.com/alanchan-io/Axima) | Axima 系列综合入口 — 可验证上下文压缩技术栈与 Agent 生态 / Umbrella repo for the Axima verifiable compression stack | — | — | 2026-12-21 |
| 35 | [nanotimer](https://github.com/alanchan-io/nanotimer) `MIT` | Frameless transparent floating countdown / stopwatch / Pomodoro timer. Four display modes, four languages, in-app updates | `JavaScript` | `v1.1.8` | 2026-12-19 |
| 36 | [kotoba-dojo](https://github.com/alanchan-io/kotoba-dojo) | Japanese Kanji Practice Tool: Kanji with Reading, Multiple Choice (4 options), Interval Repetition, Vocabulary List, includes a mobile web version for offline use | `Python` | `v1.13.0` | 2026-12-19 |
| 37 | [corpus-canvas](https://github.com/alanchan-io/corpus-canvas) `MIT` | Corpus Canvas - One source, multiple ways to draw. Local-first mind mapping with a corpus as the source of truth. | `JavaScript` | `1.5.8` | 2026-12-19 |
| 38 | [claude-notify](https://github.com/alanchan-io/claude-notify) `MIT` | — | `PowerShell` | — | 2026-12-19 |
| 39 | [bitstudy](https://github.com/alanchan-io/bitstudy) | BitStudy — An open information technology e-book library: Python: Introduction / Advanced, four languages (Traditional Chinese, Simplified Chinese, English, Japanese), L1–L4. | `Astro` | `v3.10` | 2026-12-19 |
| 40 | [Toolbox](https://github.com/alanchan-io/Toolbox) `MIT` | This is a versatile toolbox. | `JavaScript` | `v1.0.6` | 2026-12-19 |
| 41 | [PixelPet](https://github.com/alanchan-io/PixelPet) `MIT` | Pixel Art Pet Raising Simulator - Pixel Art Pet Raising Simulator (HTML/CSS/JS + C# WebView2, 4 languages) | `JavaScript` | `v1.0.1` | 2026-12-19 |
| 42 | [Password-Generator](https://github.com/alanchan-io/Password-Generator) `MIT` | Local-only password generator, strength analyzer and secure vault. Bilingual UI, zero uploads | `TypeScript` | `v1.0.0` | 2026-12-19 |
| 43 | [Note-app](https://github.com/alanchan-io/Note-app) `MIT` | Minimalist local-first desktop note-taking app (Electron) with built-in trash bin and portable exe | `JavaScript` | `v1.0.0` | 2026-12-19 |
| 44 | [ModelWorkbench](https://github.com/alanchan-io/ModelWorkbench) `MIT` | Train a small character-level GPT from scratch with a polished GUI. | `Python` | `v1.0.0` | 2026-12-19 |
| 45 | [LocalMetaClean](https://github.com/alanchan-io/LocalMetaClean) `MIT` | Local-only metadata inspector and cleaner for JPG, PNG, WebP and PDF files. Python CLI + Tkinter GUI; no network access, no telemetry. | `Python` | `v0.2.0` | 2026-12-19 |
| 46 | [GhostNote](https://github.com/alanchan-io/GhostNote) `MIT` | Etch a line of text onto your desktop like a watermark — always on top, click-through (.NET 8 + WPF) | `C#` | `v1.1.0` | 2026-12-19 |
| 47 | [GestureOS](https://github.com/alanchan-io/GestureOS) | GestureOS - local gesture control with custom models | `Python` | `v1.0.0` | 2026-12-19 |
| 48 | [FileBox](https://github.com/alanchan-io/FileBox) | — | `C#` | `v0.2.1` | 2026-12-19 |
| 49 | [File-Transfer](https://github.com/alanchan-io/File-Transfer) `Apache-2.0` | Share text and files between PCs and phones on the same Wi-Fi - no login, no cloud, just open a URL | `Python` | `v1.0.0` | 2026-12-19 |
| 50 | [CustomTrigger](https://github.com/alanchan-io/CustomTrigger) `MIT` | Build local automation rules to replace repetitive actions; runs entirely on-device with no network access. | `C#` | `v1.2.0` | 2026-12-19 |
| 51 | [ClipHist](https://github.com/alanchan-io/ClipHist) `MIT` | Lightweight Windows clipboard history tool - pure Win32, portable single-file exes, ~600KB total, 4 UI languages | `C` | `v1.0.0` | 2026-12-19 |
| 52 | [Chinese-English-bilingual-translation](https://github.com/alanchan-io/Chinese-English-bilingual-translation) `MIT` | Minimalist single-file Chinese–English bidirectional translation page with one-click copy and quick clear | `HTML` | — | 2026-12-19 |
| 53 | [downloads-organizer](https://github.com/alanchan-io/downloads-organizer) `MIT` | Safe Windows Downloads folder organizer with Typer CLI and PySide6 GUI | `Python` | — | 2026-12-19 |
| 54 | [KeyVault](https://github.com/alanchan-io/KeyVault) | — | `Python` | — | 2026-12-19 |
| 55 | [LocalPicPress](https://github.com/alanchan-io/LocalPicPress) `MIT` | — | `Python` | — | 2026-12-17 |
| 56 | [CoreFactory](https://github.com/alanchan-io/CoreFactory) `MIT` | A game built with AI | `C#` | `v0.4.0` | 2026-11-09 |
| 57 | [TopMostPin](https://github.com/alanchan-io/TopMostPin) `Apache-2.0` | Tray utility — press Ctrl+Alt+L to pin any window on top, with a highlight border | `C#` | `v1.0.0` | 2026-11-09 |

> Page synced on：2026-12-21（UTC+8）

---

<a id="ja"></a>

## 日本語

自作ツールと実験プロジェクト · すべてオープンソース · 全 57 件

| # | プロジェクト | 説明 | 言語 | バージョン | 更新日 |
|:-:|:--|:--|:--|:-:|:--|
| 1 | [axima-rt-texture-atlas](https://github.com/alanchan-io/axima-rt-texture-atlas) `MIT` | RGBA8 shelf-packing texture atlas with CPU mip chain + manual 4-tap bilinear WGSL sampling (zero-dep JS + WGSL… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 2 | [axima-rt-temporal-reprojection](https://github.com/alanchan-io/axima-rt-temporal-reprojection) `MIT` | PrismRT M18: temporal reprojection for progressive path tracing (history UBO, world-pos reprojection, depth re… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 3 | [axima-rt-single-file-bundler](https://github.com/alanchan-io/axima-rt-single-file-bundler) `MIT` | Zero-dependency single-file bundler for WebGPU ES module apps: import graph topo sort, WGSL inlining, standalo… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 4 | [axima-rt-scene-tools](https://github.com/alanchan-io/axima-rt-scene-tools) `MIT` | Scene graph toolkit: raycaster (BVH cache), frustum culling, collision (AABB/sphere/capsule + sweep/resolve)… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 5 | [axima-rt-procedural-materials](https://github.com/alanchan-io/axima-rt-procedural-materials) `MIT` | Uber PBR material system + 13 procedural micro-texture WGSL shaders + 3D noise volume + weathering params (zer… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 6 | [axima-rt-procedural-geometry](https://github.com/alanchan-io/axima-rt-procedural-geometry) `MIT` | Parametric geometry generators for WebGPU scenes: beveled box, lathe, sweep/tube, beveled extrude with holes… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 7 | [axima-rt-procedural-builders](https://github.com/alanchan-io/axima-rt-procedural-builders) `MIT` | Procedural scene builders: architecture pavilion/staircase/window/wall, botany trees/sakura/leaves, East-Asian… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 8 | [axima-rt-postfx](https://github.com/alanchan-io/axima-rt-postfx) `MIT` | Unified post-processing WGSL: AgX / Khronos PBR Neutral tone mapping + sRGB, soft-knee bloom (separable Gaussi… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 9 | [axima-rt-pathtracer](https://github.com/alanchan-io/axima-rt-pathtracer) `MIT` | Progressive WebGPU compute path tracer: Uber BSDF (GGX/aniso/clearcoat/sheen/transmission/dispersion/SSS), NEE… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 10 | [axima-rt-light-cdf](https://github.com/alanchan-io/axima-rt-light-cdf) `MIT` | PrismRT M21: power-weighted Light CDF with O(log n) binary search selection for up to 256 analytic lights (WGS… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 11 | [axima-rt-ibl-prefilter](https://github.com/alanchan-io/axima-rt-ibl-prefilter) `MIT` | Equirectangular GGX specular prefilter (multi-mip) + cosine irradiance from analytic sky (WGSL compute, zero-d… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 12 | [axima-rt-hybrid-renderer](https://github.com/alanchan-io/axima-rt-hybrid-renderer) `MIT` | GPU-instanced forward WebGPU renderer: shadow maps (PCF), spot perspective shadows, SSAO, frustum culling, MSA… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 13 | [axima-rt-heterogeneous-fog](https://github.com/alanchan-io/axima-rt-heterogeneous-fog) `MIT` | PrismRT M17: noise-modulated heterogeneous fog for path tracing (3D-noise density, numeric transmittance & fre… | `WGSL` | `v0.1.0` | 2026-12-21 |
| 14 | [axima-rt-hdri-environment](https://github.com/alanchan-io/axima-rt-hdri-environment) `MIT` | PrismRT M16: Radiance .hdr (RGBE) decoder + half-float conversion for WebGPU HDRI sky/IBL (zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 15 | [axima-rt-gpu-contract](https://github.com/alanchan-io/axima-rt-gpu-contract) `MIT` | PrismRT GPU memory-layout contract: byte-exact CPU/WGSL struct strides, offsets, BufferWriter & buffer registr… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 16 | [axima-rt-fft-ocean](https://github.com/alanchan-io/axima-rt-fft-ocean) `MIT` | PrismRT M24: FFT ocean wave height field (Phillips spectrum + radix-2 2D inverse FFT, pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 17 | [axima-rt-dual-mode-textures](https://github.com/alanchan-io/axima-rt-dual-mode-textures) `MIT` | PrismRT M20: dual-mode texture loading — same scene loads external images in dev and inlined data: URIs in sin… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 18 | [axima-rt-catmull-clark](https://github.com/alanchan-io/axima-rt-catmull-clark) `MIT` | PrismRT M22: Catmull-Clark subdivision surface for triangle meshes (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 19 | [axima-rt-bvh](https://github.com/alanchan-io/axima-rt-bvh) `MIT` | CPU binned-SAH BVH + TLAS with GPU-identical node layout and WGSL stack traversal (zero-dep JS + WGSL). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 20 | [axima-rt-blue-noise](https://github.com/alanchan-io/axima-rt-blue-noise) `MIT` | PrismRT M23: tileable blue-noise dither tiles via Ulichney void-and-cluster (pure CPU, zero-dep ESM). | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 21 | [axima-rt-atrous-denoiser](https://github.com/alanchan-io/axima-rt-atrous-denoiser) `MIT` | Edge-stopping À-Trous wavelet denoiser for path-traced images (WGSL compute; | `WGSL` | `v0.1.0` | 2026-12-21 |
| 22 | [axima-rt-asset-io](https://github.com/alanchan-io/axima-rt-asset-io) `MIT` | glTF 2.0 GLB parser/writer + OBJ/MTL loader with textures, animations, skinning, morph targets and KHR_* mater… | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 23 | [Axima-RT](https://github.com/alanchan-io/Axima-RT) `MIT` | PrismRT — zero-dependency WebGPU hybrid raster + path tracing 3D rendering library | `JavaScript` | `v0.1.0` | 2026-12-21 |
| 24 | [axima-agent-flux](https://github.com/alanchan-io/axima-agent-flux) `MIT` | Verifiable zero-model context compression for AI agents. 81.6% detail retention on Compact-Bench official data… | `HTML` | `v0.1.0` | 2026-12-21 |
| 25 | [axima-agent-spec](https://github.com/alanchan-io/axima-agent-spec) `MIT` | 跨语言规格书 — 纯文档零代码，定义 Axima 系列行为契约 | — | `v0.1.0` | 2026-12-21 |
| 26 | [axima-agent-bench](https://github.com/alanchan-io/axima-agent-bench) `MIT` | 可重放轨迹评测 — Token/正确率基准，证明压缩真的有效 | `Python` | `v0.1.0` | 2026-12-21 |
| 27 | [axima-agent-guard](https://github.com/alanchan-io/axima-agent-guard) `MIT` | 隔离、安全与容错层 — 路径沙箱、命令黑名单、权限确认、白名单 | `Python` | `v0.1.0` | 2026-12-21 |
| 28 | [axima-agent-map](https://github.com/alanchan-io/axima-agent-map) `MIT` | 代码理解层 — 让 Agent 看懂代码结构与依赖关系 | `Python` | `v0.1.0` | 2026-12-21 |
| 29 | [axima-agent-evolve](https://github.com/alanchan-io/axima-agent-evolve) `MIT` | AI 自动进化与 Skill 自创建 — 从成功轨迹沉淀可复用技能 | `Python` | `v0.1.0` | 2026-12-21 |
| 30 | [axima-agent-kit](https://github.com/alanchan-io/axima-agent-kit) `MIT` | 通用工具与 MCP 插槽 — 工具注册表、SSRF 防护、并发调度 | `Python` | `v0.1.0` | 2026-12-21 |
| 31 | [axima-agent-mem](https://github.com/alanchan-io/axima-agent-mem) `MIT` | 跨项目长期记忆库 — 语义搜索、分层记忆、持久化为 JSON | `Python` | `v0.1.0` | 2026-12-21 |
| 32 | [axima-agent-wire](https://github.com/alanchan-io/axima-agent-wire) `MIT` | 模型 API 统一封装 — 格式差异、串流解析、超时重试、速率限制 | `Python` | `v0.1.0` | 2026-12-21 |
| 33 | [axima-agent](https://github.com/alanchan-io/axima-agent) `MIT` | Axima 主 Agent — 三场景(daily/coding/office)独立智能体、工具循环、MCP、可验证压缩、WebUI | `Python` | `v0.1.0` | 2026-12-21 |
| 34 | [Axima](https://github.com/alanchan-io/Axima) | Axima 系列综合入口 — 可验证上下文压缩技术栈与 Agent 生态 / Umbrella repo for the Axima verifiable compression stack | — | — | 2026-12-21 |
| 35 | [nanotimer](https://github.com/alanchan-io/nanotimer) `MIT` | 枠なし・透明のフローティング式カウントダウン／ストップウォッチ／ポモドーロ。4 表示モード、4 言語、アプリ内更新 | `JavaScript` | `v1.1.8` | 2026-12-19 |
| 36 | [kotoba-dojo](https://github.com/alanchan-io/kotoba-dojo) | 日本語単語練習器：漢字標仮名、四選一、間隔重複、単字帳、含むオフライン利用可能なモバイル版ウェブページ | `Python` | `v1.13.0` | 2026-12-19 |
| 37 | [corpus-canvas](https://github.com/alanchan-io/corpus-canvas) `MIT` | Corpus Canvas - 一つの資料、複数の表現方法。ローカルファーストのマインドマップで、コーパスを真実の源とする。 | `JavaScript` | `1.5.8` | 2026-12-19 |
| 38 | [claude-notify](https://github.com/alanchan-io/claude-notify) `MIT` | — | `PowerShell` | — | 2026-12-19 |
| 39 | [bitstudy](https://github.com/alanchan-io/bitstudy) | 位元書房 BitStudy — 公開の情報技術電子書庫：Python 入門／進階，四言語（繁体中国語・簡体中国語・英語・日本語），L1–L4。 | `Astro` | `v3.10` | 2026-12-19 |
| 40 | [Toolbox](https://github.com/alanchan-io/Toolbox) `MIT` | これは多用途のツールボックスです。 | `JavaScript` | `v1.0.6` | 2026-12-19 |
| 41 | [PixelPet](https://github.com/alanchan-io/PixelPet) `MIT` | ピクセルアート風ペット養成シミュレーター - Pixel Art Pet Raising Simulator (HTML/CSS/JS + C# WebView2, 4 languages) | `JavaScript` | `v1.0.1` | 2026-12-19 |
| 42 | [Password-Generator](https://github.com/alanchan-io/Password-Generator) `MIT` | 完全ローカル動作のパスワード生成・強度分析・保管庫。多言語 UI、データ送信なし | `TypeScript` | `v1.0.0` | 2026-12-19 |
| 43 | [Note-app](https://github.com/alanchan-io/Note-app) `MIT` | ミニマルなローカル優先デスクトップメモ帳（Electron）。ゴミ箱機能とポータブル exe 付き | `JavaScript` | `v1.0.0` | 2026-12-19 |
| 44 | [ModelWorkbench](https://github.com/alanchan-io/ModelWorkbench) `MIT` | 小さな文字レベルのGPTをきれいなGUIでゼロから訓練する | `Python` | `v1.0.0` | 2026-12-19 |
| 45 | [LocalMetaClean](https://github.com/alanchan-io/LocalMetaClean) `MIT` | JPG, PNG, WebP, PDFファイル用のローカル専用メタデータインスペクターとクリーンナップツール。Python CLI + Tkinter GUI；ネットワークアクセスなし、テレメトリなし。 | `Python` | `v0.2.0` | 2026-12-19 |
| 46 | [GhostNote](https://github.com/alanchan-io/GhostNote) `MIT` | テキストを透かしのようにデスクトップに刻む Windows ツール。常に最前面、マウス貫通（.NET 8 + WPF） | `C#` | `v1.1.0` | 2026-12-19 |
| 47 | [GestureOS](https://github.com/alanchan-io/GestureOS) | GestureOS - カスタムモデルを用いたローカルなジェスチャー制御 | `Python` | `v1.0.0` | 2026-12-19 |
| 48 | [FileBox](https://github.com/alanchan-io/FileBox) | — | `C#` | `v0.2.1` | 2026-12-19 |
| 49 | [File-Transfer](https://github.com/alanchan-io/File-Transfer) `Apache-2.0` | 同じ Wi-Fi 内で PC とスマホ間のテキスト・ファイル転送。ログイン不要、クラウド不要 | `Python` | `v1.0.0` | 2026-12-19 |
| 50 | [CustomTrigger](https://github.com/alanchan-io/CustomTrigger) `MIT` | ローカルの自動化ルールを構築して、繰り返しの操作を置き換え；完全にデバイス上で動作し、ネットワークアクセスなしで。 | `C#` | `v1.2.0` | 2026-12-19 |
| 51 | [ClipHist](https://github.com/alanchan-io/ClipHist) `MIT` | Windowsの軽量なクリップボード履歴ツール - 純Win32、ポータブル単一ファイルEXE、合計約600KB、4UI言語 | `C` | `v1.0.0` | 2026-12-19 |
| 52 | [Chinese-English-bilingual-translation](https://github.com/alanchan-io/Chinese-English-bilingual-translation) `MIT` | ミニマルな単一ファイルの中英双方向翻訳ページ。ワンクリックコピー、クイッククリア対応 | `HTML` | — | 2026-12-19 |
| 53 | [downloads-organizer](https://github.com/alanchan-io/downloads-organizer) `MIT` | Safe Windows Downloads folder organizer with Typer CLI and PySide6 GUI | `Python` | — | 2026-12-19 |
| 54 | [KeyVault](https://github.com/alanchan-io/KeyVault) | — | `Python` | — | 2026-12-19 |
| 55 | [LocalPicPress](https://github.com/alanchan-io/LocalPicPress) `MIT` | — | `Python` | — | 2026-12-17 |
| 56 | [CoreFactory](https://github.com/alanchan-io/CoreFactory) `MIT` | AI を使って制作したゲーム | `C#` | `v0.4.0` | 2026-11-09 |
| 57 | [TopMostPin](https://github.com/alanchan-io/TopMostPin) `Apache-2.0` | 常駐ツール。Ctrl+Alt+L で任意のウィンドウを最前面に固定、ハイライト枠付き | `C#` | `v1.0.0` | 2026-11-09 |

> このページの同期日：2026-12-21（UTC+8）

---

<sub>Auto-synced every 15 min by GitHub Actions · 每 15 分鐘自動同步 · <a href="https://github.com/alanchan-io/alanchan-io/actions">Actions</a></sub>
