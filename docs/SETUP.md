# Setup Guide

## Installation
```bash
git clone https://github.com/bsch2012/bsch-content-machine.git
cd bsch-content-machine
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add ANTHROPIC_API_KEY
```

## Verify
```bash
python -c "from bsch_content import ContentMachine; print('Ready!')"
```
