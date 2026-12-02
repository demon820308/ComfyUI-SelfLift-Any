"""SelfLiftH3AnY: SelfLiftH3Sampler wrapper that accepts any ComfyUI KSAMPLER (e.g. lcm, euler)."""

import importlib
import importlib.util
import os
import sys
import threading

import comfy.model_sampling
import comfy.samplers

_LOCK = threading.Lock()


def _find_selflift_dir():
    custom_nodes_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for entry in os.listdir(custom_nodes_dir):
        if entry.lower() == "comfyui-selflift":
            candidate = os.path.join(custom_nodes_dir, entry)
            if os.path.isfile(os.path.join(candidate, "nodes.py")):
                return candidate
    raise RuntimeError(
        "ComfyUI-SelfLift-Any requires `comfyui-SelfLift` to be installed in ComfyUI/custom_nodes."
    )


def _load_selflift_nodes():
    selflift_dir = _find_selflift_dir()
    target_file = os.path.normcase(os.path.join(selflift_dir, "nodes.py"))
    for mod in list(sys.modules.values()):
        mod_file = getattr(mod, "__file__", None)
        if mod_file and os.path.normcase(os.path.abspath(mod_file)) == target_file:
            return mod

    pkg_name = "_selflift_upstream"
    init_path = os.path.join(selflift_dir, "__init__.py")
    spec = importlib.util.spec_from_file_location(
        pkg_name, init_path, submodule_search_locations=[selflift_dir]
    )
    pkg = importlib.util.module_from_spec(spec)
    sys.modules[pkg_name] = pkg
    spec.loader.exec_module(pkg)
    return importlib.import_module(f"{pkg_name}.nodes")


_selflift_nodes = _load_selflift_nodes()


def _validate_any_sampler(model_sampling, sampler):
    if not isinstance(model_sampling, comfy.model_sampling.CONST):
        raise ValueError("SelfLiftH3AnY requires a rectified-flow model")
    if not isinstance(sampler, comfy.samplers.KSAMPLER):
        raise ValueError("SelfLiftH3AnY requires a valid ComfyUI KSAMPLER")


class SelfLiftH3AnY(_selflift_nodes.SelfLiftH3Sampler):
    """SelfLift Progressive Sampler (MiniMax H3) without the Euler-only restriction."""

    def sample(self, *args, **kwargs):
        with _LOCK:
            orig_validate = _selflift_nodes._validate_sampling
            _selflift_nodes._validate_sampling = _validate_any_sampler
            try:
                return super().sample(*args, **kwargs)
            finally:
                _selflift_nodes._validate_sampling = orig_validate


NODE_CLASS_MAPPINGS = {
    "SelfLiftH3AnY": SelfLiftH3AnY,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SelfLiftH3AnY": "SelfLift H3 Any Sampler",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
