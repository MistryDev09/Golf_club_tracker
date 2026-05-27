# Golf Club Tracker — CLAUDE.md

## Project Overview

A single-file Python CLI application that tracks golf club distances. Users record shot distances per club, compute averages, and persist data to JSON files. No external dependencies beyond the Python standard library.

---

## Repository Layout

```
Golf_club_tracker/
├── golf_tracker.py     # Entire application — data model + CLI
├── CLAUDE.md           # This file
└── .idea/              # IntelliJ IDEA project metadata (ignored)
```

There is no `requirements.txt`, `setup.py`, or `pyproject.toml` because the project uses only stdlib modules (`json`, `os`, `typing`).

---

## Running the Application

```bash
python golf_tracker.py
```

That's the only entry point. The app starts an interactive REPL loop.

### Available CLI commands (inside the running app)

| Command | Description |
|---|---|
| `add_club <name>` | Register a new club (name may contain spaces) |
| `remove_club <name>` | Delete a club and all its data |
| `add_distance <club> <yards>` | Record one shot distance (float) |
| `show_averages` | Print formatted table of all club averages |
| `list_clubs` | List registered club names |
| `save <filename>` | Serialize state to a JSON file |
| `load <filename>` | Restore state from a JSON file |
| `quit` | Exit the program |

> **Note:** `add_distance` treats `command[1]` as the club name and `command[2]` as the distance, so **club names with spaces are not supported** for `add_distance` (though they are for `add_club` / `remove_club`). Keep that inconsistency in mind before refactoring.

---

## Code Architecture

### `GolfClub` (lines 6–43)

Represents one club. Entirely self-contained.

| Method | Notes |
|---|---|
| `add_distance(distance: float)` | Appends to `self.distances` |
| `get_average_distance() -> float` | Returns `0.0` when no shots recorded |
| `get_distance_count() -> int` | Length of `self.distances` |
| `clear_distances()` | Resets list to `[]` |
| `to_dict() -> dict` | `{name, distances}` — used for JSON serialisation |
| `GolfClub.from_dict(data)` | Class method factory used on load |

### `GolfDistanceTracker` (lines 46–136)

Owns `self.clubs: Dict[str, GolfClub]`. Orchestrates all operations and I/O (print statements live here, not in `GolfClub`).

| Method | Notes |
|---|---|
| `add_club` | No-op with message if club already exists |
| `remove_club` | Warns if club not found |
| `add_distance` | Requires club to exist first |
| `get_club_average` | Returns `0.0` on missing club |
| `display_all_averages` | Sorted alphabetically, formatted columns |
| `save_to_file` | Wraps clubs in `{"clubs": {...}}` envelope |
| `load_from_file` | Replaces current state entirely |

### `main()` (lines 139–197)

Interactive REPL. Command parsing is manual `str.split()` — no argparse. `KeyboardInterrupt` (Ctrl+C) exits gracefully.

---

## Data Persistence Format

```json
{
  "clubs": {
    "Driver": {
      "name": "Driver",
      "distances": [250.5, 245.2, 248.7]
    },
    "7-Iron": {
      "name": "7-Iron",
      "distances": [155.0, 158.2]
    }
  }
}
```

Files are human-readable (indent=2). There is no schema version field — keep that in mind if the format ever changes.

---

## Development Conventions

- **Python version:** 3.x (type hints require ≥3.5; f-strings require ≥3.6).
- **Style:** No linter config is committed. Follow PEP 8. Match the existing style (4-space indent, double-quoted f-strings).
- **Type hints:** Use them on all new public methods; match the existing `Dict`/`List` imports from `typing` (not the newer built-in generics) to preserve Python 3.6 compatibility if that matters.
- **No external libraries:** Do not add third-party dependencies without a compelling reason and a matching `requirements.txt`.
- **No tests yet:** Before adding significant logic, add a `tests/` directory with `pytest` unit tests for `GolfClub` and `GolfDistanceTracker`.
- **Print-based UI:** All user-facing output goes through `print()`. Do not introduce `logging` for user messages.
- **Single file:** Keep the application in `golf_tracker.py` unless the file grows large enough to justify a package structure.

---

## Known Limitations / Gotchas

1. **Space-in-name inconsistency:** `add_club` joins all tokens after the command so spaces work, but `add_distance` only takes `command[1]` as the club name, so clubs with spaces cannot have distances recorded via CLI.
2. **No input validation on distance sign:** Negative distances are silently accepted.
3. **Load replaces state:** `load_from_file` wipes `self.clubs` before loading — unsaved data is lost.
4. **No schema versioning:** JSON files have no version marker, making forward/backward compatibility fragile.

---

## Git Workflow

- **Development branch:** `claude/claude-md-docs-Tq2xl`
- **Production branch:** `main`
- Commit messages are short and descriptive (see existing history).
- Push with: `git push -u origin <branch-name>`

---

## Future Work (not yet implemented)

- Unit tests (`pytest`)
- Input validation (negative distances, non-numeric input guard moved out of main)
- `clear_distances` exposed as a CLI command
- Support for club names with spaces in `add_distance`
- Schema versioning for saved JSON files
