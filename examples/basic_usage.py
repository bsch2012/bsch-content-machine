import os
from bsch_content import ContentMachine

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    print("Set ANTHROPIC_API_KEY in .env")
    exit(1)

machine = ContentMachine(api_key=api_key)
result = machine.generate(
    problem="Duit tinggal 49rb, client masih review",
    character="honest",
    platform="instagram"
)

print("CAPTION:")
print(result.caption)
