# BSCH Content Machine

Open-source AI content generation framework for Southeast Asian creators.

Turn problems into content. Automatically.

## Quick Start
```bash
pip install -r requirements.txt
cp .env.example .env
```
```python
from bsch_content import ContentMachine

machine = ContentMachine(api_key="your-key")
result = machine.generate(problem="Duit tinggal 49rb", character="honest", platform="instagram")
print(result.caption)
```

## Character Voices

- Honest: Direct, vulnerable
- Motivational: Solution-focused
- Sarcastic: Roasting trends
- Poetic: Short, visual

## Built for SEA

- Bahasa Indonesia native
- Platform optimized

## License

MIT

BSCH.VAULT | Jakarta, Indonesia
