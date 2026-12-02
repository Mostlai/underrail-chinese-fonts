**📦 直接下载：[苹方简体 v2 · ZIP](https://github.com/Mostlai/underrail-chinese-fonts/releases/download/v1.0.0/Underrail-PingFang-SC-C061-v2.zip) · [萝莉体 · ZIP](https://github.com/Mostlai/underrail-chinese-fonts/releases/download/v1.0.0/Underrail-Luoli-C061.zip)**

<div align="center">

# 🚇 Underrail 中文字体包

### 换一种字体，继续你的地铁之旅。

苹方的清爽 · 萝莉体的手写感 · 同一片地下世界

[![Release](https://img.shields.io/github/v/release/Mostlai/underrail-chinese-fonts?style=for-the-badge&color=bd9855&label=RELEASE)](https://github.com/Mostlai/underrail-chinese-fonts/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Mostlai/underrail-chinese-fonts/total?style=for-the-badge&color=628f83&label=DOWNLOADS)](https://github.com/Mostlai/underrail-chinese-fonts/releases)
[![字体](https://img.shields.io/badge/FONTS-2_PACKS-8d78b5?style=for-the-badge)](#-选择你的字体)
[![适配汉化](https://img.shields.io/badge/C_PATCH-0.6.1_BETA-6385ac?style=for-the-badge)](#-安装只需四步)

[📥 下载](#-选择你的字体) · [🖼️ 看效果](#-效果画廊) · [🛠️ 安装](#-安装只需四步) · [❓ 常见问题](#-常见问题) · [⚙️ 自行构建](#-自行构建)

</div>

---

> **字体包 ≠ 汉化包。** 请先安装 [C 版汉化补丁](https://github.com/1899-000/Underrail_Chinese_translation_C/releases)，再覆盖字体。Release ZIP 内已包含可直接使用的 `.xnb` 资源，无需自行编译或安装系统字体。

## 📦 选择你的字体


| 字体 | 下载文件 | 风格 |
| --- | --- | --- |
| 🍃 苹方简体 Regular v2 | [⬇️ 下载 ZIP · 约 148 MB](https://github.com/Mostlai/underrail-chinese-fonts/releases/download/v1.0.0/Underrail-PingFang-SC-C061-v2.zip) | 自然字宽、规整清爽 |
| ✍️ 萝莉体 | [⬇️ 下载 ZIP · 约 157 MB](https://github.com/Mostlai/underrail-chinese-fonts/releases/download/v1.0.0/Underrail-Luoli-C061.zip) | 圆润手写风格 |
| 🔤 微软雅黑 | [仅查看效果](previews/yahei-comparison.png) | 规整、略紧凑 |

**[全部 Releases](https://github.com/Mostlai/underrail-chinese-fonts/releases) · [SHA256 校验文件](https://github.com/Mostlai/underrail-chinese-fonts/releases/download/v1.0.0/SHA256SUMS.txt)**

请下载上面的字体 ZIP；“Code → Download ZIP” 仅包含仓库源码与文档。

每包包含 **73 个 `.xnb` 字体文件**，实际为两套字形：13px/19px 字号，对应 **16px/22px 行高**。两套都要保留，由游戏按界面配置调用，不需要二选一。

## 🖼️ 效果画廊

以下图片从字体图集离线绘制，**不是游戏截图**。采用自然字宽和 4 倍超采样抗锯齿。

### 🍃 苹方 · 清爽规整

![苹方与原汉化字体对比](previews/pingfang.png)

### ✍️ 萝莉体 · 圆润手写

![萝莉体与苹方对比](previews/luoli-comparison.png)

<details>
<summary>🔎 展开三款字体对比：微软雅黑 / 苹方 / 萝莉体</summary>

![三种字体对比](previews/yahei-comparison.png)

</details>

## 🛠️ 安装只需四步

1. **关闭游戏**，找到 `underrail.exe` 所在的游戏根目录。
2. **完整备份游戏的 `data/fonts` 文件夹**，保存到其他位置。
3. **解压并覆盖**：将包内 `data/fonts` 中的 73 个 `.xnb` 文件复制到游戏 `data/fonts`，覆盖同名文件。
4. **重新启动游戏**，继续使用原有汉化语言。

只覆盖同名文件，不要删除整个原字体文件夹。不需要 UnderRailWorks，也不需要在 Windows 上另行安装苹方或萝莉体。

还原时，将最初备份中的同名字体文件复制回游戏 `data/fonts`。切换字体时请一直保留这份原始备份。

每个 Release ZIP 内附可选的 Windows PowerShell 安装、还原脚本，会核验文件并备份。自动安装只接受匹配的原始 C 版 0.6.1 字体；已安装其他字体包时先还原再运行。

完整说明：[苹方](docs/pingfang.txt) · [萝莉体](docs/luoli.txt)。

## ❓ 常见问题

| 问题 | 回答 |
| --- | --- |
| 自带中文汉化吗？ | 不含汉化文本，需要先装 C 版汉化补丁。 |
| 下载后还要编译吗？ | 不需要，Release ZIP 内就是可覆盖的游戏字体文件。 |
| 16px 和 22px 选哪个？ | 两套都保留，由游戏调用；它们表示行高。 |
| 要装 Mod 框架或系统字体吗？ | 不需要。 |
| 能切换另一套字体吗？ | 可以，保留最初备份，覆盖另一包的同名文件即可。 |
| 如何恢复原字体？ | 将最初备份的同名字体文件复制回 `data/fonts`。 |
| 所有汉化版本都支持吗？ | 按 C 版 0.6.1 Beta 制作，其他版本尚未验证。 |

## 🧪 兼容性与验证

- 以 C 版汉化 0.6.1 Beta 的字体结构为模板；其他汉化版本尚未验证。
- 保留原来的 7,103 个字符、行高、spacing 和默认替代字符。
- 使用替换字体的自然字宽，因此长文本换行及固定控件边界可能与原汉化不同。
- 苹方不支持的 100 个字符、萝莉体不支持的 15 个字符沿用原汉化字形，不扩展原有字符集。
- 已检查 XNB 原文件字节往返、新文件解析、字符表、图集边界、RGBA 预乘格式、包内 SHA256 与 ZIP CRC。验证记录见 [validation](validation)。
- **未做游戏启动及游戏内 UI 实测；PowerShell 脚本未在 Windows 执行测试。**

Release 中的 `SHA256SUMS.txt` 可校验 ZIP 文件。Windows 示例：

```powershell
Get-FileHash .\Underrail-PingFang-SC-C061-v2.zip -Algorithm SHA256
```

## ⚙️ 自行构建

<details>
<summary>给想自己换字体的人：展开构建步骤</summary>


需要 Python 3、原 C 版汉化压缩包，以及自行准备的字体文件。

```sh
python3 -m pip install -r tools/requirements.txt
```

苹方示例（TTC 索引因字体版本而异，先核实索引 3 是否为 PingFang SC Regular）：

```sh
python3 tools/build_pingfang.py \
  --patch Version-C-Chinese-Patch-0.6.1-Beta.zip \
  --font /path/to/PingFang.ttc --index 3 \
  --label 苹方简体 --out rebuilt
```

萝莉体示例：

```sh
python3 tools/build_pingfang.py \
  --patch Version-C-Chinese-Patch-0.6.1-Beta.zip \
  --font /path/to/萝莉体_0.ttf --index 0 \
  --label 萝莉体 --small-baseline 12 --out rebuilt
```

脚本文件名沿用最初苹方版工具，现可接受其他 TTF/TTC 字体。构建仅生成字体资源、预览及 manifest，不自动安装到游戏。`tools/Install.ps1` 和 `tools/Restore.ps1` 应与构建结果及 `manifest.json` 放在同一目录使用。

</details>

## 📚 来源与权利说明

- 汉化模板：[1899-000/Underrail_Chinese_translation_C](https://github.com/1899-000/Underrail_Chinese_translation_C)。原补丁说明标注其字体来自 wiike 汉化。
- 苹方使用 PingFang SC Regular，没有附带原始 TTC 文件。
- 萝莉体下载自 [elinayes/fonts-084](https://github.com/elinayes/fonts-084/blob/main/%E8%90%9D%E8%8E%89%E4%BD%93_0.ttf)。内部名称残留 `Heiti SC Light`，实际字形为手写风格；内部修改记录为 `Modified By 大宁@Opda`，版权记录为 Changzhou SinoType Technology Co., Ltd.。下载仓库没有提供原字体授权文本。
- 微软雅黑仅用于预览，字体来源为 [fernvenue/microsoft-yahei](https://github.com/fernvenue/microsoft-yahei)，权利记录为 Microsoft Corporation 与 Beijing Founder Electronics Co. Ltd.。

字体、沿用字形及游戏的权利属于各自权利人；**公开代码和下载不代表这些字体获得开源或再分发授权**。不附原始 TTF/TTC 字体，不包含游戏程序或汉化文本。
