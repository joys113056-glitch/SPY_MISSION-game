# 🕵️ SPY MISSION — SHADOW PROTOCOL

> **A 2D stealth-action platform game built with Python and Pygame.**  
> Infiltrate guarded locations, collect security intelligence, avoid detection, and reach the exit to complete each mission.

---

## 📌 About the Project

**SPY MISSION — SHADOW PROTOCOL** is a 2D side-scrolling stealth game developed in Python using **Pygame Community Edition (pygame-ce)**.

Take control of a spy operating in hostile environments. Move carefully, avoid enemy guards and security cameras, use gadgets strategically, collect all required intel, and make it safely to the exit gate.

The game includes a ten-level progression system, enemy detection and alert behavior, checkpoints, player health and lives, configurable audio settings, and persistent save data.

## ✨ Features

- **Stealth gameplay** — use movement and crouching to avoid attracting attention.
- **Enemy AI** — guards patrol, detect the player, investigate disturbances, chase, and share alerts.
- **Security cameras** — monitor the area and trigger alerts when the player is detected.
- **Spy gadgets** — use a pistol and smoke device, and toggle the security-camera system.
- **Takedowns** — neutralize nearby guards.
- **Mission objectives** — collect intel, neutralize guards, and reach the exit.
- **Ten missions** — progress through increasingly challenging levels.
- **Checkpoints** — activate checkpoints and respawn from the latest activated position.
- **Health and lives** — manage player health and a limited number of lives.
- **Scoring and high scores** — earn points for collecting intel and neutralizing enemies.
- **Progression and saving** — retain unlocked levels, current progress, and high scores.
- **Audio settings** — enable or disable sound and adjust music and sound-effect volume.
- **Keyboard and touch controls** — play using a keyboard or the on-screen touch controls.

## 🛠️ Built With

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pygame Community Edition (`pygame-ce`) | Game window, rendering, input, audio, and game loop |
| JSON | Game settings, save data, and high-score storage |

## 📋 Requirements

- Python **3.10 or newer** is recommended.
- `pip` (Python package installer).
- Windows, macOS, or Linux with a graphical desktop environment.

The project's `requirements.txt` pins the game dependency to:

```text
pygame-ce==2.5.8
```

## 🚀 Installation and Setup

### 1. Download or clone the project

If you are using Git:

```bash
git clone <repository-url>
cd "SPY_MISSION game"
```

If you downloaded the project as a ZIP file, extract it and open the extracted project folder in your terminal or code editor.

### 2. Create a virtual environment (recommended)

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Run the game

From the project root directory, run:

```bash
python main.py
```

On systems where Python 3 is invoked with `python3`, use:

```bash
python3 main.py
```

The game window should open with the main menu.

## 🎮 Controls

### Keyboard controls

| Action | Key |
|---|---|
| Move left | `A` or `←` |
| Move right | `D` or `→` |
| Jump | `W`, `↑`, or `Space` |
| Crouch | `S` or `↓` |
| Takedown | `E` |
| Use pistol | `1` |
| Use smoke gadget | `2` |
| Toggle security cameras | `3` |
| Pause game | `P` or `Esc` |
| Resume game | `P` or `Enter` |
| Return to main menu (while paused) | `M` |
| Quit (while paused) | `Q` |
| Restart after game over | `R` |
| Start next mission after victory | `N` |
| Return to menu after victory/game over | `M` |

### Main menu shortcuts

| Action | Key |
|---|---|
| Start a new game | `Enter` |
| Continue saved game | `C` |
| Open level selection | `L` |
| Open settings | `O` |
| Quit | `Esc` |

### Level selection

Use the mouse to select an unlocked level, or press its number (`1`–`9`). Press `0` to select level 10 when it is unlocked.

### Settings shortcuts

| Action | Key |
|---|---|
| Decrease music volume | `←` |
| Increase music volume | `→` |
| Decrease sound-effect volume | `↓` |
| Increase sound-effect volume | `↑` |
| Toggle sound | `S` |
| Reset settings | `R` |
| Return to menu | `Esc` |

### Touch controls

The game also creates on-screen touch buttons for movement and actions. Use the displayed buttons during gameplay on a compatible touch-enabled device. Keyboard input remains available.

## 🎯 How to Play

1. Start a new game or continue an existing save.
2. Move through the level while watching enemy patrols and security cameras.
3. Use crouching and careful movement to reduce the chance of detection.
4. Use available gadgets and takedowns when necessary.
5. Collect **all intel items** in the level.
6. Reach the exit gate. The gate remains locked until all intel has been collected.
7. Complete the mission to unlock the next level.
8. Keep an eye on your health, remaining lives, score, and mission objectives.

**Tip:** Running or making noise can attract nearby guards. Plan your movements before crossing exposed areas.

## 🗺️ Missions

The project defines **10 missions** in `game/level_manager.py`.

| Level | Mission | Difficulty |
|---:|---|---|
| 1 | THE FIRST SHADOW | Easy |
| 2 | DARK FACILITY | Medium |
| 3 | SHADOW PROTOCOL | Hard |
| 4 | CITY INFILTRATION | Medium |
| 5 | MILITARY OUTPOST | Hard |
| 6 | SILENT ASSASSIN | Hard |
| 7 | UNDERGROUND LAB | Very Hard |
| 8 | BLACK SITE | Very Hard |
| 9 | OPERATION GHOST | Extreme |
| 10 | FINAL PROTOCOL | Extreme |

