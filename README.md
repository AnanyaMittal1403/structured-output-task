# Task 02: Structured Output

## Overview
This script ensures that a model returns reliable, typed JSON output that strictly adheres to a predefined schema.

## Key Components
- **Schema:** Defined using a Pydantic `BaseModel` (`UserProfile`) to enforce strict field names and data types.
- **Validation:** Uses `model_validate_json()` to verify the model's response and immediately reject malformed or invalid outputs.
- **Retry Path:** Automatically retries the request up to a maximum limit whenever validation fails, ensuring only valid data is returned.

## How to Run
1. Install the required dependency:
   ```bash
   pip install pydantic
   ```
2. Run the script:
   ```bash
   python main.py
   ```
