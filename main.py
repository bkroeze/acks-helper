#!/usr/bin/env python3
"""ACKS Helper - CLI entry point for Adventurer Conqueror King System II character management."""

import json
import os
import re
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Dict, Optional

import click
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.lexers import SimpleLexer
from prompt_toolkit.styles import Style
from rich.console import Console
from rich.markdown import Markdown

# Add project root to path to enable 'src.' package imports
sys.path.insert(0, str(Path(__file__).parent))

# Import using the package path so relative imports work
from src.charclasses.fighter import Fighter
from src.charclasses.explorer import Explorer

# Character storage
characters: Dict[str, object] = {}
CHARACTERS_DIR = Path(__file__).parent / "characters"

# Available character classes
CHARACTER_CLASSES = {
    "fighter": Fighter,
    "explorer": Explorer,
}

# Rich console for output
console = Console()


class ACKSCompleter(Completer):
    """Custom completer for ACKS commands."""

    def __init__(self):
        self.commands = [
            "create",
            "show",
            "load",
            "save",
            "list",
            "help",
            "exit",
            "quit",
            "q",
        ]
        self.show_subcommands = ["json"]

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor
        words = text.split()

        if not words:
            # Show all commands at start
            for cmd in self.commands:
                yield Completion(cmd, start_position=0)
            return

        if len(words) == 1:
            # Complete command
            for cmd in self.commands:
                if cmd.startswith(words[0].lower()):
                    yield Completion(cmd, start_position=-len(words[0]))
            return

        # Handle command-specific completions
        cmd = words[0].lower()

        if cmd == "create":
            if len(words) == 2:
                # Complete class names
                for cls in CHARACTER_CLASSES.keys():
                    if cls.startswith(words[1].lower()):
                        yield Completion(cls, start_position=-len(words[1]))
            # Don't complete name (user types freely)
            return

        elif cmd == "show":
            if len(words) == 2:
                # Complete "json"
                for sub in self.show_subcommands:
                    if sub.startswith(words[1].lower()):
                        yield Completion(sub, start_position=-len(words[1]))
            elif len(words) == 3 and words[1].lower() == "json":
                # Complete character names from memory
                for name in characters.keys():
                    if name.lower().startswith(words[2].lower()):
                        yield Completion(name, start_position=-len(words[2]))
            return

        elif cmd == "load":
            if len(words) == 2:
                # Complete filenames from characters directory
                files = get_character_files()
                for filename in files:
                    if filename.lower().startswith(words[1].lower()):
                        yield Completion(filename, start_position=-len(words[1]))
            return

        elif cmd == "save":
            if len(words) == 2:
                # Complete character names from memory
                for name in characters.keys():
                    if name.lower().startswith(words[1].lower()):
                        yield Completion(name, start_position=-len(words[1]))
            return


def get_character_files():
    """Get list of character files from characters directory."""
    if not CHARACTERS_DIR.exists():
        return []
    files = []
    for f in CHARACTERS_DIR.iterdir():
        if f.is_file() and f.suffix == ".json":
            files.append(f.stem)  # Return filename without extension
    return sorted(files)


def sanitize_filename(name: str) -> str:
    """Sanitize character name for use as filename."""
    # Remove or replace unsafe characters
    sanitized = re.sub(r'[<>:"/\\|?*]', "_", name)
    sanitized = sanitized.strip()
    if not sanitized:
        sanitized = "unnamed"
    return sanitized


def character_to_dict(character):
    """Convert character object to dictionary for JSON serialization."""
    result = {
        "class": character.__class__.__name__,
        "level": getattr(character, "level", 1),
        "stats": asdict(character.stats) if hasattr(character, "stats") else {},
        "template": character.template if hasattr(character, "template") else {},
        "attack_throw": getattr(character, "attack_throw", []),
        "powers": getattr(character, "powers", []),
        "proficiencies": getattr(character, "proficiencies", []),
        "title": getattr(character, "title", ""),
        "xp": getattr(character, "xp", 0),
        "hit_dice": getattr(character, "hit_dice", ""),
    }
    return result