Each mission defines its own intel count, enemy positions, patrol areas, enemy speed, and checkpoint positions.

## 📁 Project Structure

```text
SPY_MISSION game/
│
├── main.py
├── settings.py
├── requirements.txt
│
├── game/
│   ├── __init__.py
│   ├── alarm_system.py
│   ├── camera.py
│   ├── camera_manager.py
│   ├── checkpoint.py
│   ├── combat.py
│   ├── enemy.py
│   ├── environment.py
│   ├── gadgets.py
│   ├── input_manager.py
│   ├── level_manager.py
│   ├── mission.py
│   ├── objective_system.py
│   ├── player.py
│   ├── progression.py
│   ├── save_manager.py
│   ├── save_system.py
│   ├── security_camera.py
│   ├── settings_manager.py
│   ├── sound_manager.py
│   └── stealth.py
│
├── assets/
│   ├── backgrounds/
│   ├── enemies/
│   ├── objects/
│   ├── player/
│   └── sounds/
│
├── levels/
├── ui/
│
├── game_settings.json
├── highscore.json
└── savegame.json
```

### Main files and modules

| File / Module | Responsibility |
|---|---|
| `main.py` | Initializes Pygame, creates game systems, handles menus, events, and the main game loop |
| `settings.py` | Defines screen dimensions, FPS, world settings, player values, colors, and detection settings |
| `game/player.py` | Player behavior, movement, health, and player state |
| `game/enemy.py` | Enemy movement, patrol, detection, and AI behavior |
| `game/stealth.py` | Stealth and movement-noise behavior |
| `game/security_camera.py` | Security-camera behavior and detection |
| `game/camera.py` | Side-scrolling camera |
| `game/camera_manager.py` | Security-camera management |
| `game/alarm_system.py` | Alarm state and enemy alert effects |
| `game/gadgets.py` | Gadget behavior, including pistol and smoke |
| `game/combat.py` | Combat-related functionality |
| `game/mission.py` | Intel collection and exit-gate mission logic |
| `game/objective_system.py` | Tracks and displays mission objectives |
| `game/level_manager.py` | Stores the ten level definitions and manages level unlocking |
| `game/checkpoint.py` | Checkpoint activation and respawn support |
| `game/progression.py` | Lives, difficulty scaling, and high-score handling |
| `game/save_system.py` | Loads and saves game progress |
| `game/save_manager.py` | Additional save-management functionality |
| `game/settings_manager.py` | Loads and manages game settings |
| `game/sound_manager.py` | Music and sound-effect management |
| `game/environment.py` | Game environment and level scenery |
| `game/input_manager.py` | Keyboard and touch input handling |

## 💾 Save Data and Configuration

The game uses JSON files in the project root to store local data.

| File | Purpose |
|---|---|
| `savegame.json` | Game progress, current level, unlocked levels, completed levels, and score data |
| `highscore.json` | High-score record |
| `game_settings.json` | Sound enablement, music volume, sound-effect volume, and fullscreen preference |

These files are created or updated by the game's save and settings systems. Keep them if you want to retain your progress and preferences.

**Important:** Back up your save files before manually editing or deleting them.

## ⚙️ Game Configuration

The main game configuration is in `settings.py`.

Some configured values include:

| Setting | Default |
|---|---:|
| Screen width | 1100 pixels |
| Screen height | 600 pixels |
| Frame rate | 60 FPS |
| World width | 3000 pixels |
| Player speed | 5 |
| Player jump power | -15 |
| Gravity | 0.7 |
| Maximum player health | 100 |
| Player damage | 20 |

Audio preferences are stored separately in `game_settings.json`.

## 🧰 Troubleshooting

**1. `ModuleNotFoundError: No module named 'pygame'`**

Install the dependencies from the project root:

```bash
python -m pip install -r requirements.txt
```

**2. The game does not open**

- Confirm that Python is installed and available in your terminal.
- Activate your virtual environment, if you created one.
- Run `python main.py` from the project root.
- Make sure you are using a graphical desktop session rather than a headless terminal.

**3. Settings or progress are not being retained**

- Check that the project directory is writable.
- Make sure the JSON files in the project root are not read-only or malformed.
- Avoid deleting `savegame.json` and `highscore.json` if you want to keep your progress.

## 👨‍💻 Development Notes

- Keep `main.py`, `settings.py`, and the `game/` package in the same project structure shown above.
- Run the game from the project root so the relative save and settings file paths resolve correctly.
- Install dependencies using `requirements.txt` rather than relying on a pre-existing virtual environment.
- The `assets/`, `levels/`, and `ui/` directories are present in the supplied project structure; add files to them as the project requires.

## 📄 License

No license file was included in the supplied project archive. Add a `LICENSE` file before distributing the project under a specific open-source license.

---

<p align="center">
  <strong>SPY MISSION — SHADOW PROTOCOL</strong><br>
  <em>Stay silent. Stay hidden. Complete the mission.</em>
</p>
<p align="center">
  <strong>Promith Saha Joy</strong><br>
  <em>ID : 11230321389</em>
</p>

