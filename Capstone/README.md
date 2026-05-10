# Simple MVC Calculator (PySide6)

## Description

A minimal desktop calculator that supports **addition** and **subtraction**,
built with Python, PySide6, and Qt Designer.  
The project is a proof-of-concept for the **Model–View–Controller (MVC)**
architectural pattern.

\---

## MVC Overview

|Layer|File|Responsibility|
|-|-|-|
|**Model**|`model.py`|Stores the running result; performs add / subtract / reset; validates string input. **No PySide6 imports.**|
|**View**|`view.ui`|UI layout designed entirely in Qt Designer. Contains the input field, result label, error label, and three buttons. Contains **no business logic**.|
|**Controller**|`controller.py`|Loads `view.ui` at runtime, connects button signals to Model methods, and pushes the updated result back into the View's label. Acts as the glue between Model and View.|

\---

## Project Structure

```
calculator\_mvc/
├── main.py         # Entry point – starts QApplication and event loop
├── model.py        # Business logic (pure Python, no Qt)
├── controller.py   # Signal/slot wiring + View updates
├── view.ui         # Qt Designer UI file (you create this)
└── README.md
```

\---

## How to Run

### 1\. Install dependencies

```bash
pip install PySide6
```

### 2\. Classes and ObjectName

|Widget|Class|objectName|
|-|-|-|
|Number input|QLineEdit|`input\_value`|
|Result display|QLCDNumber|`lbl\_result`|
|Error message|QLabel|`lbl\_error`|
|Add button|QPushButton|`btn\_add`|
|Subtract button|QPushButton|`btn\_subtract`|
|Reset button|QPushButton|`btn\_reset`|

Save the file as **`view.ui`** in the project root.

### 3\. Run the app

```bash
python main.py
```

\---

## Usage

1. Type a number into the input field.
2. Click **Add** to add it to the running total, or **Subtract** to subtract it.
3. Click **Reset** to clear the total back to 0.
4. If you enter something that isn't a number, a red error message appears below the result.

\---

## Notes

* The UI is loaded **dynamically** at runtime using `QUiLoader` — no `pyside6-uic`
conversion step required.
* The Model is completely decoupled from Qt and could be unit-tested with plain
`pytest` without any GUI environment.

