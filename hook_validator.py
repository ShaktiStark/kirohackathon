#!/usr/bin/env python3
"""
Hook execution script for JSON validation
This script is called by the Kiro agent hook when JSON files are saved
"""

import json
import os
import sys
from json_validator import validate_data


def validate_json_file(json_file_path: str) -> dict:
    """
    Validate a JSON file against its corresponding spec file.
    
    Args:
        json_file_path: Path to the JSON file to validate
        
    Returns:
        Dictionary with validation results
    """
    # Determine spec file path
    base_name = os.path.splitext(json_file_path)[0]
    spec_file_path = f"{base_name}.spec"
    
    result = {
        "json_file": json_file_path,
        "spec_file": spec_file_path,
        "exists": {
            "json": os.path.exists(json_file_path),
            "spec": os.path.exists(spec_file_path)
        },
        "validation": {
            "is_valid": False,
            "errors": []
        }
    }
    
    # Check if files exist
    if not result["exists"]["json"]:
        result["validation"]["errors"].append(f"JSON file not found: {json_file_path}")
        return result
    
    if not result["exists"]["spec"]:
        result["validation"]["errors"].append(f"Spec file not found: {spec_file_path}")
        return result
    
    try:
        # Load JSON data
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Load specification
        with open(spec_file_path, 'r', encoding='utf-8') as f:
            spec = f.read().strip()
        
        # Perform validation
        is_valid, errors = validate_data(data, spec)
        result["validation"]["is_valid"] = is_valid
        result["validation"]["errors"] = errors
        
    except json.JSONDecodeError as e:
        result["validation"]["errors"].append(f"Invalid JSON format: {str(e)}")
    except Exception as e:
        result["validation"]["errors"].append(f"Validation error: {str(e)}")
    
    return result


def format_validation_report(result: dict) -> str:
    """Format validation results into a readable report."""
    report = []
    report.append("🔍 JSON Validation Report")
    report.append("=" * 40)
    report.append(f"📄 JSON File: {result['json_file']}")
    report.append(f"📋 Spec File: {result['spec_file']}")
    report.append("")
    
    if not result["exists"]["json"]:
        report.append("❌ JSON file not found!")
        return "\n".join(report)
    
    if not result["exists"]["spec"]:
        report.append("⚠️  Spec file not found!")
        report.append("💡 Consider creating a specification file to define validation rules.")
        return "\n".join(report)
    
    if result["validation"]["is_valid"]:
        report.append("✅ Validation PASSED")
        report.append("🎉 All validation rules satisfied!")
    else:
        report.append("❌ Validation FAILED")
        report.append("📝 Errors found:")
        for error in result["validation"]["errors"]:
            report.append(f"  • {error}")
    
    return "\n".join(report)


def main():
    """Main function for command line usage."""
    if len(sys.argv) != 2:
        print("Usage: python hook_validator.py <json_file_path>")
        sys.exit(1)
    
    json_file_path = sys.argv[1]
    result = validate_json_file(json_file_path)
    report = format_validation_report(result)
    
    print(report)
    
    # Exit with error code if validation failed
    if not result["validation"]["is_valid"]:
        sys.exit(1)


if __name__ == "__main__":
    main()