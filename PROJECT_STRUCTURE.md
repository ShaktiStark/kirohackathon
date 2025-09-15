# JSON Validator Project Structure

```
json-validator/
├── .kiro/
│   └── hooks/
│       ├── json-validator.json          # Auto-validation hook (on file save)
│       └── manual-json-validator.json   # Manual batch validation hook
├── .vscode/                             # VS Code settings
├── __pycache__/                         # Python cache files
├── json_validator.py                    # Core validation function
├── hook_validator.py                    # Single file validation script
├── batch_validator.py                   # Batch validation script
├── test_validator.py                    # Test suite
├── demo.py                              # Interactive demo
├── sample_user.json                     # Valid JSON example
├── sample_user.spec                     # Corresponding spec file
├── invalid_user.json                    # Invalid JSON example
├── invalid_user.spec                    # Corresponding spec file
├── README.md                            # Main documentation
└── PROJECT_STRUCTURE.md                 # This file
```

## Key Components

### Core Validation
- **json_validator.py**: Main validation logic with `validate_data()` function
- **test_validator.py**: Comprehensive test cases
- **demo.py**: Interactive demonstration

### Agent Hooks
- **.kiro/hooks/json-validator.json**: Automatic validation on file save
- **.kiro/hooks/manual-json-validator.json**: Manual batch validation
- **hook_validator.py**: Single file validation with reporting
- **batch_validator.py**: Workspace-wide validation

### Examples
- **sample_user.json + sample_user.spec**: Valid data example
- **invalid_user.json + invalid_user.spec**: Invalid data example

## Workflow

1. **Development**: Write JSON files with corresponding `.spec` files
2. **Automatic Validation**: Kiro hook validates on save
3. **Manual Validation**: Use batch validation button for full workspace check
4. **Error Reporting**: Clear, actionable validation messages

## Hackathon Features Demonstrated

- ✅ **Spec-driven development**: Natural language specifications drive validation
- ✅ **Agent hooks**: Automated workflows triggered by file events
- ✅ **Error reporting**: Comprehensive validation feedback
- ✅ **Batch processing**: Workspace-wide validation capabilities
- ✅ **Standard libraries**: Pure Python implementation