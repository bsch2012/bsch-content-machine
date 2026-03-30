class PromptBuilder:
    def __init__(self):
        self.base_system = """You are a content generation assistant for Southeast Asian creators."""
    
    def build(self, problem: str, character: str, platform: str) -> str:
        return f"Generate content for: {problem}"
    
    def _get_character_prompt(self, character: str) -> str:
        voices = {"honest": "Direct tone", "motivational": "Inspiring tone"}
        return voices.get(character, voices["honest"])
    
    def _get_platform_prompt(self, platform: str) -> str:
        platforms = {"instagram": "IG format", "tiktok": "TikTok format"}
        return platforms.get(platform, platforms["instagram"])
