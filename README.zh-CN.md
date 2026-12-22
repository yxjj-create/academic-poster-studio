![Academic Poster Studio](assets/banner.svg)

# Academic Poster Studio（学术与工程海报工作流 Skill）

[English](./README.md) | [简体中文](./README.zh-CN.md)

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](./requirements.txt)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill%20(SKILL.md)-15446B.svg)](./SKILL.md)

这是一个面向 **AI Coding Agent** 的**“先出图、先问清、去 AI 味、再精修交付”**海报与展示文稿制作 Skill，完整覆盖从**原始实验数据与课程 Brief** → **内容精简与去 AI 味改写** → **分轮实景样板图选型** → **印刷级 PDF / 300 DPI 出图质检** → **答辩 Q&A 伴生包**的全流程。

---

## 为什么做这个 Skill？

大多数 AI 做海报时容易直接一步到位吐出成品，结果经常出现：
- 未经确认就擅自定下版式和文案，反复返工；
- 满篇 AI 腔（长破折号 `—`、中圆点拼接 `·`、生硬括号数据尾巴、套话堆砌）；
- 抬头过暗、正文发白、卡片套卡片，打印出来“头重脚轻”像贴贴纸；
- 图表标签压字、缺工程希腊符号（如 `ρ`、`Ω`、`Ø`）或误用可变字体导致打印店跑版。

**`academic-poster-studio` 用 6 阶段硬门禁解决以上痛点：**
1. **先问先展示，再动工**：任何文案重写和视觉定稿前，必须先出对照方案或实景样板图。
2. **样板图必须用真实素材**：直接使用你的真实标题、姓名、校徽、实验照片与几何轮廓，拒绝假字占位框。
3. **内置去 AI 味 + 答辩口语标准**：清零 `—` / `·` / AI 套话，把结论改成评委面前脱稿就能顺畅说出口的陈述句。
4. **逐轮模块化选型**：抬头 → 字体（含工程符号压力测试）→ 小标题 → 卡片/小 Box/照片 → 整页色深与色彩面积配重，支持自由混搭或同时导出多版对比（如 `B1 + B3`）。
5. **打印级自动体检与放大镜质检**：一键核验尺寸、字数、字体嵌入、缺字、AI 套话，并拼接高分辨率局部放大图检查标签碰撞。

---

## 六阶段流程总览

```text
Stage 0  数据与规范盘点      ──▶  [Gate 0：确认尺寸/灯光/限制 + Rubric 对齐表]
   ↓
Stage 1  数据转海报骨架      ──▶  [Gate 1：确认单源数据与故事主线]
   ↓
Stage 2  精简 I + 去 AI 味   ──▶  [Gate 2：展示改前 vs 改后方案并确认]
   ↓
Stage 3  精简 II（终版文案） ──▶  [Gate 3：锁定字数、结论陈述句、Next step、引用]
   ↓
Stage 4  分轮实景图册选风格  ──▶  [Gate 4：锁死抬头/字体/小标题/组件/整页配色面积]
   ↓
Stage 5  高精度合成与质检    ──▶  [PDF + 300 DPI 打印图 + 自动体检 + 放大镜图 + 打包]
   ↓
Stage 6  （可选）答辩伴生包  ──▶  [每人 ≥90s 无稿分工提纲 + 高频 Q&A 预演卡]
```

---

## 仓库目录

```text
academic-poster-studio/
├── SKILL.md                             # 主流程、硬门禁与现有 Skill 协同说明
├── README.md                            # 英文说明文档
├── README.zh-CN.md                      # 简体中文说明文档（本文件）
├── requirements.txt                     # 脚本依赖（PyMuPDF, Pillow）
├── LICENSE                              # MIT 开源协议
├── CONTRIBUTING.md                      # 贡献指南
├── CHANGELOG.md                         # 更新日志
├── references/
│   ├── preferences.md                   # 写作/去 AI 味/字体安全与个人默认美学基线
│   ├── de-ai-guide.md                   # AI 腔黑名单与 Before/After 改写示例
│   ├── visual-rounds.md                 # 5 轮实景图册选型与最终确认单模板
│   ├── palettes.md                      # 5 套印刷安全学科色板（海蓝/森林绿/陶土/靛紫/青绿）
│   ├── print-and-rubric.md              # A0 字号换算、纸张/打印店话术与 PPT 模式说明
│   └── defense-pack-and-rubric.md       # 评分标准对齐表 & 无稿答辩 Q&A 模板
└── scripts/
    ├── audit_poster.py                  # 自动体检（尺寸/字数/标点/AI 套话/字体嵌入/缺字）
    ├── crop_qa.py                       # 生成单张高清质检放大镜拼图（防标签遮挡）
    ├── make_lookbook_grid.py            # 将 2–6 张样板图拼成带标注并排对比图册
    └── pack_submission.py               # 交稿规范打包 + 旧版本安全预览归档（默认 dry-run）
```

---

## 安装方式

### 1. 安装 Skill

```bash
# 全局安装（推荐，所有项目通用）
git clone https://github.com/yxjj-create/academic-poster-studio.git ~/.gemini/config/skills/academic-poster-studio

# 或仅安装到当前项目（方便通过 Git 共享给队友）
git clone https://github.com/yxjj-create/academic-poster-studio.git .agents/skills/academic-poster-studio
```

Windows PowerShell 全局安装：

```powershell
git clone https://github.com/yxjj-create/academic-poster-studio.git "$env:USERPROFILE\.gemini\config\skills\academic-poster-studio"
```

### 2. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

---

## 常用脚本命令

```bash
# 1. 自动体检 PDF（A0 竖版 + AI 套话扫描 + 字体嵌入 + 符号检测）
python scripts/audit_poster.py path/to/poster.pdf --expect-a0-portrait --scan-cliches

# 2. 生成高清分块放大质检图（一眼发现徽章/数字重叠）
python scripts/crop_qa.py path/to/poster.pdf --out qa_magnifier.png

# 3. 拼合并排实景选型对比图
python scripts/make_lookbook_grid.py --out board.png --title "配色与面积对比" \
  --item "B1 晴朗海蓝|明亮通透白卡版|b1.png" \
  --item "B3 均衡钢蓝|匀称冰蓝微底版|b3.png"

# 4. 打包交稿文件与打印店说明，并安全预览旧版本归档（默认不移动文件）
python scripts/pack_submission.py \
  --src-dir output/Final_B1 \
  --out-dir submission_bundle \
  --submit-name Group_XX_A0_Poster.pdf \
  --archive-root output --keep Final_B1 --keep Final_B3
```

---

