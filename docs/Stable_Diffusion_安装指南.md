# ComfyUI 本地部署完整指南

> 本指南基于 2026 年 5 月在 Windows 11（RTX 4060 8GB / 32GB 内存）上的**实际部署经验**编写，每一步都经过验证。
>
> 适用于：任何配有 NVIDIA 显卡（6GB+ 显存）的 Windows 电脑。

---

## 目录

1. [环境准备](#1-环境准备)
2. [克隆 ComfyUI 仓库](#2-克隆-comfyui-仓库)
3. [创建虚拟环境](#3-创建虚拟环境)
4. [安装 PyTorch（CUDA 版）](#4-安装-pytorchcuda-版)
5. [安装 ComfyUI 依赖](#5-安装-comfyui-依赖)
6. [首次启动验证](#6-首次启动验证)
7. [下载模型](#7-下载模型)
8. [生成第一张图](#8-生成第一张图)
9. [日常启动命令速查](#9-日常启动命令速查)
10. [常见问题排查](#10-常见问题排查)
11. [进阶：安装插件和下载更多模型](#11-进阶安装插件和下载更多模型)
12. [推荐学习资源](#12-推荐学习资源)

---

## 1. 环境准备

以下软件需要提前安装。

### 1.1 Python

- **版本要求**：Python 3.10 ~ 3.12 均可（实测 3.12 可正常运行）
- **下载地址**：https://www.python.org/downloads/
- ⚠️ 安装时务必勾选 **「Add Python to PATH」**
- 安装完成后，打开 CMD 验证：
  ```
  python --version
  pip --version
  ```

> 💡 如果电脑上已有其他版本的 Python（比如 3.12），可以直接用，不需要额外装 3.10。
> 多版本共存时，安装时不勾选「Add to PATH」，后面用绝对路径指定即可。

### 1.2 Git

- **下载地址**：https://git-scm.com/download/win
- 安装保持默认选项
- 验证：
  ```
  git --version
  ```

### 1.3 确认 NVIDIA 驱动正常

打开 CMD 运行：
```
nvidia-smi
```
能看到显卡信息和驱动版本即可。驱动版本建议 530+（一般保持更新就好）。

---

## 2. 克隆 ComfyUI 仓库

打开 CMD，进入你想安装的目录（以 `D:\AI_Program\SD` 为例）：

### 方法 A：SSH 克隆（推荐，稳定）

```cmd
cd D:\AI_Program\SD
git clone --depth 1 git@github.com:comfyanonymous/ComfyUI.git
```

> `--depth 1` 只拉最新一次提交，大幅减少下载量。

### 方法 B：HTTPS 浅克隆

```cmd
cd D:\AI_Program\SD
git clone --depth 1 https://github.com/comfyanonymous/ComfyUI.git
```

> ⚠️ 如果 HTTPS 超时，改用方法 A 的 SSH 方式。

### 方法 C：下载官方便携包（不想折腾 Git 的选择）

1. 访问 https://github.com/comfyanonymous/ComfyUI/releases
2. 下载最新的 `ComfyUI_windows_portable_nvidia_cu12_or_cpu.7z`
3. 解压到目标目录
4. 跳到第 7 步下载模型（便携包已自带 Python 和 PyTorch）

---

## 3. 创建虚拟环境

```cmd
cd D:\AI_Program\SD\ComfyUI
python -m venv venv
```

验证虚拟环境中的 Python 版本：

```cmd
venv\Scripts\python.exe --version
```

---

## 4. 安装 PyTorch（CUDA 版）

> ⚠️ 这是最关键的一步。PyTorch 的 CUDA 版本必须和你安装的驱动匹配。
> 本指南使用 CUDA 12.4，兼容 NVIDIA 驱动 530+。

### 安装命令

```cmd
D:\AI_Program\SD\ComfyUI\venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
```

> ⏳ **耐心等待**：torch 主包约 2.5GB，下载 + 解压需要 5-10 分钟（取决于网速）。
> 不要中途关闭窗口！看到 `Successfully installed torch-xxx` 才算完成。

### 如果下载太慢

可以使用国内镜像加速：

```cmd
D:\AI_Program\SD\ComfyUI\venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://mirror.sjtu.edu.cn/pytorch-wheels/cu124
```

### 验证安装

```cmd
D:\AI_Program\SD\ComfyUI\venv\Scripts\python.exe -c "import torch; print('PyTorch:', torch.__version__); print('CUDA:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'N/A')"
```

预期输出：
```
PyTorch: 2.6.0+cu124
CUDA: True
GPU: NVIDIA GeForce RTX 4060
```

> ⚠️ 如果 `CUDA: False`，说明显卡驱动或 PyTorch 版本有问题，参考第 10 节排查。

---

## 5. 安装 ComfyUI 依赖

```cmd
D:\AI_Program\SD\ComfyUI\venv\Scripts\pip.exe install -r D:\AI_Program\SD\ComfyUI\requirements.txt
```

> ⏳ 这一步会下载 transformers、safetensors 等依赖，约需 2-5 分钟。

看到最后的输出包含类似以下内容即为成功：
```
[notice] A new release of pip is available: ...
```

---

## 6. 首次启动验证

```cmd
cd D:\AI_Program\SD\ComfyUI
venv\Scripts\python.exe main.py --windows-standalone-build
```

等待几秒，看到以下输出即启动成功：

```
Starting server
To see the GUI go to: http://127.0.0.1:8188
```

打开浏览器访问 **http://127.0.0.1:8188** ，能看到 ComfyUI 界面即可。

> 此时还没有模型，先确认能正常启动，按 `Ctrl+C` 关闭。

---

## 7. 下载模型

> ComfyUI 需要至少一个 Checkpoint 模型才能生图。

### 7.1 推荐首选模型：Juggernaut XL v9

| 属性 | 说明 |
|---|---|
| 架构 | SDXL |
| 风格 | 写实全能 |
| 体积 | 约 6.5GB |
| 显存需求 | 8GB 足够 |

**下载地址（二选一）：**

| 渠道 | 链接 |
|---|---|
| HuggingFace | https://huggingface.co/RunDiffusion/Juggernaut-XL-v9 |
| CivitAI | 搜索「Juggernaut XL v9」 |

下载 `.safetensors` 文件后，放到：

```
D:\AI_Program\SD\ComfyUI\models\checkpoints\
```

> 💡 如果网站打不开（需要科学上网），可以用国内平台 **LibLibAI**（https://www.liblib.art）搜索下载。

### 7.2 其他推荐模型（可选）

| 模型 | 架构 | 特点 | 适合场景 |
|---|---|---|---|
| DreamShaper XL | SDXL | 艺术风格多样 | 插画、风格化 |
| Realistic Vision | SD 1.5 | 写实人像经典 | 人像特写（更快） |
| FLUX.1 [schnell] | FLUX | 开源速度快 | 通用（需 FLUX 工作流） |
| Wan 2.7-Image | Wan | 中文理解好 | 中文提示词 |

### 7.3 模型放置路径速查

| 模型类型 | 放到这个目录 |
|---|---|
| 主模型（Checkpoint） | `ComfyUI/models/checkpoints/` |
| LoRA | `ComfyUI/models/loras/` |
| VAE | `ComfyUI/models/vae/` |
| ControlNet | `ComfyUI/models/controlnet/` |
| Embeddings | `ComfyUI/models/embeddings/` |

---

## 8. 生成第一张图

### 8.1 启动 ComfyUI

```cmd
cd D:\AI_Program\SD\ComfyUI
venv\Scripts\python.exe main.py --windows-standalone-build
```

浏览器打开 http://127.0.0.1:8188

### 8.2 加载工作流模板

1. 点击界面上的 **模板/工作流** 按钮（通常在左侧或顶部工具栏）
2. 搜索关键词 **`SDXL`**
3. 选择 **「SDXL 简单版」**（或类似的基础 SDXL 文生图模板）

> ⚠️ 不要选 FLUX 模板，FLUX 和 SDXL 是不同的架构，模型不兼容！

### 8.3 选择模型

在工作流画布上找到 **Load Checkpoint** 节点（一个长方形方块），点击模型名称下拉框，选择：

```
Juggernaut-XL_v9_RunDiffusionPhoto_v2
```

### 8.4 填写提示词

找到两个 **CLIP Text Encode** 节点（有文本框的方块）：

| 节点 | 填写内容 |
|---|---|
| 正面（Positive） | `masterpiece, best quality, a beautiful girl standing in a flower field, golden hour lighting, soft bokeh, photorealistic, 8k` |
| 负面（Negative） | `worst quality, low quality, blurry, deformed, ugly, bad anatomy` |

> 💡 如果不确定哪个是正面/负面，看连线：连接到 Positive 端口的是正面。

### 8.5 生成

点击右侧的 **「Queue Prompt」** 按钮，等待生成！

> ⏱️ 首次生成会较慢（需要加载模型到显存），后续生成会快很多。
> RTX 4060 生成一张 1024×1024 的图大约 10-20 秒。

---

## 9. 日常启动命令速查

### 快速启动（保存为 .bat 文件更方便）

创建文件 `D:\AI_Program\SD\start_comfyui.bat`，内容：

```bat
@echo off
cd /d D:\AI_Program\SD\ComfyUI
venv\Scripts\python.exe main.py --windows-standalone-build
pause
```

以后双击这个 `.bat` 文件就能启动 ComfyUI。

### 访问地址

http://127.0.0.1:8188

### 关闭 ComfyUI

在启动窗口按 `Ctrl + C`，或直接关闭窗口。

---

## 10. 常见问题排查

### Q1：`torch.cuda.OutOfMemoryError` 显存不足

**解决方案**：
- 降低分辨率（如从 1024×1024 降到 768×768）
- 使用 `--lowvram` 参数启动：
  ```cmd
  venv\Scripts\python.exe main.py --lowvram
  ```
- 关闭浏览器等其他占显存的程序

### Q2：`CUDA available: False`（GPU 未识别）

**解决方案**：
1. 确认驱动正常：`nvidia-smi` 能否显示显卡信息
2. 确认安装了 CUDA 版的 PyTorch（不是 CPU 版）：
   ```cmd
   venv\Scripts\python.exe -c "import torch; print(torch.version.cuda)"
   ```
   应输出 `12.4` 之类的版本号，如果是 `None` 说明装的是 CPU 版。
3. 重新安装 PyTorch CUDA 版（参考第 4 步）

### Q3：pip 下载太慢 / 超时

**解决方案**：使用国内镜像源

```cmd
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

或临时使用：
```cmd
pip install xxx -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q4：git clone 超时

**解决方案**：
- 使用 `--depth 1` 浅克隆
- 换用 SSH 方式（需先配置 SSH Key）
- 使用代理

### Q5：模型加载后生成黑图 / 报错

**解决方案**：
- 确认模型文件完整（对比文件大小）
- 确认工作流模板和模型架构匹配（SDXL 模型用 SDXL 模板）
- 尝试更换 VAE 模型

### Q6：Python 版本问题（多版本共存）

如果电脑有多个 Python 版本，可以用绝对路径指定：

```cmd
:: 用绝对路径创建虚拟环境
C:\Python310\python.exe -m venv D:\AI_Program\SD\ComfyUI\venv

:: 后续用虚拟环境内的 Python
D:\AI_Program\SD\ComfyUI\venv\Scripts\python.exe main.py
```

### Q7：ComfyUI 界面打不开

- 确认终端显示 `To see the GUI go to: http://127.0.0.1:8188`
- 手动在浏览器输入 http://127.0.0.1:8188
- 检查防火墙是否拦截

---

## 11. 进阶：安装插件和下载更多模型

### 11.1 安装 ComfyUI Manager（强烈推荐）

ComfyUI Manager 是一个插件管理器，可以一键安装/更新其他插件和模型。

```cmd
cd D:\AI_Program\SD\ComfyUI\custom_nodes
git clone https://github.com/ltdrdata/ComfyUI-Manager.git
```

重启 ComfyUI 后，界面上会出现 **「Manager」** 按钮。

### 11.2 常用插件推荐

| 插件 | 功能 |
|---|---|
| ComfyUI-Manager | 插件管理器（必装） |
| ComfyUI-Impact-Pack | 检测器、局部修复、细节增强 |
| ComfyUI-ControlNet-Aux | ControlNet 预处理器 |
| ComfyUI-AdvancedLivePortrait | LivePortrait 人脸驱动 |

### 11.3 模型下载渠道

| 平台 | 地址 | 说明 |
|---|---|---|
| **CivitAI** | https://civitai.com | 最大 SD 模型社区 |
| **HuggingFace** | https://huggingface.co/models | 官方模型托管 |
| **LibLibAI** | https://www.liblib.art | 国内平台，速度快 |

---

## 12. 推荐学习资源

### 教程

| 资源 | 说明 |
|---|---|
| ComfyUI 官方文档 | https://docs.comfy.org |
| ComfyUI 官方示例 | https://comfyanonymous.github.io/ComfyUI_examples/ |
| B站搜索「ComfyUI 教程」 | 大量中文视频教程 |
| CivitAI Articles | https://civitai.com/articles |

### Prompt 编写技巧

基本格式：`画质词, 主体描述, 场景/环境, 光线, 风格`

**正面提示词示例**：
```
masterpiece, best quality, 1girl, long hair, white dress, standing in a flower field, golden hour, warm sunlight, bokeh, photorealistic, 8k, ultra detailed
```

**负面提示词示例**：
```
worst quality, low quality, blurry, deformed, ugly, bad anatomy, extra fingers, missing fingers, watermark, text
```

### 工作流分享

| 平台 | 地址 |
|---|---|
| OpenArt | https://openart.ai/workflows |
| ComfyUI Examples | https://comfyanonymous.github.io/ComfyUI_examples/ |

---

## 附录：完整部署流程速查（复制粘贴版）

以下是从零到生图的完整命令序列，可直接复制执行：

```cmd
:: ========== 第1步：克隆仓库 ==========
cd D:\AI_Program\SD
git clone --depth 1 git@github.com:comfyanonymous/ComfyUI.git

:: ========== 第2步：创建虚拟环境 ==========
cd ComfyUI
python -m venv venv

:: ========== 第3步：安装 PyTorch CUDA 版 ==========
venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124

:: ========== 第4步：安装 ComfyUI 依赖 ==========
venv\Scripts\pip.exe install -r requirements.txt

:: ========== 第5步：下载模型 ==========
:: 手动下载 Juggernaut XL v9 放到 models\checkpoints\ 目录
:: 下载地址：https://huggingface.co/RunDiffusion/Juggernaut-XL-v9

:: ========== 第6步：启动 ==========
venv\Scripts\python.exe main.py --windows-standalone-build

:: ========== 打开浏览器 ==========
:: http://127.0.0.1:8188
:: 加载 SDXL 模板 → 选模型 → 填提示词 → Queue Prompt
```

---

> 📝 本指南持续更新中。如有问题，请参考「常见问题排查」章节或查阅 ComfyUI 官方文档。
