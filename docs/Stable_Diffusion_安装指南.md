# Stable Diffusion 本地安装指南

> 适用配置：Intel i5-14400 / RTX 4060 8GB / 32GB 内存 / 1TB NVMe SSD / Windows 11
>
> 编写日期：2026年5月

---

## 目录

1. [环境准备](#1-环境准备)
2. [方案一：ComfyUI（推荐）](#2-方案一comfyui推荐)
3. [方案二：Stable Diffusion WebUI (A1111)](#3-方案二stable-diffusion-webui-a1111)
4. [方案三：Fooocus（最简单）](#4-方案三fooocus最简单)
5. [模型下载](#5-模型下载)
6. [启动参数优化（RTX 4060 专用）](#6-启动参数优化rtx-4060-专用)
7. [常见问题排查](#7-常见问题排查)
8. [推荐学习资源](#8-推荐学习资源)

---

## 1. 环境准备

以下软件是所有方案共同的依赖，请先安装。

### 1.1 Python

- **版本要求**：Python 3.10.x（**不要用 3.11+**，部分依赖可能不兼容）
- **下载地址**：https://www.python.org/downloads/release/python-31011/
- 安装时务必勾选 **「Add Python to PATH」**
- 安装完成后，打开 CMD 验证：
  ```
  python --version
  pip --version
  ```

### 1.2 Git

- **下载地址**：https://git-scm.com/download/win
- 安装时保持默认选项即可
- 验证：
  ```
  git --version
  ```

### 1.3 NVIDIA 驱动

- 你的驱动版本 591.74 已经足够新，无需额外操作
- 如需更新：https://www.nvidia.com/drivers
- 验证 CUDA 可用：
  ```
  nvidia-smi
  ```

### 1.4 CUDA & cuDNN（可选）

> ComfyUI / A1111 通常会自动下载所需的 CUDA 库（通过 PyTorch），一般不需要手动安装。以下仅供参考。

- CUDA Toolkit 12.x：https://developer.nvidia.com/cuda-downloads
- cuDNN 8.x：https://developer.nvidia.com/cudnn

---

## 2. 方案一：ComfyUI（推荐）

> 🌟 **为什么推荐 ComfyUI？**
> - 节点式工作流，灵活度最高
> - 显存占用优化好，8GB 显卡友好
> - 社区活跃，插件/工作流丰富
> - 原生支持 SDXL、FLUX、SD3 等新模型

### 2.1 安装步骤

#### 方法 A：官方安装包（推荐新手）

1. 访问 ComfyUI 官方 GitHub Releases 页面：
   https://github.com/comfyanonymous/ComfyUI/releases
2. 下载最新的 `ComfyUI_windows_portable_nvidia_cu12_or_cpu.7z`
3. 解压到你想要的目录（建议：`D:\AI_Program\SD\ComfyUI`）
4. 双击 `run_nvidia_gpu.bat` 启动

#### 方法 B：Git 克隆（方便更新）

```cmd
cd D:\AI_Program\SD
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
python -m venv venv
venv\Scripts\activate
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt
```

启动：
```cmd
cd D:\AI_Program\SD\ComfyUI
venv\Scripts\activate
python main.py --windows-standalone-build
```

### 2.2 放置模型

将下载的模型文件（`.safetensors` 或 `.ckpt`）放到：

| 模型类型 | 放置路径 |
|---|---|
| 主模型（Checkpoint） | `ComfyUI/models/checkpoints/` |
| VAE | `ComfyUI/models/vae/` |
| LoRA | `ComfyUI/models/loras/` |
| ControlNet | `ComfyUI/models/controlnet/` |
| Embeddings (Textual Inversion) | `ComfyUI/models/embeddings/` |

### 2.3 安装 ComfyUI Manager（插件管理器，强烈推荐）

```cmd
cd D:\AI_Program\SD\ComfyUI\custom_nodes
git clone https://github.com/ltdrdata/ComfyUI-Manager.git
```

安装后，ComfyUI 界面上会出现「Manager」按钮，可以一键安装/更新其他插件和模型。

---

## 3. 方案二：Stable Diffusion WebUI (A1111)

> 适合新手入门，界面直观，教程最多

### 3.1 一键安装

```cmd
cd D:\AI_Program\SD
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git
cd stable-diffusion-webui
```

编辑 `webui-user.bat`，添加以下内容（适配 RTX 4060 8GB）：

```bat
@echo off

set PYTHON=
set GIT=
set VENV_DIR=

set COMMANDLINE_ARGS=--xformers --medvram --theme dark

call webui.bat
```

双击 `webui-user.bat` 启动（首次启动会自动下载依赖，需要等待较长时间）。

### 3.2 放置模型

| 模型类型 | 放置路径 |
|---|---|
| 主模型（Checkpoint） | `models/Stable-diffusion/` |
| VAE | `models/VAE/` |
| LoRA | `models/Lora/` |
| ControlNet | `models/ControlNet/` |
| Embeddings | `embeddings/` |

### 3.3 关键参数说明

| 参数 | 作用 |
|---|---|
| `--xformers` | 启用 xformers 显存优化（推荐开启） |
| `--medvram` | 中等显存模式（适合 8GB 显卡） |
| `--lowvram` | 低显存模式（4GB 以下用） |
| `--theme dark` | 暗色主题 |
| `--api` | 开启 REST API 接口 |
| `--listen` | 允许局域网访问 |

---

## 4. 方案三：Fooocus（最简单）

> 开箱即用，内置模型管理，适合快速出图

### 4.1 安装步骤

1. 访问：https://github.com/lllyasviel/Fooocus/releases
2. 下载最新的 `Fooocus_win64_nvidia_cu12.7z`
3. 解压到 `D:\AI_Program\SD\Fooocus`
4. 双击 `run.bat` 启动
5. 首次启动会自动下载默认模型（SDXL），等待即可

### 4.2 使用自己的模型

将模型放到 `D:\AI_Program\SD\Fooocus\models\checkpoints\` 目录下。

Fooocus 启动后可在界面左下角选择模型。

---

## 5. 模型下载

### 5.1 推荐模型列表

#### SD 1.5 系列（轻量、速度快）

| 模型名称 | 特点 | 下载来源 |
|---|---|---|
| `v1-5-pruned-emaonly.safetensors` | 官方基础模型 | HuggingFace |
| `Deliberate v6` | 写实风格，全能型 | CivitAI |
| `Anything V5` | 二次元/动漫风格 | CivitAI |
| `Realistic Vision v6` | 高质量写实人像 | CivitAI |

#### SDXL 系列（更高质量）

| 模型名称 | 特点 | 显存需求 |
|---|---|---|
| `sd_xl_base_1.0.safetensors` | SDXL 官方基础模型 | 8GB 足够 |
| `Juggernaut XL v9` | 写实全能王 | 8GB 足够 |
| `DreamShaper XL` | 艺术风格多样 | 8GB 足够 |

#### FLUX 系列（2024-2025 最佳开源模型）

| 模型名称 | 特点 | 显存需求 |
|---|---|---|
| `flux1-schnell.safetensors` | 快速版，Apache 2.0 可商用 | 8GB 可用 |
| `flux1-dev-fp8.safetensors` | dev版 fp8 量化 | 8GB 可用 |

#### Wan 2.7-Image（阿里，中文优秀）

| 模型名称 | 特点 |
|---|---|
| `wan2.7-image` | 中文理解优秀，文字渲染强 |

### 5.2 模型下载渠道

| 平台 | 地址 | 说明 |
|---|---|---|
| **CivitAI** | https://civitai.com | 最大 SD 模型社区，免费下载 |
| **HuggingFace** | https://huggingface.co/models | 官方模型托管，直接下载 |
| **LibLibAI** | https://www.liblib.art | 国内平台，下载速度快 |

> ⚠️ **提示**：CivitAI 和 HuggingFace 在国内可能需要科学上网。LibLibAI 是国内平台，下载速度较快。

---

## 6. 启动参数优化（RTX 4060 专用）

你的 RTX 4060 有 **8GB 显存**，以下是最优配置：

### ComfyUI

直接启动即可，ComfyUI 会自动管理显存，无需额外参数。

如果跑 FLUX 等大模型出现显存不足，可以在启动时添加：
```cmd
python main.py --lowvram
```

### A1111 (webui-user.bat)

```bat
set COMMANDLINE_ARGS=--xformers --medvram --theme dark
```

### 生成参数建议

| 参数 | SD 1.5 | SDXL |
|---|---|---|
| 分辨率 | 512×512 | 1024×1024 |
| 采样步数 | 20-30 | 20-30 |
| CFG Scale | 7-8 | 5-7 |
| Batch Size | 1-4 | 1-2 |
| 采样器 | DPM++ 2M Karras | Euler a / DPM++ 2M |

---

## 7. 常见问题排查

### Q1：启动报错 `torch.cuda.OutOfMemoryError`

**解决方案**：
- ComfyUI：加 `--lowvram` 参数
- A1111：将 `--medvram` 改为 `--lowvram`
- 关闭其他占用显存的程序（浏览器、游戏等）
- 降低生图分辨率

### Q2：生成速度很慢

**解决方案**：
- 确认使用的是 GPU 而非 CPU（查看终端日志是否有 `CUDA` 字样）
- 确保启用了 `--xformers`
- 检查 PyTorch 是否安装了 CUDA 版本：
  ```python
  import torch
  print(torch.cuda.is_available())  # 应返回 True
  print(torch.version.cuda)         # 应有版本号
  ```

### Q3：pip 安装依赖报错

**解决方案**：
- 使用国内镜像源：
  ```
  pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
  ```
- 或临时使用：
  ```
  pip install xxx -i https://pypi.tuna.tsinghua.edu.cn/simple
  ```

### Q4：模型加载失败 / 生成黑图

**解决方案**：
- 确认模型文件完整（对比文件大小）
- 尝试更换 VAE（如 `vae-ft-mse-840000` 适用于 SD 1.5）
- 检查模型是否与当前架构匹配（SD 1.5 模型不能直接用于 SDXL 工作流）

### Q5：ComfyUI 界面打不开

**解决方案**：
- 检查终端是否显示 `To see the GUI go to: http://127.0.0.1:8188`
- 手动在浏览器输入 `http://127.0.0.1:8188`
- 检查防火墙是否拦截

---

## 8. 推荐学习资源

### 入门教程

| 资源 | 链接 | 说明 |
|---|---|---|
| ComfyUI 官方文档 | https://docs.comfy.org | 官方文档和示例 |
| CivitAI 教程区 | https://civitai.com/articles | 社区教程 |
| B站搜索 | 搜索「ComfyUI 教程」 | 大量中文视频教程 |

### 工作流/插件

| 资源 | 说明 |
|---|---|
| ComfyUI Examples | https://comfyanonymous.github.io/ComfyUI_examples/ |
| ComfyUI Manager | 插件管理器，可一键安装插件 |
| OpenArt | https://openart.ai/workflows | ComfyUI 工作流分享社区 |

### Prompt 编写技巧

| 网站 | 说明 |
|---|---|
| CivitAI 图片广场 | 查看别人用的 prompt |
| PromptHero | https://prompthero.com |
| 需要记住的格式 | `主体描述, 风格, 画质词, 负面提示词` |

---

## 附录：快速启动命令速查

### ComfyUI
```cmd
cd D:\AI_Program\SD\ComfyUI
run_nvidia_gpu.bat
```
访问：http://127.0.0.1:8188

### A1111
```cmd
cd D:\AI_Program\SD\stable-diffusion-webui
webui-user.bat
```
访问：http://127.0.0.1:7860

### Fooocus
```cmd
cd D:\AI_Program\SD\Fooocus
run.bat
```
访问：http://127.0.0.1:7865

---

> 💡 **建议**：如果不确定选哪个方案，**优先安装 ComfyUI**。它是目前发展最快、功能最强的方案，虽然学习曲线稍高，但上手后体验最好。
