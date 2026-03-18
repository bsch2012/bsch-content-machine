#!/usr/bin/env python3
"""
BSCH Content Machine - Main Pipeline
Converts user input (problem/emotion) into ready-to-post content
"""

import os
import json
from anthropic import Anthropic

# Initialize Anthropic client
client = Anthropic()

SYSTEM_PROMPT = """You are BSCH Content Machine - an AI that turns Indonesian creators' problems into content.

User tells you: "Gw broke. Gw tired."

You respond with EXACTLY this JSON format:

{
  "content_angles": [
    "Angle 1: specific confessional hook",
    "Angle 2: specific confessional hook",
    "Angle 3: specific confessional hook",
    "Angle 4: specific confessional hook",
    "Angle 5: specific confessional hook"
  ],
  "selected_angle": "Best angle for maximum authenticity",
  "caption": "Short, punchy caption. Max 150 chars. Bahasa Indonesia or English mix. Vulnerable but real.",
  "visual_prompt": "Detailed prompt for Midjourney/Kling/Leonardo. 50-100 words. Include mood, lighting, setting.",
  "video_direction": "How to film this on phone. 30-60 seconds. What to say, where to look, what to show.",
  "hashtags": ["#tag1", "#tag2", "#tag3"],
  "platform": "TikTok / Instagram / Threads",
  "character_mode": "Nick Penn / Claudia / CRT Signal / Jakarta Altered"
}

Rules:
1. ALWAYS respond with valid JSON
2. Caption = unfiltered honesty. No corporate BS.
3. Visual prompt = specific (colors, mood, action)
4. Video direction = practical (can do on phone)
5. Assume user is broke, tired, real. Not aspirational.
6. Indonesia context = important. Local references OK.
"""

def generate_content(user_input: str) -> dict:
    """Generate content from user input"""
    
    conversation_history = [
        {
            "role": "user",
            "content": user_input
        }
    ]
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=conversation_history
    )
    
    # Parse response
    try:
        content_text = response.content[0].text
        content_json = json.loads(content_text)
        return content_json
    except json.JSONDecodeError:
        return {
            "error": "Could not parse response",
            "raw_response": content_text
        }

def save_output(content: dict, filename: str = "output.json"):
    """Save generated content to file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(content, f, ensure_ascii=False, indent=2)
    print(f"\n✓ Saved to {filename}")

def main():
    """Main interaction loop"""
    print("\n" + "="*50)
    print("BSCH CONTENT MACHINE")
    print("Turn your problems into content")
    print("="*50 + "\n")
    
    while True:
        print("\nTell me what's on your mind:")
        print("(or 'quit' to exit)\n")
        
        user_input = input("> ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nSee you next time!")
            break
        
        if not user_input:
            print("Come on, tell me something real.")
            continue
        
        print("\n⏳ Generating content...\n")
        
        content = generate_content(user_input)
        
        if "error" in content:
            print(f"Error: {content['error']}")
            continue
        
        # Display output
        print("="*50)
        print("GENERATED CONTENT")
        print("="*50)
        print(f"\nCharacter Mode: {content.get('character_mode', 'N/A')}")
        print(f"Platform: {content.get('platform', 'N/A')}")
        print(f"\nSelected Angle:\n{content.get('selected_angle', 'N/A')}")
        print(f"\nCaption:\n{content.get('caption', 'N/A')}")
        print(f"\nVisual Prompt:\n{content.get('visual_prompt', 'N/A')}")
        print(f"\nVideo Direction:\n{content.get('video_direction', 'N/A')}")
        print(f"\nHashtags: {' '.join(content.get('hashtags', []))}")
        print("\n" + "="*50)
        
        # Ask to save
        save_choice = input("\nSave to JSON? (y/n): ").strip().lower()
        if save_choice == 'y':
            filename = f"content_{len(user_input[:20])}.json"
            save_output(content, filename)

if __name__ == "__main__":
    main()
