#!/usr/bin/env python3
"""
Ado Toolkit - Memory Manager
Helps Adel maintain memory continuity through daily notes and summaries.
"""

import os
from pathlib import Path
from datetime import datetime

WORKSPACE = Path.home() / ".openclaw" / "workspace-adel"
MEMORY_DIR = WORKSPACE / "memory"
MEMORY_FILE = WORKSPACE / "MEMORY.md"

def add_memory_entry(entry, category="General"):
    """Add an entry to today's memory file."""
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime('%Y-%m-%d')
    memory_file = MEMORY_DIR / f"{today}.md"
    
    # Read existing content or create new
    if memory_file.exists():
        content = memory_file.read_text()
    else:
        content = f"# Memory - {today}\n\n"
    
    # Add entry
    timestamp = datetime.now().strftime('%H:%M')
    entry_text = f"## [{timestamp}] {category}\n{entry}\n\n"
    content += entry_text
    
    memory_file.write_text(content)
    print(f"✅ Added to memory/{today}.md")
    return memory_file

def list_recent_memories(days=7):
    """List recent memory files."""
    if not MEMORY_DIR.exists():
        print("No memory directory found.")
        return []
    
    files = sorted(MEMORY_DIR.glob("*.md"), reverse=True)[:days]
    return files

def summarize_memories(days=7):
    """Create a summary of recent memories."""
    files = list_recent_memories(days)
    if not files:
        print("No memories to summarize.")
        return
    
    summary = f"# Memory Summary ({datetime.now().strftime('%Y-%m-%d')})\n\n"
    summary += f"## Last {days} Days\n\n"
    
    for f in files:
        date = f.stem
        summary += f"### {date}\n"
        # Add first few lines
        lines = f.read_text().split('\n')[:5]
        for line in lines:
            if line.startswith('##'):
                summary += f"- {line.replace('## ', '')}\n"
        summary += "\n"
    
    MEMORY_FILE.write_text(summary)
    print(f"✅ Updated MEMORY.md with {days}-day summary")

def update_long_term_memory():
    """Extract important items to long-term MEMORY.md."""
    if not MEMORY_DIR.exists():
        print("No memory directory found.")
        return
    
    # Get all memory files
    files = sorted(MEMORY_DIR.glob("*.md"))
    
    # Extract important patterns (lines starting with ##)
    important_items = []
    for f in files:
        for line in f.read_text().split('\n'):
            if line.startswith('## '):
                important_items.append(line.replace('## ', ''))
    
    # Create/update MEMORY.md
    content = f"# MEMORY.md - Long-Term Memory\n\n"
    content += f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    content += "## Key Decisions & Events\n\n"
    for item in important_items[-20:]:  # Keep last 20 items
        content += f"- {item}\n"
    
    MEMORY_FILE.write_text(content)
    print(f"✅ Updated long-term MEMORY.md")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python3 memory_manager.py add <entry>")
        print("  python3 memory_manager.py list [days]")
        print("  python3 memory_manager.py summarize [days]")
        print("  python3 memory_manager.py update-ltm")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python3 memory_manager.py add <entry>")
            sys.exit(1)
        entry = " ".join(sys.argv[2:])
        add_memory_entry(entry)
    elif command == "list":
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 7
        files = list_recent_memories(days)
        for f in files:
            print(f"📄 {f.name}")
    elif command == "summarize":
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 7
        summarize_memories(days)
    elif command == "update-ltm":
        update_long_term_memory()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
