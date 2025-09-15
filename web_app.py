#!/usr/bin/env python3
"""
Web UI for JSON Validator
A beautiful Flask web application for validating JSON against natural language specs
"""

from flask import Flask, render_template, request, jsonify
import json
import os
from json_validator import validate_data

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main UI page."""
    return render_template('index.html')

@app.route('/validate', methods=['POST'])
def validate_json():
    """API endpoint for JSON validation."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data received'
            })
        
        # Extract JSON data and spec from request
        json_data = data.get('jsonData')
        spec_text = data.get('specText', '').strip()
        

        
        # Check for empty or missing data
        if json_data is None:
            return jsonify({
                'success': False,
                'error': 'JSON data is required'
            })
            
        if not spec_text:
            return jsonify({
                'success': False,
                'error': 'Validation specification is required'
            })
        
        # Check if json_data is actually a dictionary
        if not isinstance(json_data, dict):
            return jsonify({
                'success': False,
                'error': f'JSON data must be an object (enclosed in curly braces {{}}) not {type(json_data).__name__}. Example: {{"name": "value"}}'
            })
        
        # Perform validation
        is_valid, errors = validate_data(json_data, spec_text)
        
        return jsonify({
            'success': True,
            'isValid': is_valid,
            'errors': errors,
            'message': 'Validation completed successfully'
        })
        
    except json.JSONDecodeError as e:
        return jsonify({
            'success': False,
            'error': f'Invalid JSON format: {str(e)}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Validation error: {str(e)}'
        })

@app.route('/examples')
def get_examples():
    """API endpoint to get example data."""
    examples = {
        'userProfile': {
            'name': 'User Profile Validation',
            'jsonData': {
                "name": "Alice Johnson",
                "age": 28,
                "email": "alice@company.com",
                "is_active": True,
                "role": "Developer"
            },
            'specText': """The data must have a field 'name' which is a string.
The field 'age' must be a number between 18 and 65.
The 'email' field should be a valid email address.
The field 'is_active' must be a boolean.
The data must have a field 'role' which is a string."""
        },
        'product': {
            'name': 'Product Validation',
            'jsonData': {
                "title": "Wireless Headphones",
                "price": 99.99,
                "category": "Electronics",
                "in_stock": True,
                "rating": 4.5
            },
            'specText': """The data must have a field 'title' which is a string.
The field 'price' must be a number between 0 and 10000.
The data must have a field 'category' which is a string.
The field 'in_stock' must be a boolean.
The field 'rating' must be a number between 1 and 5."""
        }
    }
    
    return jsonify(examples)

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("🚀 Starting JSON Validator Web UI...")
    print("📱 Open your browser to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)