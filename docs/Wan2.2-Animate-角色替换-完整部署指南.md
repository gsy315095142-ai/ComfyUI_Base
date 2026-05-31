# Wan2.2 Animate 角色替换 - 完整部署指南

> 适用于 ComfyUI，硬件要求：RTX 5090 Laptop (24GB VRAM)  
> 更新时间：2026 年

---

## 一、方案概述

**Wan2.2 Animate** 是阿里通义团队推出的统一角色动画与替换功能，支持两种核心模式：

| 模式 | 功能说明 | 适用场景 |
|------|----------|----------|
| **Mix** | 用参考图中的角色替换视频中的角色 | 角色换脸/换人，保留原视频动作和场景 |
| **Move** | 使用参考图中的角色外观和姿态，在目标视频中生成动作 | 动作迁移，让新角色做原视频的动作 |

---

## 二、所需模型文件清单

### 1. 核心模型（必选）

| 模型文件 | 存放路径 | 说明 |
|----------|----------|------|
| `Wan2_2-Animate-14B_fp8_e4m3fn_scaled_KJ.safetensors` | `models/diffusion_models/` | Animate 14B 主模型（Kijai 仓库 fp8 量化版，推荐） |
| `wan2.2_animate_14B_bf16.safetensors` | `models/diffusion_models/` | Animate 14B 主模型（原始 bf16 精度，需更大显存） |

> **下载地址（二选一）：**
> - fp8 量化版（KJ）：来自 Kijai 仓库或 ComfyOrg 官方直连下载
> - bf16 原版：ModelScope `Wan-AI/Wan2.2-Animate-14B`

### 2. 文本编码器（必选）

| 模型文件 | 存放路径 | 说明 |
|----------|----------|------|
| `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `models/text_encoders/` | UMT5-XXL 文本编码器（fp8 量化） |

### 3. CLIP Vision 模型（必选）

| 模型文件 | 存放路径 | 说明 |
|----------|----------|------|
| `clip_vision_h.safetensors` | `models/clip_visions/` | CLIP Vision H 模型，用于参考图特征提取 |

### 4. VAE 模型（必选）

| 模型文件 | 存放路径 | 说明 |
|----------|----------|------|
| `wan_2.1_vae.safetensors` | `models/vae/` | Wan2.1 VAE 解码器（Wan2.2 通用） |

### 5. LoRA 模型（可选，加速推理）

| 模型文件 | 存放路径 | 说明 |
|----------|----------|------|
| `lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` | `models/loras/` | Lightx2v 4步蒸馏 LoRA，大幅减少采样步数 |

---

## 三、所需自定义节点（插件）

| 插件名称 | 用途 | 安装方式 |
|----------|------|----------|
| **ComfyUI-KJNodes** | 提供 Points Editor 等关键节点 | ComfyUI Manager 搜索安装 |
| **ComfyUI-comfyui_controlnet_aux** | 提供 DWPose Estimator 节点（姿态估计） | ComfyUI Manager 搜索安装 |

> 💡 如果使用 ComfyUI Manager，加载工作流后点击 "Install missing nodes" 即可自动安装缺失节点。

---

## 四、目录结构总览

```
ComfyUI/
└── models/
    ├── diffusion_models/
    │   ├── Wan2_2-Animate-14B_fp8_e4m3fn_scaled_KJ.safetensors   ← 主模型(fp8)
    │   └── wan2.2_animate_14B_bf16.safetensors                   ← 主模型(bf16,可选)
    ├── text_encoders/
    │   └── umt5_xxl_fp8_e4m3fn_scaled.safetensors                ← 文本编码器
    ├── clip_visions/
    │   └── clip_vision_h.safetensors                              ← CLIP Vision
    ├── vae/
    │   └── wan_2.1_vae.safetensors                                ← VAE
    └── loras/
        └── lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors  ← 加速LoRA(可选)
```

---

## 五、模型下载来源

### ComfyOrg 官方直连下载（推荐）
> docs.comfy.org 提供的 Animate 专用下载页面，可在 ComfyUI Manager 中直接获取

### ModelScope（国内推荐）
- `Wan-AI/Wan2.2-Animate-14B`：https://www.modelscope.cn/models/Wan-AI/Wan2.2-Animate-14B

### HuggingFace
- `Wan-AI/Wan2.2-Animate-14B`：主模型
- `comfyanalyzer/umt5_xxl_fp8_e4m3fn_scaled`：文本编码器量化版

---

## 六、工作流使用说明

### Mix 模式（角色替换）
1. 提供一张**参考图**（包含你想要的角色/面孔）
2. 提供一段**目标视频**（要被替换角色的视频）
3. DWPose Estimator 节点会自动检测姿态
4. 使用 Points Editor 微调关键点（可选）
5. 输出：原视频中角色被替换为参考图角色的视频

### Move 模式（动作迁移）
1. 提供一张**参考图**（你的角色外观）
2. 提供一段**驱动视频**（提供动作/运动）
3. 在 Video Sampling and output 子图中切换到 Move 模式
4. 需要提供 `background_video` 和 `character_mask` 输入
5. 输出：参考图角色执行驱动视频中动作的新视频

### 显存建议
- **24GB VRAM**（你的 RTX 5090）：可流畅运行 bf16 原版
- 使用 fp8 量化版更省显存，质量损失极小
- 视频尺寸建议：宽高均为 16 的倍数
- 首次运行建议使用较小尺寸测试

---

## 七、工作流获取

1. **ComfyUI 内置模板**：确保 ComfyUI 已更新，在工作流模板中可找到 Wan2.2 Animate 工作流
2. **ComfyOrg 官方示例**：https://github.com/Comfy-Org/example_workflows （含 animate workflow）
3. **官方文档页面**：
   - https://docs.comfy.org/zh/tutorials/video/wan/wan2-2-animate
   - https://comfyui-wiki.com/zh/tutorial/advanced/video/wan2.2/wan2-2-animate

---

## 八、注意事项

1. ⚠️ 确保你的 **ComfyUI 已更新到最新版本**（Animate 支持需要较新版本）
2. ⚠️ 首次加载工作流时，节点可能缺失——使用 ComfyUI Manager 的 "Install missing nodes" 功能
3. ⚠️ `clip_vision_h.safetensors` 与基础 Wan2.2 模型共用，如果之前已下载可跳过
4. ⚠️ `wan_2.1_vae.safetensors` 同样是 Wan2.1/2.2 通用 VAE，如果之前已有可跳过
5. 💡 `umt5_xxl` 文本编码器也是 Wan2.2 系列通用的，如果已有可跳过

---

*文档来源：docs.comfy.org、comfyui-wiki.com、ModelScope、GitHub*
