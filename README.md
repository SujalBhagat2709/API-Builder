# API Builder

## Overview

API Builder automatically creates REST API boilerplate code from CSV datasets.

---

## Features

- Dynamic schema detection
- CSV analysis
- Flask API generation
- Automatic code generation

---

## Installation

```bash
pip install pandas flask
```

---

## Usage

```bash
python api_generator.py
```

---

## Example

Input:

students.csv

```csv
id,name,email
1,Sujal,sujal@gmail.com
```

Output:

generated_api.py

```python
@app.route("/")
def home():
    return {
        "columns": ["id", "name", "email"]
    }
```

---

## Future Improvements

- CRUD endpoints
- Database generation
- FastAPI support
- Authentication
- Swagger documentation
- Excel support
