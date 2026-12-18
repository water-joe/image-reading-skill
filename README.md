# image-reading

一个面向 Codex 的原生视觉读图 skill。用于数学题、公式、表格、截图、手写标注和普通照片的忠实转录与细节核对。

## 能力

- 先看整图建立布局，再对关键区域裁剪放大
- 保留公式结构、上下标、区间开闭、分段条件、表格行列和图中标注
- 对模糊内容标记 `[unreadable]`，对截断内容明确标注截断位置
- 保留图中实际存在的解法，跳过补写图中缺失的步骤或最终答案
- 用本地像素操作检查位置、尺寸、颜色和差异

## 安装

把 `skills/image-reading` 复制到 Codex 的技能目录：

```powershell
Copy-Item -Recurse .\skills\image-reading "$HOME\.codex\skills\"
```

macOS / Linux：

```bash
cp -R skills/image-reading ~/.codex/skills/
```

## 使用

```text
$image-reading 读取这张数学题图片，逐字转录公式并核对关键符号。
```

## 验证结果

测试集包含 8 张数学题图 + 1 张 2 倍放大图，覆盖对数、泰勒展开、极限、分段函数、递推数列、选择题、夹逼准则、截断题干和手写标注。

| 指标 | native 直读 | image-reading skill |
|---|---:|---:|
| 有效输出 | 9/9 | 9/9 |
| 关键点命中 | 54/56 | 56/56 |
| 幻觉 | 1 | 0 |

测试中发现并修正了两类问题：

- 源图在句末、公式中段或最终值前截断时，skill 会明确标注截断并跳过补全
- 外部 OpenAI-compatible 端点偶发注入人格前缀时，接入层需要固定 system message，并剥离正文前缀

## 结构

```text
skills/image-reading/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── math-and-formulas.md
│   └── toolkit-bridge.md
└── scripts/
    └── inspect_region.py
```

`references/toolkit-bridge.md` 仅用于和外部视觉工具做可选对照或回退。默认路径始终是模型原生图像输入。

## 可选依赖

`scripts/inspect_region.py` 需要 Pillow：

```bash
uv add pillow
```
