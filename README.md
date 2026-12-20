# Tkinter Custom Widgets

A collection of custom GUI components built with **Python** and **Tkinter**. The project focuses on creating reusable graphical elements using Tkinter Canvas, including animated progress indicators, interactive buttons, and toggle switches.

## Components

- **Circular Progress Bar** – A circular progress indicator with animated percentage updates, incremental progress, restart functionality, and resizing support.
- **Star Button** – A custom star-shaped button with click events, hover effects, customizable colors, and resizing.
- **Toggle Switch** – A graphical ON/OFF switch with animated transitions, state detection, and resizing support.

## Features

- Built with Python's standard library.
- No third-party Python packages required.
- Custom graphical elements created using Tkinter Canvas.
- Interactive mouse events and hover effects.
- Animated transitions using Tkinter's `after()` method.
- Customizable colors and component sizes.
- Reusable components that can be integrated into other Tkinter applications.

## Requirements

- Python 3.12 or newer.
- Tkinter (usually included with standard Python installations).

## Run

Clone the repository and navigate to the project folder.

Run each component independently:

```bash
python circular_progress_bar.py
```

```bash
python star_button.py
```

```bash
python toggle_switch.py
```

On Windows, use `python`. On systems where Python is configured as `python3`, replace `python` with `python3`.

## Components Showcase

### 1. Circular Progress Bar

A circular progress indicator with animated percentage updates. The component supports setting an initial progress value, adding progress incrementally, restarting the animation, and resizing the graphical element.

**Available methods:**
- `mk_circular_pb()` – Creates the progress bar.
- `animation(speed, percent)` – Animates the progress towards a specified percentage.
- `add_percent(percent)` – Adds progress to the current value.
- `restart()` – Resets the progress indicator.
- `resize(size, del_text)` – Changes the component size.

**Screenshot:**

![Circular Progress Bar](docs/screenshots/circular_progress_bar.png)
![Circular Progress Bar](docs/screenshots/circular_progress_bar1.png)
![Circular Progress Bar](docs/screenshots/circular_progress_bar2.png)

### 2. Star Button

A custom star-shaped button created using Tkinter Canvas. It supports click callbacks, hover effects, customizable colors, and resizing.

**Available methods:**
- `make_star(command, tag, main_color, enter_color, leave_color)` – Creates an interactive star button.
- `resize_star(item_id, scale_x, scale_y)` – Resizes the star.

**Screenshot:**


![Star Button](docs/screenshots/star_button.png)

**Mouse on button:**

![Star Button](docs/screenshots/star_button1.png)

**Clicked button:**

![Star Button](docs/screenshots/star_button2.png)

### 3. Toggle Switch

A graphical ON/OFF switch with animated movement between states. The component supports state detection, customizable appearance, and resizing.

**Available methods:**
- `make_switch()` – Creates the toggle switch.
- `move_on()` – Animates the switch to the ON position.
- `move_off()` – Animates the switch to the OFF position.
- `status_()` – Returns the current state (`True` or `False`).
- `resize(size, text_dist, del_text)` – Changes the component size.

**Screenshot:**

![Toggle Switch](docs/screenshots/toggle_switch.png)
![Toggle Switch](docs/screenshots/toggle_switch1.png)
![Toggle Switch](docs/screenshots/toggle_switch2.png)

## Project Structure

```text
project/
│
├── circular_progress_bar.py
├── star_button.py
├── toggle_switch.py
│
├── docs/
│   └── screenshots/
│       ├── circular_progress_bar.png
│       ├── star_button.png
│       └── toggle_switch.png
│
└── README.md
```

## Technologies

- **Python** – Core programming language.
- **Tkinter** – GUI framework.
- **Tkinter Canvas** – Custom shapes and graphical elements.
- **Event Handling** – Mouse interactions and callbacks.
- **Animation** – Scheduled updates using Tkinter's `after()` method.

## Purpose

This project was created to explore custom GUI development with Tkinter, practice object-oriented programming, and experiment with creating reusable interactive components without external dependencies.
