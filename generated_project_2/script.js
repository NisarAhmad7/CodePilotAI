// Calculator logic and UI interaction
// Implements a simple arithmetic calculator with basic operations.

// Define the Calculator class
class Calculator {
  /**
   * @param {HTMLElement} displayElement - The element where the calculator display is shown.
   */
  constructor(displayElement) {
    this.displayElement = displayElement;
    this.currentInput = ""; // string representation of the number being entered
    this.previousValue = null; // numeric value stored before an operator is chosen
    this.operator = null; // '+', '-', '*', '/' or null
    this.updateDisplay();
  }

  // Append a digit (or decimal point) to the current input.
  appendDigit(digit) {
    // Prevent multiple leading zeros (e.g., "00")
    if (this.currentInput === "0" && digit !== ".") {
      // Replace the leading zero with the new digit unless it's a decimal point.
      this.currentInput = digit;
    } else {
      this.currentInput += digit;
    }
  }

  // Choose an operator (+, -, *, /).
  chooseOperator(op) {
    // If there is a current input, move it to previousValue or compute pending operation.
    if (this.currentInput !== "") {
      const inputVal = parseFloat(this.currentInput);
      if (this.previousValue === null) {
        this.previousValue = inputVal;
      } else if (this.operator) {
        // Compute the previous pending operation before storing the new operator.
        this.previousValue = this.performOperation(this.previousValue, inputVal, this.operator);
      }
    }
    // Set the new operator and clear the current input for the next number.
    this.operator = op;
    this.currentInput = "";
  }

  // Perform the calculation based on the stored operator.
  calculate() {
    if (this.operator && this.currentInput !== "") {
      const currentVal = parseFloat(this.currentInput);
      // Division by zero handling
      if (this.operator === "/" && currentVal === 0) {
        this.displayElement.textContent = "Error";
        // Reset after a short delay so the user can see the message.
        setTimeout(() => this.clear(), 1500);
        return;
      }
      const result = this.performOperation(this.previousValue, currentVal, this.operator);
      this.previousValue = result;
      this.currentInput = "";
      this.operator = null;
    } else if (this.currentInput !== "") {
      // No operator selected; just store the current input as the result.
      this.previousValue = parseFloat(this.currentInput);
      this.currentInput = "";
    }
    // After calculation, update the display to show the result.
    this.updateDisplay();
  }

  // Clear all state and reset the display.
  clear() {
    this.currentInput = "";
    this.previousValue = null;
    this.operator = null;
    this.updateDisplay();
  }

  // Helper to perform a binary operation.
  performOperation(a, b, op) {
    switch (op) {
      case "+":
        return a + b;
      case "-":
        return a - b;
      case "*":
        return a * b;
      case "/":
        return a / b;
      default:
        return b;
    }
  }

  // Refresh the calculator's visual display.
  updateDisplay() {
    const displayValue = this.currentInput || (this.previousValue !== null ? String(this.previousValue) : "0");
    this.displayElement.textContent = displayValue;
  }
}

// Expose Calculator globally for potential external use.
window.Calculator = Calculator;

// Bind UI events after the DOM has loaded.
document.addEventListener("DOMContentLoaded", () => {
  const display = document.getElementById("display");
  if (!display) {
    console.error("Display element not found");
    return;
  }
  const calc = new Calculator(display);

  // Attach listeners to all buttons.
  const buttons = document.querySelectorAll("button");
  buttons.forEach((btn) => {
    const type = btn.getAttribute("data-type");
    const value = btn.getAttribute("data-value");
    if (!type) return; // skip if no data-type

    btn.addEventListener("click", () => {
      switch (type) {
        case "digit":
          calc.appendDigit(value);
          break;
        case "operator":
          calc.chooseOperator(value);
          break;
        case "equals":
          calc.calculate();
          break;
        case "clear":
          calc.clear();
          break;
        default:
          // No action for unknown types
          break;
      }
      // Update the visual display after handling the action.
      calc.updateDisplay();
    });
  });
});
