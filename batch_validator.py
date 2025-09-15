#!/usr/bin/env python3
"""
Batch JSON validation script
Validates all JSON files in the current directory against their spec files
"""

import os
import glob
from hook_validator import validate_json_file, format_validation_report


def find_json_files(directory: str = ".") -> list:
    """Find all JSON files in the specified directory."""
    pattern = os.path.join(directory, "*.json")
    return glob.glob(pattern)


def validate_all_json_files(directory: str = ".") -> dict:
    """Validate all JSON files in the directory."""
    json_files = find_json_files(directory)
    results = {
        "total_files": len(json_files),
        "passed": 0,
        "failed": 0,
        "missing_specs": 0,
        "details": []
    }
    
    for json_file in json_files:
        result = validate_json_file(json_file)
        results["details"].append(result)
        
        if not result["exists"]["spec"]:
            results["missing_specs"] += 1
        elif result["validation"]["is_valid"]:
            results["passed"] += 1
        else:
            results["failed"] += 1
    
    return results


def format_batch_report(results: dict) -> str:
    """Format batch validation results into a comprehensive report."""
    report = []
    report.append("🚀 Batch JSON Validation Report")
    report.append("=" * 50)
    report.append(f"📊 Summary:")
    report.append(f"  • Total JSON files: {results['total_files']}")
    report.append(f"  • ✅ Passed: {results['passed']}")
    report.append(f"  • ❌ Failed: {results['failed']}")
    report.append(f"  • ⚠️  Missing specs: {results['missing_specs']}")
    report.append("")
    
    if results["total_files"] == 0:
        report.append("No JSON files found in the current directory.")
        return "\n".join(report)
    
    # Group results by status
    passed_files = []
    failed_files = []
    missing_spec_files = []
    
    for detail in results["details"]:
        if not detail["exists"]["spec"]:
            missing_spec_files.append(detail)
        elif detail["validation"]["is_valid"]:
            passed_files.append(detail)
        else:
            failed_files.append(detail)
    
    # Report passed files
    if passed_files:
        report.append("✅ PASSED FILES:")
        for detail in passed_files:
            report.append(f"  • {detail['json_file']}")
        report.append("")
    
    # Report failed files with details
    if failed_files:
        report.append("❌ FAILED FILES:")
        for detail in failed_files:
            report.append(f"  • {detail['json_file']}")
            for error in detail["validation"]["errors"]:
                report.append(f"    - {error}")
        report.append("")
    
    # Report missing spec files
    if missing_spec_files:
        report.append("⚠️  FILES MISSING SPEC FILES:")
        for detail in missing_spec_files:
            report.append(f"  • {detail['json_file']} (needs {detail['spec_file']})")
        report.append("")
        report.append("💡 Tip: Create .spec files with natural language validation rules!")
    
    return "\n".join(report)


def main():
    """Main function for batch validation."""
    print("Starting batch JSON validation...")
    results = validate_all_json_files()
    report = format_batch_report(results)
    print(report)
    
    # Exit with error code if any validations failed
    if results["failed"] > 0:
        exit(1)


if __name__ == "__main__":
    main()