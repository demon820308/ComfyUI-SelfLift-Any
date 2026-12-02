# ComfyUI-SelfLift-Any

A lightweight companion node for `comfyui-SelfLift` that provides **`SelfLift H3 Any Sampler`** (`SelfLiftH3AnY`), relaxing the Euler-only sampler check so you can pair `SelfLiftH3Sampler` with other ComfyUI `KSAMPLER`s such as `lcm` or `euler` in MiniMax H3 two-pass workflows.

## Installation

### Option 1: Comfy Registry / ComfyUI-Manager
```bash
comfy node install comfyui-selflift-any
```
Or search for **`ComfyUI SelfLift Any Sampler`** in ComfyUI-Manager.

### Option 2: Git Clone
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/demon820308/ComfyUI-SelfLift-Any.git
```

> **Prerequisite**: Requires `comfyui-SelfLift` to be installed in `ComfyUI/custom_nodes`.

## Usage
1. Restart ComfyUI after installation.
2. Search for **`SelfLift H3 Any Sampler`** (`SelfLiftH3AnY`) under the `selflift` category.
3. Connect any `KSamplerSelect` (e.g., `lcm`, `euler`) and `CONST` / rectified-flow MiniMax H3 model.

## Implementation Boundary & Upstream Attribution
- **Implementation boundary**: This repository does not duplicate or fork `comfyui-SelfLift`'s progressive sampling engine; it dynamically imports the installed `comfyui-SelfLift` plugin and wraps `SelfLiftH3Sampler` to allow any valid `comfy.samplers.KSAMPLER` on `CONST` models.
- **Note**: The original SelfLift paper derives its boundary-step reuse for deterministic Euler ODEs. Non-Euler samplers (such as `lcm`) that inject stochastic noise or make a different number of model evaluations per step are experimental.
- **Upstream paper**:
  - *SelfLift: Accelerating Few-Step Diffusion via Self-Recovering Resolution Transition* ([arXiv:2609.02036](https://arxiv.org/abs/2609.02036))

```bibtex
@article{wen2026selflift,
  title={SelfLift: Accelerating Few-Step Diffusion via Self-Recovering Resolution Transition},
  author={Wen, Tingyan et al.},
  journal={arXiv:2609.02036},
  year={2026}
}
```

---

# 中文说明

`ComfyUI-SelfLift-Any` 是 `comfyui-SelfLift` 的轻量配套节点，提供 **`SelfLift H3 Any Sampler`**（内部节点名 `SelfLiftH3AnY`），在不修改原 `comfyui-SelfLift` 插件源码的前提下，放开仅限 `euler` 的校验，允许在 MiniMax H3 二采工作流中搭配 `lcm`、`euler` 等 `KSAMPLER` 采样器。

### 前置依赖
- 需已安装 `comfyui-SelfLift`（位于 `ComfyUI/custom_nodes/`）。
- 仅依赖 ComfyUI 内置模块，无需额外 `pip` 包。

### 使用方法
1. 安装后重启 ComfyUI。
2. 在 `selflift` 分类下搜索 **`SelfLift H3 Any Sampler`**（或 `SelfLiftH3AnY`）。
3. 将 `KSamplerSelect`（如 `lcm`、`euler`）接入 `sampler` 端口即可使用。
4. 注意：原论文的边界步复用基于无噪声 Euler ODE；`lcm` 等带重加噪的采样器属于实验性用法（且每步仍需单次模型评估，与 `transition_step` 回调次数保持一致）。
