# Usage Guide
```python
from bsch_content import ContentMachine

machine = ContentMachine(api_key="your-key")
result = machine.generate(
    problem="Duit tinggal 49rb",
    character="honest",
    platform="instagram"
)
print(result.caption)
```
