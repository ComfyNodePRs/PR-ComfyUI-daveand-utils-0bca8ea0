from .py.model_config_selector import ModelConfigSelector
from .py.prompt_camera_selector import PromptCameraSelector
from .py.prompt_lighting_selector import PromptLightingSelector

NODE_CLASS_MAPPINGS = {
    "ModelConfigSelector" : ModelConfigSelector,
    "PromptCameraSelector" : PromptCameraSelector,
    "PromptLightingSelector" : PromptLightingSelector,
}
