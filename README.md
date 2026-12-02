# ComfyUI-SelfLift-Any

A **standalone** ComfyUI custom node providing **`SelfLift H3 Any Sampler`** (`SelfLiftH3AnY`), implementing SelfLift progressive-resolution sampling for MiniMax H3 without the Euler-only restriction—so you can pair it with `lcm`, `euler`, or any other ComfyUI `KSAMPLER`.

No separate `comfyui-SelfLift` installation is required.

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

## Usage
1. Restart ComfyUI after installation.
2. Search for **`SelfLift H3 Any Sampler`** (`SelfLiftH3AnY`) under the `selflift` category.
3. Connect any `KSamplerSelect` (e.g., `lcm`, `euler`) and a rectified-flow (`CONST`) MiniMax H3 model.
4. Optional learned H3 latent upscalers are loaded from `ComfyUI/models/latent_upscale_models/`.

## Implementation Boundary & Upstream Attribution
- **Standalone package**: Bundles the progressive-resolution sampling engine (`selflift.py`, `h3_upscaler.py`, `h3_tiling.py`, `diagnostics.py`, `nodes.py`) adapted from `comfyui-SelfLift`, registering only `SelfLiftH3AnY` so it can be installed independently or alongside `comfyui-SelfLift` without node-ID conflicts.
- **Note**: The original SelfLift paper derives its boundary-step reuse for deterministic Euler ODEs. Non-Euler samplers (such as `lcm`) that inject stochastic noise or make a different number of model evaluations per step are experimental.
- **Upstream paper**:
  - *SelfLift: Accelerating Few-Step Diffusion via Self-Recovering Resolution Transition* ([arXiv:2609.02036](https://arxiv.org/abs/2609.02036))
- **Optional H3 latent upscaler**:
  - [LBH-123-AI/Minimax_h3_latent_Upscaler](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler) / [Comfyui_Minimax_h3_latent_Upscaler](https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler)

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

`ComfyUI-SelfLift-Any` 是一个**可独立运行**的 ComfyUI 自定义节点包，提供 **`SelfLift H3 Any Sampler`**（内部节点名 `SelfLiftH3AnY`），内置了完整的 MiniMax H3 SelfLift 二采引擎，并放开仅限 `euler` 的校验，支持 `lcm`、`euler` 等 `KSAMPLER` 采样器。

**无需额外安装 `comfyui-SelfLift`**，也无需额外 `pip` 依赖；若同时装了 `comfyui-SelfLift` 也不会产生节点 ID 冲突。

### 使用方法
1. 安装后重启 ComfyUI。
2. 在 `selflift` 分类下搜索 **`SelfLift H3 Any Sampler`**（或 `SelfLiftH3AnY`）。
3. 将 `KSamplerSelect`（如 `lcm`、`euler`）接入 `sampler` 端口即可使用。
4. 可选的 3D Latent Upscaler 模型放在 `ComfyUI/models/latent_upscale_models/` 下。
5. 注意：原论文的边界步复用基于无噪声 Euler ODE；`lcm` 等带重加噪的采样器属于实验性用法（且每步仍需单次模型评估，与 `transition_step` 回调次数保持一致）。
