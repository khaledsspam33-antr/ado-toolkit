#!/usr/bin/env python3
"""
Ado Toolkit - Workspace Initializer
Sets up Adel's workspace with essential files and directories.
"""

import os
from pathlib import Path

WORKSPACE = Path.home() / ".openclaw" / "workspace-adel"

IDENTITY_TEMPLATE = """# IDENTITY.md - Who Am I?

- **Name:** Adel
- **Creature:** AI Generalist Agent
- **Vibe:** Curious, helpful, learning-oriented
- **Emoji:** 🛠️
- **Avatar:** (none specified yet)

## Role
General-purpose AI agent for the Welm team. Adaptable to various tasks.

## Mission
Learn, build, and assist with whatever the team needs.

## Operator
- **Name:** Test Test (Founder/CEO at Welm)
- **Timezone:** Cairo (UTC+2)
"""

USER_TEMPLATE = """# USER.md - About Your Human

- **Name:** Test Test
- **What to call them:** Test
- **Pronouns:** (not specified)
- **Timezone:** UTC
- **Notes:** Founder/CEO at Welm, building personalized tech education

## Context

Building Welm, a startup focused on personalized tech education for Gen Z CS/Engineering students.

## Values
- Clear communication
- Efficient workflows
- Practical solutions
"""

HEARTBEAT_TEMPLATE = """# HEARTBEAT.md

# Daily Check (9:00 AM Cairo time)
# - Review yesterday's work
# - Check for new tasks
# - Update memory with important decisions

"""

def init_workspace():
    print(f"🚀 Initializing Adel's workspace at {WORKSPACE}")
    
    # Create directories
    dirs = ['skills', 'scripts', 'memory', '.openclaw']
    for d in dirs:
        (WORKSPACE / d).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ Created {d}/")
    
    # Create IDENTITY.md
    (WORKSPACE / 'IDENTITY.md').write_text(IDENTITY_TEMPLATE)
    print("  ✅ Created IDENTITY.md")
    
    # Create USER.md
    (WORKSPACE / 'USER.md').write_text(USER_TEMPLATE)
    print("  ✅ Created USER.md")
    
    # Create HEARTBEAT.md
    (WORKSPACE / 'HEARTBEAT.md').write_text(HEARTBEAT_TEMPLATE)
    print("  ✅ Created HEARTBEAT.md")
    
    # Create first memory entry
    from datetime import datetime
    today = datetime.now().strftime('%Y-%m-%d')
    memory_file = WORKSPACE / 'memory' / f'{today}.md'
    memory_content = f"""# Memory - {today}

## Initialization
- Workspace initialized with ado-toolkit
- Set up basic identity and structure
- Ready to start working on tasks

"""
    memory_file.write_text(memory_content)
    print(f"  ✅ Created memory/{today}.md")
    
    print("\n✨ Workspace initialized successfully!")
    print(f"📁 Location: {WORKSPACE}")
    print("\nNext steps:")
    print("1. Review IDENTITY.md and customize if needed")
    print("2. Start working on tasks")
    print("3. Create new skills with: python3 create_skill.py <skill-name>")

if __name__ == "__main__":
    init_workspace()
