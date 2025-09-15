import re
from typing import Dict, List, Tuple, Any, Union


def validate_data(data: dict, spec: str) -> Tuple[bool, List[str]]:
    """
    Validates a JSON data object against a natural language specification.
    
    Args:
        data: Dictionary representing the JSON object to validate
        spec: Natural language string describing validation rules
        
    Returns:
        Tuple of (is_valid: bool, errors: List[str])
    """
    errors = []
    
    # Check if spec is empty or whitespace only
    if not spec or not spec.strip():
        errors.append("Validation specification cannot be empty")
        return False, errors
    
    # Split spec into individual rules (sentences)
    rules = [rule.strip() for rule in spec.split('.') if rule.strip()]
    
    # If no valid rules found after splitting
    if not rules:
        errors.append("No valid validation rules found in specification")
        return False, errors
    
    processed_rules = 0
    
    for rule in rules:
        rule_lower = rule.lower()
        
        # Extract field name from the rule
        field_name = _extract_field_name(rule_lower)
        if not field_name:
            # If we can't extract a field name, this might not be a valid rule
            continue
            
        # Check if field exists in data
        if field_name not in data:
            errors.append(f"Missing required field: '{field_name}'")
            processed_rules += 1
            continue
            
        field_value = data[field_name]
        
        # Validate based on rule type
        rule_processed = False
        
        if 'string' in rule_lower:
            if not isinstance(field_value, str):
                errors.append(f"Field '{field_name}' must be a string, got {type(field_value).__name__}")
            rule_processed = True
                
        elif 'number' in rule_lower or 'between' in rule_lower:
            if not isinstance(field_value, (int, float)):
                errors.append(f"Field '{field_name}' must be a number, got {type(field_value).__name__}")
            else:
                # Check for range constraints
                range_error = _validate_number_range(field_name, field_value, rule_lower)
                if range_error:
                    errors.append(range_error)
            rule_processed = True
                    
        elif 'boolean' in rule_lower:
            if not isinstance(field_value, bool):
                errors.append(f"Field '{field_name}' must be a boolean, got {type(field_value).__name__}")
            rule_processed = True
                
        elif 'email' in rule_lower:
            if not isinstance(field_value, str):
                errors.append(f"Field '{field_name}' must be a string for email validation, got {type(field_value).__name__}")
            else:
                if not _is_valid_email(field_value):
                    errors.append(f"Field '{field_name}' must be a valid email address")
            rule_processed = True
        
        if rule_processed:
            processed_rules += 1
    
    # If we found rules but couldn't process any of them, that's an error
    if len(rules) > 0 and processed_rules == 0:
        errors.append("No recognizable validation patterns found in specification. Use patterns like 'field X must be a string' or 'field Y must be a number between A and B'")
    
    is_valid = len(errors) == 0
    return is_valid, errors


def _extract_field_name(rule: str) -> str:
    """Extract field name from a validation rule."""
    # Look for patterns like 'field 'name'' or "field 'age'" or 'name' field
    patterns = [
        r"field\s+['\"]([^'\"]+)['\"]",  # field 'name'
        r"['\"]([^'\"]+)['\"].*field",   # 'name' field
        r"['\"]([^'\"]+)['\"]"           # just 'name'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, rule)
        if match:
            return match.group(1)
    
    return ""


def _validate_number_range(field_name: str, value: Union[int, float], rule: str) -> str:
    """Validate number is within specified range."""
    # Look for "between X and Y" pattern
    between_match = re.search(r'between\s+(\d+(?:\.\d+)?)\s+and\s+(\d+(?:\.\d+)?)', rule)
    if between_match:
        min_val = float(between_match.group(1))
        max_val = float(between_match.group(2))
        
        if not (min_val <= value <= max_val):
            return f"Field '{field_name}' must be between {min_val} and {max_val}, got {value}"
    
    return ""


def _is_valid_email(email: str) -> bool:
    """Basic email validation using regex."""
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(email_pattern, email))