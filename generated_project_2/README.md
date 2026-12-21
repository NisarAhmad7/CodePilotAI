# SimpleWebCalculator

## Short Description
A lightweight, client‑side web calculator built with plain **HTML**, **CSS**, and **JavaScript**. It runs entirely in the browser—no server, no build step—making it perfect for learning fundamentals or embedding into any static site.

---

## Tech Stack
- **HTML** – Structure and layout of the calculator UI.
- **CSS** – Styling, responsive layout, and visual feedback for button presses.
- **JavaScript** – Core calculator logic, event handling, and error management (e.g., division by zero).

---

## Features
- Basic arithmetic operations: addition, subtraction, multiplication, division.
- Clear (C) button to reset the current expression.
- Delete (←) button to remove the last entered character.
- Real‑time display of the current expression and the computed result.
- Graceful handling of division by zero with an informative error message.
- Responsive design that works on desktop and mobile browsers.

---

## Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/your‑username/simple-web-calculator.git
   cd simple-web-calculator
   ```
2. **Open the application**
   - Locate the `index.html` file in the project root.
   - Double‑click it or open it directly in any modern web browser (Chrome, Firefox, Edge, Safari).
3. No additional build steps, package managers, or server configuration are required.

---

## Usage Guide
The calculator UI consists of a display area and a grid of buttons.

### Layout
```
┌─────────────────────┐
│  Display (result)   │
├─────┬─────┬─────┬─────┤
│  7  │  8  │  9  │  ÷  │
├─────┼─────┼─────┼─────┤
│  4  │  5  │  6  │  ×  │
├─────┼─────┼─────┼─────┤
│  1  │  2  │  3  │  −  │
├─────┼─────┼─────┼─────┤
│  0  │  .  │  =  │  +  │
├─────┼─────┼─────┼─────┤
│   C   │   ←   │
└─────┴─────┴─────┘
```
- **Numbers (0‑9)** and **decimal point (.)** build the current operand.
- **Operators (+, −, ×, ÷)** add the selected operation to the expression.
- **Equals (=)** evaluates the expression and shows the result.
- **C** clears the entire input.
- **←** deletes the most recent character.

### Expected Behavior
1. Click numbers/operators in any order to form an arithmetic expression.
2. The display updates in real time, showing the expression you are building.
3. Press **=** to compute the result; the result replaces the expression in the display.
4. If you attempt to divide by zero, the calculator shows the message `Error: Division by zero` instead of crashing.
5. Use **C** to start a new calculation or **←** to correct a typo.

*(Screenshots can be added here if desired – simply place image files in the repository and reference them with `![Alt text](path/to/image.png)`.)*

---

## Folder Structure
```
SimpleWebCalculator/
├── index.html      # Main HTML page – UI layout
├── styles.css      # Styling for the calculator UI
├── script.js       # JavaScript logic handling calculations
└── README.md       # Project documentation (this file)
```

---

## Contribution
Contributions are welcome! Feel free to:
- Open an issue to report bugs or suggest enhancements.
- Fork the repo, make improvements, and submit a pull request.
- Add new features such as keyboard support, scientific functions, or theming.

Please follow standard coding conventions and keep the project lightweight.

---

## License
[Insert License Here] – e.g., MIT License, Apache 2.0, etc.