def format_character_markdown(character, name: str) -> str:
    """Format character as markdown for display."""
    lines = []

    # Header
    lines.append(f"# {name}")
    lines.append(
        f"**{character.__class__.__name__}** | Level {character.level} | {character.title}"
    )
    # XP
    lines.append(f"**XP:** {character.xp:,}")

    lines.append("")

    # Stats
    lines.append("## Statistics")
    stats = character.stats
    lines.append(f"- **STR:** {stats.STR}")
    lines.append(f"- **INT:** {stats.INT}")
    lines.append(f"- **WIL:** {stats.WIL}")
    lines.append(f"- **DEX:** {stats.DEX}")
    lines.append(f"- **CON:** {stats.CON}")
    lines.append(f"- **CHA:** {stats.CHA}")
    lines.append("")

    # Template info
    template = character.template
    lines.append("## Background")
    lines.append(f"**Template:** {template.get('TEMPLATE', 'Unknown')}")
    lines.append("")

    # Proficiencies
    profs = character.proficiencies
    if profs:
        lines.append("**Proficiencies:**")
        for prof in profs:
            lines.append(f"- {prof}")
        lines.append("")

    # Powers
    lines.append("## Powers")
    for power in character.powers:
        lines.append(f"- {power}")
    lines.append("")

    # Combat
    lines.append("## Combat")
    lines.append(f"- **HP:** {character.hp}")

    attack_value = character.attack_throw
    lines.append(f"- **Attack Throw:** {attack_value}+ (AC 0)")
    lines.append("")

    # Equipment
    equipment = character.equipment
    if equipment:
        lines.append("## Equipment")
        for item in equipment:
            lines.append(f"- {item}")
        lines.append("")

    return "\n".join(lines)


def ensure_characters_dir():
    """Create characters directory if it doesn't exist."""
    if not CHARACTERS_DIR.exists():
        CHARACTERS_DIR.mkdir(parents=True)
        console.print(f"[green]Created characters directory: {CHARACTERS_DIR}[/green]")


def handle_create(args: list[str]):
    """Handle the create command."""
    if len(args) < 2:
        console.print("[red]Usage: create <classname> <name>[/red]")
        console.print("Available classes: fighter, explorer")
        return

    class_name = args[0].lower()
    char_name = args[1]

    if class_name not in CHARACTER_CLASSES:
        console.print(f"[red]Unknown class: {class_name}[/red]")
        console.print(f"Available classes: {', '.join(CHARACTER_CLASSES.keys())}")
        return

    if char_name in characters:
        console.print(
            f"[yellow]Warning: {char_name} already exists in memory. Overwriting.[/yellow]"
        )

    # Create character
    char_class = CHARACTER_CLASSES[class_name]
    character = char_class(stats=None, template_roll=0, level=1)

    # Store in memory
    characters[char_name] = character

    # Display with markdown
    md_text = format_character_markdown(character, char_name)
    console.print(Markdown(md_text))
    console.print(f"\n[green]Created {class_name} named '{char_name}'[/green]")


def handle_show(args: list[str]):
    """Handle the show command."""
    if len(args) < 2:
        console.print("[red]Usage: show json <name>[/red]")
        return

    if args[0].lower() != "json":
        console.print("[red]Only 'show json' is supported[/red]")
        return

    char_name = args[1]

    if char_name not in characters:
        console.print(f"[red]Character '{char_name}' not found in memory[/red]")
        console.print(
            "Use 'list' to see available characters or 'load' to load from file."
        )
        return

    character = characters[char_name]
    char_dict = character_to_dict(character)
    char_dict["name"] = char_name

    json_str = json.dumps(char_dict, indent=2)
    console.print(json_str)


def handle_load(args: list[str]):
    """Handle the load command."""
    ensure_characters_dir()

    if not args:
        # List available files
        files = get_character_files()
        if not files:
            console.print(
                "[yellow]No character files found in characters/ directory[/yellow]"
            )
            return

        console.print("[bold]Available character files:[/bold]")
        for f in files:
            console.print(f"  - {f}")
        console.print("\nUse 'load <filename>' to load a specific character.")
        return

    filename = args[0]
    if not filename.endswith(".json"):
        filename += ".json"

    filepath = CHARACTERS_DIR / filename

    if not filepath.exists():
        console.print(f"[red]File not found: {filepath}[/red]")
        return

    try:
        with open(filepath, "r") as f:
            data = json.load(f)

        char_name = data.get("name", filepath.stem)

        # Create character from data
        class_name = data.get("class", "").lower()
        if class_name not in CHARACTER_CLASSES:
            console.print(f"[red]Unknown class in file: {class_name}[/red]")
            return

        # For now, just store the data - we can extend to recreate the full object later
        console.print(
            f"[yellow]Note: Loaded as data only. Use 'create' for new characters.[/yellow]"
        )
        characters[char_name] = data  # Store as dict for now
        console.print(f"[green]Loaded '{char_name}' from {filepath.name}[/green]")

    except Exception as e:
        console.print(f"[red]Error loading file: {e}[/red]")


