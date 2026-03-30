from typing import List, Dict
from anthropic import Anthropic
from .prompts import PromptBuilder

class ContentResult:
    def __init__(self, raw_output: str):
        self.raw_output = raw_output
        self.caption = raw_output
        self.visual_prompt = ""
        self.video_direction = ""

class ContentMachine:
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-20250514"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.prompt_builder = PromptBuilder()
    
    def generate(self, problem: str, character: str = "honest", platform: str = "instagram"):
        prompt = self.prompt_builder.build(problem, character, platform)
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        return ContentResult(message.content[0].text)
