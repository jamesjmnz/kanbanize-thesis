# Kanbanize

Kanbanize is a lightweight, offline desktop app built with Python and CustomTkinter for visual task management. It combines a clean Kanban board, overdue awareness, a Pomodoro view, and local JSON persistence in a simple, elegant UI.

---

## Features

- **Kanban boards**: Backlog, To Do, In Progress, Waiting, Done
- **Task CRUD**: Add, edit, move across columns, delete, erase-all in Done
- **Sorting**: Sort by date (↑/↓) or priority (↑/↓)
- **Overdue highlighting**: Due dates turn red when past due
- **Pomodoro view**: Dedicated section for timer workflow (work/break cycles)
- **Dark theme**: Custom theme with emoji per board and priority colors
- **Local storage**: Uses a JSON file on disk (no network required)

---

## Tech Stack

- **Language**: Python 3.10+
- **UI**: CustomTkinter
- **Dialogs**: CTkMessagebox
- **Calendar/Time**: tkcalendar
- **Images**: Pillow (PIL)
- Additional: desktop_notifier/plyer (system notifications), typing-extensions

---

## Project Structure

```bash
kanbanize/
├── main.py                    # App entrypoint and window initialization
├── assets/                    # Icons and images
│   ├── delete_icon.png
│   ├── edit_icon.png
│   ├── kanban_logo.png
│   └── pomodoro_logo.png
├── controllers/               # Event handlers and orchestration
│   ├── category_controller.py # Add/Edit/Delete categories (boards)
│   ├── sort_controller.py     # Sort interactions from header
│   ├── task_controller.py     # Add/Edit/Delete/Move tasks
│   └── view_controller.py     # View switching and active state
├── modals/                    # All pop-up dialogs
│   ├── add_category_modal.py
│   ├── add_kanban_modal.py
│   ├── add_task_modal.py
│   ├── calendar_modal.py      # Date & time picker
│   ├── edit_category_modal.py
│   ├── edit_task_modal.py
│   └── info_modal.py
├── services/                  # Data access and persistence
│   ├── base_service.py        # load_data/save_data helpers
│   ├── data.json              # Application data (generated/edited at runtime)
│   ├── emojis.json            # Emoji catalog for categories
│   ├── category_service.py    # CRUD for categories
│   └── task_service.py        # CRUD for tasks and movement
├── utils/
│   ├── center_modal.py        # Utility to center pop-ups
│   └── messagebox.py          # App-level messagebox helpers
├── views/                     # Main views
│   ├── home_view.py
│   ├── kanban_view.py         # Kanban columns and TaskCard
│   └── pomodoro_view.py
├── custom_theme.json          # CustomTkinter theme (dark)
├── notif.py                   # Notification helper(s)
├── learn_calendar.py          # Local experiment/scratch for calendar
├── test.py                    # Local experiments/tests
└── README.md
```

---

## Architecture and Flow

- `main.py` initializes the `CTk` application (`Todo` class), theme, header, left sidebar, and three main content views: Home, Kanban, and Pomodoro.
- `views/kanban_view.py` builds the Kanban layout and columns dynamically from JSON data. Each task is rendered as a `TaskCard`, which:
  - Colors the card accent by priority
  - Highlights due dates red if overdue
  - Provides a context menu for Move, Edit, Delete
- User interactions call functions in `controllers/` to keep UI code lean:
  - `task_controller.py` → open add/edit modals, delete, move, erase-all
  - `view_controller.py` → switch active view/category
  - `sort_controller.py` → apply sort order to the Kanban view
- Data is persisted through `services/`:
  - `base_service.py` → `load_data()` / `save_data()` wrap JSON access
  - `category_service.py` and `task_service.py` update `services/data.json`
- Modals in `modals/` encapsulate UI for editing or creating entities, including a `calendar_modal.py` for selecting due date/time.

Sorting is implemented entirely on the view layer (`KanbanView.sort_by_priority`/`sort_by_date`) before rendering each column.

---

## Getting Started

### Prerequisites

- Python 3.10+ installed
- macOS/Windows/Linux supported

### Setup

```bash
# 1) Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate            # macOS/Linux
# .\\venv\\Scripts\\Activate.ps1  # Windows PowerShell

# 2) Install dependencies
pip install -r requirements.txt     # if present

# If requirements.txt is not provided, install the main libs manually:
pip install customtkinter CTkMessagebox tkcalendar pillow desktop-notifier plyer

# 3) Run the app
python main.py
```

Note: The app writes to `services/data.json`. This file is created/updated automatically as you add/modify tasks and categories.

---

## Usage

- Open the app; the left sidebar lets you switch between Home, Kanban, and Pomodoro.
- Use the right sidebar to add a new Category (board). Each category has emoji + title.
- Inside a category’s Kanban:
  - Click “+ Add Task” on a column footer to create a task
  - Click the task’s ⋮ to open actions: Move, Edit, Delete
  - Sorting controls live in the header (Default, Date ↑/↓, Priority ↑/↓)
  - “Done” column can “Erase All” when not empty
- Date/Time selection uses a calendar + time picker; overdue tasks are highlighted automatically in red.

---

## Theming

The app uses `custom_theme.json` for a cohesive dark theme. You can tweak:

- Frame foreground/background colors
- Button hover and text colors
- Typography (fonts and sizes)

Restart the app after changes to ensure the theme reloads correctly.

---

## Data Model

`services/data.json` stores all app state. At a high level:

```json
{
  "<categoryId>": {
    "emoji": "📝",
    "title": "Personal",
    "Backlog": [ { "id": 1, "title": "...", "note": "...", "priority": "low|medium|high", "due_date": "Jan 01, 2025 - 09:00 AM" } ],
    "To Do": [ ... ],
    "In Progress": [ ... ],
    "Waiting": [ ... ],
    "Done": [ ... ]
  }
}
```

IDs are integers unique within a column set. Services handle all read/write operations.

---

## Keyboard/Mouse Tips

- Click the left sidebar icons/text to switch views
- Click a category tile on the right sidebar to activate it
- Click the task card’s ⋮ to open its context menu
- Modals are centered automatically

---

## Packaging (Optional)

You can package the app using tools like `pyinstaller`:

```bash
pip install pyinstaller
pyinstaller --noconsole --onefile --name Kanbanize main.py
```

Assets and JSON data may need to be included via `--add-data` flags depending on your platform.

---

## Troubleshooting

- If buttons in `CTkMessagebox` blend into the background, set `button_color`, `button_hover_color`, and `button_text_color` explicitly when creating the message box.
- If the calendar allows past selections unexpectedly, ensure you’re on the latest code where validation guards are applied in `modals/calendar_modal.py`.

---

## License

Personal project. Add a LICENSE file if you plan to distribute.
