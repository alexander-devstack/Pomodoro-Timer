# Pomodoro Timer (Tkinter)

This repository contains a Pomodoro timer desktop app built with Python and Tkinter. It uses a tomato image and colour‑coded interface to guide 25‑minute work sessions, short breaks, and long breaks, helping you structure focused study or coding time. The app was created to practise Tkinter layout, canvas graphics, and timer logic with `window.after()`.[file:354][file:353]

---

## Features

- 25‑minute work sessions, 5‑minute short breaks, and 20‑minute long breaks, controlled by constants.  
- Automatic switching between work and break phases using a repetition counter (`reps`).  
- Countdown displayed in the centre of a tomato image on a Tkinter `Canvas`.  
- **Start** and **Reset** buttons to control the timer.  
- Checkmarks displayed under the timer for each completed work session.[file:354]

---

## File Overview

### `main.py`

- Defines UI constants:
  - Colours for background and labels (`PINK`, `RED`, `GREEN`, `YELLOW`), font name, and durations for work and breaks in minutes (`WORK_MIN`, `SHORT_BREAK_MIN`, `LONG_BREAK_MIN`).  
- Uses global state:
  - `reps` to count how many work/break intervals have occurred.  
  - `timer` to store the active `after()` callback so it can be cancelled on reset.[file:354]

#### Timer control

- `reset()`  
  - Cancels the scheduled timer with `window.after_cancel(timer)`.  
  - Resets the canvas text to `00:00`.  
  - Restores the main label to `"Timer"` and clears the checkmarks label.  
  - Resets `reps` back to `0`.[file:354]

- `start_timer()`  
  - Increments `reps` and converts the configured minutes to seconds.  
  - Logic:
    - Every 8th repetition → long break.  
    - Every 2nd repetition (but not 8th) → short break.  
    - Otherwise → work session.  
  - Updates the top label to `"Work"` or `"Break"` with different colours and calls `count_down()` with the appropriate duration.[file:354]

- `count_down(count)`  
  - Converts the total seconds `count` into minutes and seconds.  
  - Updates the canvas text with the current time remaining.  
  - If `count > 0`:
    - Schedules the next tick after 1000 ms using `window.after(1000, count_down, count-1)`.  
  - If `count == 0`:
    - Calls `start_timer()` again to begin the next interval.  
    - Calculates how many work sessions are done (`reps // 2`) and updates the checkmarks label with one `"✔"` per session.[file:354]

#### UI setup

- Creates the main window with title `"Pomodoro"` and padding, using the theme colour as the background.  
- Builds a `Canvas` to display:
  - The tomato image (`tomato.png` in the same folder).  
  - The timer text centered on top of the image.  
- Labels:
  - Main label `"Timer"` at the top.  
  - Checkmark label below the canvas to show completed work sessions.  
- Buttons:
  - **Start** button bound to `start_timer()`.  
  - **Reset** button bound to `reset()`.  
- Starts the Tkinter event loop with `window.mainloop()`.[file:354]

### `tomato.png` / `tomato.jpg`

- Image of a tomato used as the visual background for the timer on the canvas.  
- Make sure the filename in the code (`tomato.png`) matches the file name in the project folder.

---

## Requirements

- Python 3.10 or higher.
- Tkinter (included with most standard Python installations).  
- The tomato image file (`tomato.png` or `tomato.jpg`) in the same directory as `main.py`.[file:354][file:353]

No external libraries beyond the Python standard library are required.

---

## How to Run

1. Place these files in the same folder:
   - `main.py`
   - `tomato.png` (or adjust the filename in `main.py` to match your image)[file:354][file:353]

2. Open a terminal or command prompt in that folder.

3. Run:

   ```bash
   python main.py

4.Click Start to begin the Pomodoro cycle.
The timer will run for 25 minutes, then switch to a short or long break according to the Pomodoro pattern.
Checkmarks will appear after each completed work session.

5.Click Reset at any time to stop the timer and clear the state.

##Possible Improvements
1.Allow custom durations for work and break intervals via input fields.
2.Add sound notifications when a session or break ends.
3.Show a summary of total focus time completed in the current run.
4.Save session history to a file for later review.

This project demonstrates using Tkinter for real‑world productivity tools, combining timers, state management, and a simple but friendly UI.






