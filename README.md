# IU_Python_Assignment

## Programming with Python – Written Assignment

### Project Title

Ideal Function Selection and Test Data Mapping Using Python

---

## Project Description

This project implements a Python-based application for selecting ideal mathematical functions and mapping unknown test observations according to predefined assignment criteria.

The application performs the following tasks:

1. Loads the training, ideal, and test datasets from CSV files.
2. Stores the datasets in an SQLite database.
3. Selects the best ideal functions by minimizing the Sum of Squared Errors (SSE).
4. Maps test observations to the selected ideal functions based on the maximum allowable deviation criterion.
5. Visualizes the selected ideal functions and mapped test observations using Bokeh.
6. Verifies the implementation through automated unit testing using Pytest.

---

## Project Structure

```text
IU_Python_Assignment/
│
├── data/
│   ├── train.csv
│   ├── ideal.csv
│   └── test.csv
│
├── database/
│   └── assignment.db
│
├── src/
│   ├── data_loader.py
│   ├── database_manager.py
│   ├── selector.py
│   ├── test_mapper.py
│   ├── plotter.py
│   └── main.py
│
├── tests/
│   ├── test_loader.py
│   └── test_selector.py
│
├── ideal_functions.html
├── README.md
└── requirements.txt
```

---

## Technologies Used

* Python 3.13
* Pandas
* NumPy
* SQLite
* SQLAlchemy
* Bokeh
* Pytest

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Nikhil7979/IU_Python_Assignment.git
cd IU_Python_Assignment
```

Create and activate a virtual environment:

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install pandas numpy sqlalchemy bokeh pytest
```

---

## Running the Application

Execute the application:

```bash
python src/main.py
```

The application will:

* Load the datasets
* Create the SQLite database
* Select the ideal functions
* Map the test observations
* Generate the interactive Bokeh visualization

---

## Running Unit Tests

Execute the test cases:

```bash
python -m pytest tests -v
```

Expected result:

```text
2 passed
```

---

## Output

The application generates:

* SQLite database (`assignment.db`)
* Selected ideal functions
* Mapped test observations
* Interactive Bokeh visualization (`ideal_functions.html`)
* Successful Pytest execution report

---

## Repository

GitHub Repository:
https://github.com/Nikhil7979/IU_Python_Assignment
