# JSON Validator Tool

A Python tool that validates JSON data objects against natural language specifications. Created for the **Code with Kiro Hackathon** to demonstrate spec-driven development and agent hooks.

## Features

- ✅ Validates JSON data against natural language rules
- 🔍 Supports multiple data types: strings, numbers, booleans, emails
- 📏 Handles numeric range validation
- 📧 Email format validation using regex
- 🚫 Comprehensive error reporting
- 📦 Uses only standard Python libraries

## Core Function

```python
def validate_data(data: dict, spec: str) -> tuple:
    """
    Validates a JSON data object against a natural language specification.
    
    Args:
        data: Dictionary representing the JSON object to validate
        spec: Natural language string describing validation rules
        
    Returns:
        Tuple of (is_valid: bool, errors: List[str])
    """
```

## Supported Validation Rules

The tool can parse and validate these natural language patterns:

- **String fields**: `"The data must have a field 'name' which is a string."`
- **Numeric ranges**: `"The field 'age' must be a number between 18 and 30."`
- **Email validation**: `"The 'email' field should be a valid email address."`
- **Boolean fields**: `"The field 'is_available' must be a boolean."`

## Usage Examples

```python
from json_validator import validate_data

# Example data
data = {
    "name": "John Doe",
    "age": 25,
    "email": "john@example.com",
    "is_available": True
}

# Natural language specification
spec = """The data must have a field 'name' which is a string.
The field 'age' must be a number between 18 and 30.
The 'email' field should be a valid email address.
The field 'is_available' must be a boolean."""

# Validate
is_valid, errors = validate_data(data, spec)
print(f"Valid: {is_valid}")
print(f"Errors: {errors}")
```

## Files

- `json_validator.py` - Main validation function and helpers
- `test_validator.py` - Comprehensive test cases
- `demo.py` - Interactive demonstration script

## Running the Demo

```bash
python demo.py
```

## Running Tests

```bash
python test_validator.py
```

## Agent Hooks Integration

This tool includes Kiro agent hooks for automated validation workflows:

### Automatic Validation Hook
- **Trigger**: Automatically runs when any `.json` file is saved
- **Action**: Validates the saved JSON file against its corresponding `.spec` file
- **Location**: `.kiro/hooks/json-validator.json`

### Manual Batch Validation Hook
- **Trigger**: Manual button click "🔍 Validate All JSON Files"
- **Action**: Validates all JSON files in the workspace against their spec files
- **Location**: `.kiro/hooks/manual-json-validator.json`

### Hook Scripts
- `hook_validator.py` - Single file validation with detailed reporting
- `batch_validator.py` - Batch validation of all JSON files

### Specification Files
Create `.spec` files alongside your JSON files with natural language validation rules:

```
user_data.json     ← JSON file to validate
user_data.spec     ← Specification file with validation rules
```

Example spec file content:
```
The data must have a field 'name' which is a string.
The field 'age' must be a number between 18 and 65.
The 'email' field should be a valid email address.
The field 'is_active' must be a boolean.
```

## Web UI Usage

Launch the beautiful web interface:
```bash
python run_demo.py
```

Then open your browser to `http://localhost:5000` to:
- ✨ Upload JSON files or paste JSON data
- 📝 Write validation rules in natural language
- 🔍 Get instant validation results with beautiful UI
- 📋 Use pre-built examples to get started quickly

## Command Line Usage

Validate a single JSON file:
```bash
python hook_validator.py sample_user.json
```

Validate all JSON files in the current directory:
```bash
python batch_validator.py
```