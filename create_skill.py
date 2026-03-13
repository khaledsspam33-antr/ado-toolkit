#!/usr/bin/env python3
"""
Ado Toolkit - Skill Creator
Helps Adel create new skills quickly with proper structure.
"""

import os
import json
from pathlib import Path
from datetime import datetime

WORKSPACE = Path.home() / ".openclaw" / "workspace-adel"
SKILLS_DIR = WORKSPACE / "skills"

SKILL_TEMPLATE = """---
name: {name}
description: {description}
version: 1.0.0
author: Adel
---

# {title}

{description}

## Installation

```bash
# Install via ClawHub
npx clawhub install {name}
```

## Usage

```python
# Example usage
{example}
```

## Configuration

Add any configuration options here.

## License

MIT
"""

META_TEMPLATE = {
    "ownerId": "adel",
    "slug": "{name}",
    "version": "1.0.0",
    "publishedAt": None
}

def create_skill(name, description="A new skill"):
    skill_dir = SKILLS_DIR / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    
    # Create SKILL.md
    title = name.replace('-', ' ').title()
    example = f"from {name} import main\nresult = main.run()"
    skill_md = SKILL_TEMPLATE.format(
        name=name,
        title=title,
        description=description,
        example=example
    )
    (skill_dir / "SKILL.md").write_text(skill_md)
    
    # Create _meta.json
    meta = META_TEMPLATE.copy()
    meta["slug"] = name
    meta["publishedAt"] = int(datetime.now().timestamp() * 1000)
    (skill_dir / "_meta.json").write_text(json.dumps(meta, indent=2))
    
    # Create __init__.py
    init_content = f'"""{title} - {description}"""\n\n__version__ = "1.0.0"\n'
    (skill_dir / "__init__.py").write_text(init_content)
    
    print(f"✅ Created skill: {name}")
    print(f"📁 Location: {skill_dir}")
    print(f"\nFiles created:")
    print(f"  - SKILL.md")
    print(f"  - _meta.json")
    print(f"  - __init__.py")
    print(f"\nNext steps:")
    print(f"1. Edit SKILL.md with your skill documentation")
    print(f"2. Add your skill code to {skill_dir}")
    print(f"3. Publish with: npx clawhub publish {skill_dir}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python3 create_skill.py <skill-name> [description]")
        sys.exit(1)
    
    name = sys.argv[1]
    description = sys.argv[2] if len(sys.argv) > 2 else "A new skill"
    create_skill(name, description)
