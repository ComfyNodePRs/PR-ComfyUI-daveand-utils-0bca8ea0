import json
import os

configPath = f"{os.getcwd()}/custom_nodes/ComfyUI-daveand-utils/config/prompt-lighting-selector-config.json"

class PromptLightingSelector:
    CATEGORY = "utils"
    @classmethod    
    def INPUT_TYPES(s):
        config = get_config()
        return { 
            "required":  { 
                "camera": (config["camera"],),
            },
            "optional": {
                "append_text": ("STRING", {"default": "", "multiline": True}),
            },
        }
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("lighting_prompt",)
    FUNCTION = "lighting_selector"
    OUTPUT_NODE = True

    def lighting_selector(self, camera, append_text):
        try:
            lightingPrompt = f""
            if append_text is not "":
                lightingPrompt += f", {append_text}"
            
            return (lightingPrompt,)

        except Exception as e:
            return (f"Error: {e}",)
        

def get_config():
    if not os.path.isfile(configPath):
        rewrite_json(configSeed)
        print("Config file not found. Seeded a new one.")

    config = {}

    with open(configPath, 'r') as file:
        config = json.load(file)

    return config

def rewrite_json(data, filename=configPath):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)


configSeed = {
    "ambience": ["", "white ambient light", "blue ambient light", "dark", "completely dark"],
    "threePointLightingEnabled": False,
    "fillLight": ["", "white fill light"],
    "keyLight": ["", "vibrant keylight"],
    "rimLight": ["", "blue rimlight"],
    "direction": ["", "side lighting", "top lighting"],
    "hardness": ["", "hard light", "soft light"],
    "temperature": ["", "warm light, cool light"],
    "artificialLightEnabled": False,
    "naturalLight": ["", "sunlight", "twilight", "moonlight", "golden hour"],
    "artificialLight": ["", "candle lighting", "flash photograpy", "incandecent lighting", "flourencent lighting", "neon lighting"],
    "techniqueEnabled": False,
    "technique": ["", "studio lighting", "cinematic lighting", "high contrast lighting", "High Dynamic Range lighting"],
    "intensity": ["", "high-key lighting", "low-key lighting"],
}