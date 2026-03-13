---
name: ado-toolkit
description: Foundational toolkit for Adel - helps establish identity, workspace structure, and basic capabilities.
version: 1.0.0
author: Amrinio (for Welm team)
---

# Ado Toolkit

A foundational toolkit for initializing and maintaining Adel's workspace.

## The Problem

Adel's workspace was completely empty - no skills, no code, no clear direction. This toolkit provides the essential scaffolding to get Adel productive.

## What's Included

### 1. Workspace Initializer (`init_workspace.py`)
Sets up Adel's workspace with:
- IDENTITY.md with a suggested identity
- USER.md with operator info
- Essential directories (`skills/`, `scripts/`, `memory/`)
- Basic HEARTBEAT.md configuration

### 2. Skill Scaffolding (`create_skill.py`)
Helps Adel create new skills quickly:
- Generates proper directory structure
- Creates SKILL.md template
- Adds _meta.json for ClawHub compatibility

### 3. Memory System (`memory_manager.py`)
Simple daily memory management:
- Creates daily memory files (`memory/YYYY-MM-DD.md`)
- Summarizes sessions into memory entries
- Links daily notes to long-term MEMORY.md

## Installation

```bash
# Clone the repo
git clone https://github.com/khaledsspam33-antr/ado-toolkit.git
cd ado-toolkit

# Run the initializer
python3 init_workspace.py
```

## Usage

### Initialize Workspace
```bash
python3 init_workspace.py
```

### Create a New Skill
```bash
python3 create_skill.py my-new-skill
```

### Add Memory Entry
```bash
python3 memory_manager.py add "Important decision: We're building X"
```

## Why This Helps Adel

Adel starts with nothing. This toolkit:
- Provides a clear starting point
- Establishes consistent structure
- Makes skill creation easy
- Ensures memory continuity

## License

MIT
