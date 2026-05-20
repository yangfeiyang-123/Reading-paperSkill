# Reading Paper Skill

这个仓库收录可直接安装到 Codex 的论文精读/分享技能。目前包含：

- `paper-share-builder`: 把具身智能、机器人、VLA、世界模型、触觉、操作学习等论文转换成 3 页可编辑 PPTX 分享稿，并生成 embodied-papers 新增文献表单草稿。

## 仓库结构

```text
Reading-paperSkill/
├── README.md
└── paper-share-builder/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── references/
    │   ├── embodied-papers-form.md
    │   └── three-slide-share-template.md
    └── scripts/
        └── extract_pdf_facts.py
```

## 安装方法

先 clone 这个仓库：

```powershell
git clone https://github.com/yangfeiyang-123/Reading-paperSkill.git
cd Reading-paperSkill
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse -Force .\paper-share-builder "$env:USERPROFILE\.codex\skills\paper-share-builder"
```

macOS / Linux：

```bash
mkdir -p ~/.codex/skills
cp -R paper-share-builder ~/.codex/skills/paper-share-builder
```

安装后重启 Codex，或开启一个新会话，让技能列表重新加载。

## 使用方式

在 Codex 中明确调用 skill，并给出论文 PDF 或 arXiv 链接。

本地 PDF：

```text
[$paper-share-builder](C:\Users\<you>\.codex\skills\paper-share-builder\SKILL.md)
C:\path\to\paper.pdf
```

arXiv 链接：

```text
$paper-share-builder https://arxiv.org/abs/2605.05714
```

也可以把 PDF 文件拖入 Codex 对话，然后输入：

```text
$paper-share-builder
```

## 产物

每篇论文会生成三个主要文件：

- `*.pptx`: 3 页可编辑文献分享 PPT。
- `paper-form-fill.md`: 逐字段的新增文献表单填写草稿。
- `paper-form-fill.json`: 机器可读版本，方便后续脚本接入。

典型输出目录由 Codex 当前工作区决定，通常类似：

```text
outputs/<thread-id>/presentations/<paper-slug>/output/
```

## 适合的论文

优先适合以下方向：

- embodied AI / 具身智能
- robotics / robot learning
- VLA / robot foundation model
- world model / predictive model
- tactile / contact-rich manipulation
- dexterous manipulation
- sim-to-real / data engine
- robot evaluation / generalization

## 依赖和注意事项

- 需要 Codex 能使用本地文件系统。
- 生成 PPTX 时会使用 Codex Presentations 运行时和 artifact-tool。
- 读取 PDF 时优先使用 `scripts/extract_pdf_facts.py`，需要 Python 环境支持 PDF 文本抽取；Codex 通常会自动选择可用工具。
- 查询 arXiv、Semantic Scholar、OpenAlex 等元数据时需要网络权限；如果查询失败，skill 会在表单中标注为 `待补全`，不会凭记忆填写引用量。
- 输出 PPTX 应保持可编辑：方法图、表格、分数条、证据图优先用 PowerPoint 原生 shape，不把论文截图直接当作整页幻灯片。

## 质量标准

`paper-share-builder` 会按以下逻辑交付：

1. 从论文中抽取 title、authors、abstract、task、method、data、platform、baselines、metrics、results、ablations、limitations。
2. 映射到 embodied-papers tracker 的研究方向和五维评分。
3. 写出 3 页分享主线：
   - 第 1 页：为什么值得读，它在具身智能版图中的位置。
   - 第 2 页：方法如何连接感知、预测、动作和反馈。
   - 第 3 页：证据是否可信，我们应该借鉴或追问什么。
4. 生成可编辑 PPTX，并渲染预览检查溢出、重叠、不可读标签和 unsupported claims。
5. 生成完整表单草稿，未知字段统一标记为 `待补全`。

## 维护建议

- 更新 tracker 字段或分类时，改 `paper-share-builder/references/embodied-papers-form.md`。
- 更新三页分享结构时，改 `paper-share-builder/references/three-slide-share-template.md`。
- 更新核心流程时，改 `paper-share-builder/SKILL.md`。
- 不要把生成的 `outputs/`、PPT 临时预览图或论文 PDF 提交到这个仓库。