def handle_save(args: list[str]):
    """Handle the save command."""
    if not args:
        console.print("[red]Usage: save <name>[/red]")
        return

    char_name = args[0]

    if char_name not in characters:
        console.print(f"[red]Character '{char_name}' not found in memory[/red]")
        console.print("Use 'list' to see available characters.")
        return

    character = characters[char_name]

    # Check if it's a dict (loaded from file) or a class instance
    if isinstance(character, dict):
        char_dict = character
        char_dict["name"] = char_name
    else:
        char_dict = character_to_dict(character)
        char_dict["name"] = char_name

    ensure_characters_dir()

    filename = sanitize_filename(char_name) + ".json"
    filepath = CHARACTERS_DIR / filename

    try:
        with open(filepath, "w") as f:
            json.dump(char_dict, f, indent=2)
        console.print(f"[green]Saved '{char_name}' to {filepath.name}[/green]")
    except Exception as e:
        console.print(f"[red]Error saving file: {e}[/red]")


def handle_list():
    """Handle the list command."""
    if not characters:
        console.print("[yellow]No characters in memory[/yellow]")
        console.print(
            "Use 'create' to create a new character or 'load' to load from file."
        )
        return

    console.print("[bold]Characters in memory:[/bold]")
    for name in sorted(characters.keys()):
        char = characters[name]
        if isinstance(char, dict):
            cls = char.get("class", "Unknown")
            lvl = char.get("level", "?")
        else:
            cls = char.__class__.__name__
            lvl = getattr(char, "level", "?")
        console.print(f"  - {name} ({cls}, Level {lvl})")


def handle_help():
    """Handle the help command."""
    help_text = """
# ACKS Helper Commands

## Character Management
- **create <classname> <name>** - Create a new character (fighter or explorer)
- **show json <name>** - Display character as JSON
- **list** - List all characters in memory

## File Operations
- **load** - List available character files
- **load <filename>** - Load a character from file
- **save <name>** - Save a character to file

## Session
- **help** - Show this help message
- **exit**, **quit**, **q** - Exit the application

### Examples:
```
acks> create fighter Aragorn
acks> show json Aragorn
acks> save Aragorn
acks> load
acks> load Aragorn
acks> list
acks> q
```
"""
    console.print(Markdown(help_text))


def handle_exit():
    """Handle exit command."""
    console.print("[green]Goodbye![/green]")
    sys.exit(0)


def process_command(cmd_line: str):
    """Process a command line."""
    parts = cmd_line.strip().split()
    if not parts:
        return

    cmd = parts[0].lower()
    args = parts[1:]

    if cmd == "create":
        handle_create(args)
    elif cmd == "show":
        handle_show(args)
    elif cmd == "load":
        handle_load(args)
    elif cmd == "save":
        handle_save(args)
    elif cmd == "list":
        handle_list()
    elif cmd == "help":
        handle_help()
    elif cmd in ("exit", "quit", "q"):
        handle_exit()
    else:
        console.print(f"[red]Unknown command: {cmd}[/red]")
        console.print("Type 'help' for available commands")


@click.command()
@click.option("--version", is_flag=True, help="Show version and exit")
def main(version):
    """ACKS Helper - Adventurer Conqueror King System II character management."""

    if version:
        console.print("ACKS Helper v0.1.0")
        return

    # Print welcome
    console.print("[bold blue]Welcome to ACKS Helper![/bold blue]")
    console.print("Type 'help' for available commands, or 'exit' to quit.\n")

    # Create prompt session
    style = Style.from_dict(
        {
            "prompt": "#00aa00 bold",
        }
    )

    session = PromptSession(
        "acks> ",
        completer=ACKSCompleter(),
        style=style,
        lexer=SimpleLexer(),
    )

    # Main loop
    while True:
        try:
            cmd_line = session.prompt()
            process_command(cmd_line)
        except KeyboardInterrupt:
            continue
        except EOFError:
            handle_exit()


if __name__ == "__main__":
    main()
