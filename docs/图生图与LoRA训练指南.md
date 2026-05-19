# ComfyUI 图生图与 LoRA 训练指南

> 基于 RTX 4060 8GB / 32GB 内存 / Windows 11 环境编写
>
> 编写日期：2026年5月

---

## 目录

**第一部分：图生图（Image to Image）**
1. [图生图概述](#一图生图概述)
2. [ComfyUI 图生图工作流搭建](#二comfyui-图生图工作流搭建)
3. [图生图核心参数详解](#三图生图核心参数详解)
4. [常见图生图场景实操](#四常见图生图场景实操)

**第二部分：LoRA 训练**
5. [LoRA 训练概述](#五lora-训练概述)
6. [硬件能力评估（RTX 4060）](#六硬件能力评估rtx-4060)
7. [训练工具选择与安装](#七训练工具选择与安装)
8. [LoRA 训练完整流程](#八lora-训练完整流程)
9. [训练参数推荐（RTX 4060 专用）](#九训练参数推荐rtx-4060-专用)
10. [LoRA 效果测试与调优](#十lora-效果测试与调优)
11. [常见问题排查](#十一常见问题排查)

---

# 第一部分：图生图（Image to Image）

---

## 一、图生图概述

### 什么是图生图？

图生图（img2img）是拿一张已有的图片作为基础，让 AI 在此之上进行修改、重绘或风格转换。

### 图生图能做什么？

| 功能 | 说明 | 示例 |
|---|---|---|
| **整体重绘** | 在原图基础上重新生成 | 把照片变成油画风格 |
| **风格迁移** | 保留构图，改变画风 | 真实照片 → 动漫/素描/水彩 |
| **局部重绘（Inpaint）** | 只修改指定区域 | 换衣服、去瑕疵、改背景 |
| **局部扩图（Outpaint）** | 扩展图片边界 | 把竖图扩成横图 |
| **图像放大（Upscale）** | 提升分辨率 | 512×512 → 2048×2048 |

### 显存需求

以上所有功能在 **RTX 4060 8GB** 上都能正常运行，无需额外硬件。

---

## 二、ComfyUI 图生图工作流搭建

### 方法一：使用模板（推荐新手）

1. 启动 ComfyUI，打开 http://127.0.0.1:8188
2. 进入**模板界面**
3. 搜索关键词 **`SDXL`** 或 **`img2img`** 或 **`inpaint`**
4. 选择合适的工作流模板加载

### 方法二：手动搭建基础图生图工作流

在现有文生图工作流基础上，做以下修改：

#### 需要的核心节点

| 节点 | 作用 | 在哪里找 |
|---|---|---|
| **Load Image** | 加载你的原始图片 | 右键 → Add Node → image → Load Image |
| **VAE Encode** | 将图片编码为 latent | 右键 → Add Node → latent → VAE Encode |
| **KSampler** | 采样器（控制去噪） | 已有，调整参数即可 |

#### 搭建步骤

```
1. 在空白处右键 → Add Node → image → Load Image
   → 点击 choose file 上传你的原始图片

2. 找到 Load Checkpoint 节点中的 VAE 输出
   → 连线到 VAE Encode 节点的 vae 输入

3. Load Image 的 IMAGE 输出
   → 连线到 VAE Encode 的 pixels 输入

4. VAE Encode 的 LATENT 输出
   → 替换原来的 Empty Latent Image，连到 KSampler 的 latent 输入

5. 在 CLIP Text Encode 中填写你想要的修改描述

6. 点击 Queue Prompt 生成
```

#### 节点连线示意

```
Load Checkpoint
  ├── MODEL  → KSampler.model
  ├── CLIP   → CLIP Text Encode.clip  → KSampler.positive / negative
  └── VAE    → VAE Encode.vae
                 ↑
Load Image → IMAGE → VAE Encode.pixels
                          │
                          ↓ LATENT
                       KSampler.latent
                          │
                          ↓ LATENT
                       VAE Decode → Save Image
```

---

## 三、图生图核心参数详解

### 🔑 最关键的参数：Denoise（去噪强度）

Denoise 决定了 AI 对原图的修改程度：

```
0.0 ── 完全不修改（输出 = 原图）
 │
0.1~0.3 ── 微调（改细节，如光影、色调）
 │
0.4~0.6 ── 中等修改（换风格、加元素、改变外观）
 │
0.7~0.9 ── 大幅重绘（几乎重新生成，只保留大致构图）
 │
1.0 ── 完全重新生成（等同于文生图）
```

### 各场景推荐参数

| 场景 | Denoise | 步数 | CFG |
|---|---|---|---|
| 微调细节 | 0.15~0.3 | 20~25 | 7~8 |
| 风格迁移 | 0.4~0.6 | 25~30 | 7 |
| 大幅修改 | 0.6~0.8 | 25~35 | 7~8 |
| 局部重绘 | 0.5~0.8 | 25~30 | 7 |

### 其他参数说明

| 参数 | 说明 | 推荐值 |
|---|---|---|
| **Steps（步数）** | 采样步数，越多越精细但越慢 | 20~30 |
| **CFG Scale** | 提示词引导强度，越高越遵循提示词 | 5~8（SDXL）/ 7~8（SD1.5） |
| **Sampler** | 采样算法 | DPM++ 2M Karras / Euler a |
| **分辨率** | SDXL 推荐 1024×1024 | 与原图一致或按比例 |

---

## 四、常见图生图场景实操

### 场景一：照片转动漫风格

```
模型：Juggernaut XL v9（或动漫风格模型）
Denoise：0.5~0.6

正面提示词：
anime style, anime illustration, 1girl, beautiful detailed face,
colorful, vibrant, studio ghibli style, high quality

负面提示词：
photo, realistic, 3d, blurry, low quality, worst quality
```

### 场景二：更换照片背景

```
模型：Juggernaut XL v9
Denoise：0.4~0.5

正面提示词：
(original subject description), standing on a beach at sunset,
golden sand, ocean waves, warm lighting, photorealistic

负面提示词：
worst quality, low quality, deformed
```

### 场景三：局部重绘（Inpaint）

需要额外节点和操作：

1. 在工作流中加入 **Set Latent Noise Mask** 节点
2. 使用 **MaskEditor**（双击 Load Image 节点可打开）绘制蒙版
3. 白色区域 = 需要重绘的部分，黑色区域 = 保留的部分

```
模型：Juggernaut XL v9
Denoise：0.6~0.8（局部重绘通常需要较高的去噪）

提示词：只描述你想要重绘区域的新内容
```

### 场景四：图像放大（Upscale）

```
方法一：直接生成高分辨率
→ 将 Empty Latent Image 的分辨率设为 1536×1536 或更高
→ 显存占用大，8GB 可能需要 --medvram

方法二：先低分辨率生成，再二次放大（推荐）
→ 使用 Upscale 模型（如 RealESRGAN x4）
→ 先生成 1024×1024，再放大到 2048×2048
→ 显存友好，质量更好
```

---

# 第二部分：LoRA 训练

---

## 五、LoRA 训练概述

### 什么是 LoRA？

LoRA（Low-Rank Adaptation）是一种**轻量级微调方法**，在不修改原模型的情况下，通过训练一个小的附加文件（通常 10~200MB），让 AI 学会新的概念。

### LoRA 的三种常见用途

| 类型 | 目标 | 所需素材 | 示例 |
|---|---|---|---|
| **人物 LoRA** | 让 AI 学会特定人物的长相 | 20~50 张该人物的照片 | 训练自己的数字分身 |
| **风格 LoRA** | 让 AI 学会特定画风 | 20~50 张该风格的作品 | 训练某种插画/油画风格 |
| **物体 LoRA** | 让 AI 学会特定物品/角色 | 20~50 张该物品的照片 | 训练某个产品/游戏角色 |

### LoRA vs 全量微调

| 对比项 | LoRA | 全量微调（Full Fine-tune） |
|---|---|---|
| 显存需求 | 6~12GB | 24GB+ |
| 训练时间 | 30 分钟 ~ 2 小时 | 数小时 ~ 数天 |
| 模型大小 | 10~200MB | 几 GB |
| 效果 | 非常好（适合特定概念） | 更强（适合整体风格调整） |
| 你的 RTX 4060 | ✅ 可以 | ❌ 显存不够 |

---

## 六、硬件能力评估（RTX 4060）

### 训练能力一览

| 训练类型 | 显存需求 | RTX 4060 8GB | 备注 |
|---|---|---|---|
| SD 1.5 LoRA | 6~8GB | ✅ **轻松搞定** | 最成熟，教程最多 |
| SDXL LoRA | 8~12GB | ⚠️ **勉强可以** | 需降低 batch size、用梯度检查点 |
| FLUX LoRA | 16GB+ | ❌ 不行 | |
| 全量微调 | 24GB+ | ❌ 不行 | |

### 推荐：从 SD 1.5 LoRA 开始

- SD 1.5 生态最成熟，训练工具最完善
- 训练速度快（30~60 分钟）
- 教程和社区支持最多
- 学会了再迁移到 SDXL 不难

---

## 七、训练工具选择与安装

### 推荐工具：Kohya_ss

Kohya_ss 是目前最主流的 LoRA 训练工具，提供图形界面，适合新手。

#### 安装步骤

```cmd
:: 1. 克隆仓库
cd D:\AI_Program\SD
git clone --depth 1 https://github.com/bmaltais/kohya_ss.git

:: 2. 运行安装脚本
cd kohya_ss
setup.bat
```

> ⏳ 安装过程需要下载依赖，约需 5~10 分钟。
> 安装过程中会提示选择选项，保持默认即可。

#### 启动 Kohya_ss

```cmd
cd D:\AI_Program\SD\kohya_ss
gui.bat
```

启动后自动打开浏览器界面：http://127.0.0.1:7860

### 其他工具（备选）

| 工具 | 特点 |
|---|---|
| **OneTrainer** | 界面更现代，支持多种训练方式 |
| **Everydream2** | 专注 SD1.5，轻量 |

---

## 八、LoRA 训练完整流程

### 流程总览

```
准备素材 → 裁剪整理 → 自动打标签 → 配置参数 → 开始训练 → 测试效果
```

### 第一步：准备训练素材

这是**最关键的一步骤**，素材质量直接决定 LoRA 效果。

#### 素材要求

| 项目 | 要求 |
|---|---|
| **数量** | 20~50 张（最少 15 张，最多不超过 100 张） |
| **分辨率** | 至少 512×512，越大越好 |
| **格式** | PNG 或 JPG |
| **内容** | 角度多样、背景多样、光线多样 |

#### 人物训练素材建议

```
✅ 好的素材：
- 多角度（正面、侧面、45度角）
- 多表情（微笑、严肃、惊讶）
- 多场景（室内、室外、不同光线）
- 高清、无遮挡

❌ 差的素材：
- 全是同一角度的自拍
- 有滤镜/美颜的照片
- 模糊、低分辨率
- 脸部被遮挡（口罩、墨镜）
```

#### 风格训练素材建议

```
✅ 好的素材：
- 同一风格的不同作品
- 主题多样（人物、风景、静物）
- 质量高的代表作

❌ 差的素材：
- 混合了多种风格
- 低质量作品
```

### 第二步：裁剪整理

将所有图片裁剪为**正方形**，推荐工具：

| 工具 | 说明 |
|---|---|
| **BRU (Batch Image Resizer)** | 批量裁剪，免费 |
| **Kohya_ss 内置裁剪** | 训练工具自带 |
| **Photoshop / Photopea** | 手动精裁 |

#### 目录结构

```
D:\AI_Program\SD\training\
  └── my_lora_v1\          ← 训练项目名
      ├── img\             ← 放训练图片
      │   ├── 001.jpg
      │   ├── 002.jpg
      │   ├── 003.jpg
      │   └── ...
      └── model\           ← 训练输出目录（自动创建）
```

> ⚠️ 目录路径中**不要包含中文或空格**！

### 第三步：自动打标签

每张图片需要一个 `.txt` 标签文件，描述图片内容。

#### 使用 Kohya_ss 自动打标签

1. 打开 Kohya_ss GUI
2. 进入 **「Utilities」→「Captioning」**
3. 选择 **「WD14 Captioning」**（自动识别图片内容）
4. 设置图片目录为你的训练图片目录
5. 点击 **「Caption」** 开始自动打标签

#### 标签格式

自动生成的标签示例：
```
1girl, solo, long hair, brown hair, brown eyes, smile, white dress, standing, outdoor, tree, sunlight
```

#### 手动调整（重要！）

自动标签生成后，需要手动检查和调整：

- **人物 LoRA**：给每张图的标签加上**触发词**，如 `ohwx person`（ohwx = "oh" + "wx"，一种常用的通用人物标记）
- 删除描述目标人物**独特特征**的标签（如 `brown eyes`、`long hair`），这样 LoRA 才能学到这些特征
- 保留场景、服装、光线等**非核心**标签

```
修改前：1girl, solo, long hair, brown hair, brown eyes, smile, white dress, outdoor
修改后：ohwx person, solo, smile, white dress, outdoor

（删除了 long hair, brown hair, brown eyes，让 LoRA 自己学这些特征）
```

### 第四步：配置训练参数

在 Kohya_ss GUI 的 **「LoRA」** 选项卡中配置。

#### 基本设置

| 参数 | 设置值 | 说明 |
|---|---|---|
| **Model** | SD1.5 基础模型路径 | 如 `models\sd-v1-5.safetensors` |
| **Image folder** | 训练图片目录 | `D:\AI_Program\SD\training\my_lora_v1\img` |
| **Output folder** | 输出目录 | `D:\AI_Program\SD\training\my_lora_v1\model` |
| **Output name** | LoRA 名称 | `my_lora_v1` |

#### RTX 4060 专用参数（详见第九节）

### 第五步：开始训练

点击 **「Start training」**，等待训练完成。

- 训练过程中可以在终端看到 loss 值的变化
- SD1.5 LoRA 训练约 **30~60 分钟**
- 训练完成后在输出目录找到 `.safetensors` 文件

### 第六步：使用训练好的 LoRA

```
1. 将 .safetensors 文件复制到：
   D:\AI_Program\SD\ComfyUI\models\loras\

2. 重启 ComfyUI

3. 在工作流中添加「Load LoRA」节点：
   → 右键 → Add Node → loaders → Load LoRA

4. 连线：
   Load Checkpoint → Load LoRA → KSampler

5. 在 Load LoRA 节点设置：
   - 选择你的 LoRA 文件
   - Strength: 0.6~0.8（太高会过拟合，太低没效果）

6. 在提示词中加入触发词：
   "ohwx person, ..."（使用训练时设置的触发词）
```

---

## 九、训练参数推荐（RTX 4060 专用）

### SD 1.5 LoRA 参数（推荐入门）

| 参数 | 推荐值 | 说明 |
|---|---|---|
| **Batch size** | 1 | 8GB 显存安全值 |
| **Resolution** | 512×512 | SD1.5 标准分辨率 |
| **Learning rate (UNet)** | 1e-4 | 基础学习率 |
| **Learning rate (TE)** | 5e-5 | 文本编码器学习率 |
| **LR Scheduler** | cosine | 余弦退火，效果好 |
| **Epochs** | 10~20 | 需要根据效果调整 |
| **Network Dim (Rank)** | 32 | LoRA 的维度，越大越能学习细节 |
| **Network Alpha** | 16 | 通常为 Dim 的一半 |
| **Optimizer** | AdamW8bit | 节省显存 |
| **Gradient checkpointing** | 开启 | 省显存 |
| **Mixed precision** | bf16 或 fp16 | 加速训练 |
| **Save every N epochs** | 2 | 每 2 个 epoch 保存一次，方便选最好的 |

### SDXL LoRA 参数（进阶）

| 参数 | 推荐值 | 说明 |
|---|---|---|
| **Batch size** | 1 | 必须 |
| **Resolution** | 1024×1024 | SDXL 标准分辨率 |
| **Learning rate (UNet)** | 5e-5 | 比SD1.5 低 |
| **Learning rate (TE)** | 1e-5 | |
| **Gradient checkpointing** | 开启 | **必须开启** |
| **Network Dim** | 16~32 | |
| **Network Alpha** | 8~16 | |

### 训练步数计算公式

```
总步数 = (图片数量 / batch_size) × epochs

示例：30 张图，batch_size=1，15 个 epoch
总步数 = 30 / 1 × 15 = 450 步
```

> 💡 一般 SD1.5 LoRA 训练 **2000~4000 步** 效果较好。根据图片数量反推 epochs。

---

## 十、LoRA 效果测试与调优

### 测试方法

训练完成后，会生成多个 checkpoint（如每 2 个 epoch 一个）。**逐个测试**，找到效果最好的那个：

```
1. 把所有 checkpoint 都放到 ComfyUI/models/loras/
2. 在 ComfyUI 中逐个加载测试
3. 使用相同的提示词，对比不同 epoch 的效果
```

### 效果判断标准

| 现象 | 原因 | 解决方案 |
|---|---|---|
| **不够像** | 训练不足 | 增加 epochs 或学习率 |
| **过拟合（像过头了，僵硬）** | 训练过度 | 减少 epochs，或使用较早的 epoch |
| **画面崩坏/奇怪纹理** | 学习率太高 | 降低学习率 |
| **LoRA 强度要调很高才有效** | 训练不足 | 增加 epochs |
| **LoRA 强度一高就崩** | 训练过度 | 使用较早的 epoch，或降低 Dim |
| **只学会了特定角度** | 素材角度不够多样 | 增加不同角度的素材 |

### 调优策略

```
第一次训练：用默认参数试一轮
  → 效果不够 → 加 epochs / 加素材
  → 过拟合 → 减少 epochs / 降学习率
  → 画质问题 → 降学习率

第二次训练：根据第一次的结果微调参数
  → 通常 2~3 轮就能找到最佳参数
```

---

## 十一、常见问题排查

### 训练相关

#### Q1：训练时报 `CUDA Out of Memory`

**解决方案**：
- 确认 batch_size = 1
- 开启 Gradient checkpointing
- 降低分辨率（SDXL 试试 768×768）
- 关闭其他占用显存的程序（包括 ComfyUI）

#### Q2：Loss 值不下降

**解决方案**：
- 检查标签是否正确
- 尝试提高学习率
- 检查图片质量（是否有损坏/模糊图片）

#### Q3：训练出来效果很差

**解决方案**：
- 优先检查**素材质量**（这是最常见的原因）
- 确认标签是否需要手动调整
- 尝试增加 Network Dim（32 → 64）
- 增加训练步数

### 使用相关

#### Q4：LoRA 加载后效果不明显

**解决方案**：
- 提高 LoRA Strength（0.6 → 0.8 → 1.0）
- 确认提示词中包含了触发词
- 确认 LoRA 是基于对应架构训练的（SD1.5 的 LoRA 不能用在 SDXL 上）

#### Q5：LoRA 强度高时画面崩坏

**解决方案**：
- 降低 Strength（1.0 → 0.7）
- 换一个较早的 epoch checkpoint
- 在负面提示词中添加 `overfit, artifact`

#### Q6：Kohya_ss 安装失败

**解决方案**：
- 确认 Python 版本为 3.10（Kohya_ss 对 3.12 兼容性较差）
- 使用管理员权限运行 setup.bat
- 检查网络（部分依赖需要从 GitHub 下载）

---

## 附录 A：SD 1.5 基础模型下载

训练 LoRA 需要一个 SD 1.5 基础模型：

| 模型 | 下载地址 |
|---|---|
| Stable Diffusion v1.5 | https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 |
| SD 1.5 修复版（推荐） | https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5-inpainting |

下载 `.safetensors` 文件即可。

## 附录 B：推荐学习资源

| 资源 | 链接 | 说明 |
|---|---|---|
| Kohya_ss Wiki | https://github.com/bmaltais/kohya_ss/wiki | 官方文档 |
| B站搜索「LoRA 训练教程」 | — | 大量中文视频教程 |
| CivitAI LoRA 教程 | https://civitai.com/articles | 社区教程 |
| LoRA 训练参数速查 | https://rentry.org/lora_train | 参数详解 |

---

> 📝 本指南持续更新中。训练 LoRA 是一个需要反复实践的过程，建议从 SD 1.5 人物 LoRA 开始尝试，积累经验后再挑战 SDXL。
