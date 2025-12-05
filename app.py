#!/usr/bin/env python3
"""
Interactive Python Tutorial Web Application
"""
from flask import Flask, render_template, request, jsonify
import subprocess
import sys
import io
import contextlib

app = Flask(__name__)

# Lesson metadata
LESSONS = [
    {
        "id": 1,
        "title": "Basics",
        "description": "Syntax, types, and control flow",
        "file": "lesson_01_basics.py"
    },
    {
        "id": 2,
        "title": "Object-Oriented Programming",
        "description": "Classes and objects (comparing Java vs Python)",
        "file": "lesson_02_oop.py"
    },
    {
        "id": 3,
        "title": "Collections",
        "description": "Lists, dicts, sets, and comprehensions",
        "file": "lesson_03_collections.py"
    },
    {
        "id": 4,
        "title": "Functions",
        "description": "First-class functions, lambdas, decorators",
        "file": "lesson_04_functions.py"
    },
    {
        "id": 5,
        "title": "Modules & Packages",
        "description": "Imports, file I/O, and exception handling",
        "file": "lesson_05_modules.py"
    },
    {
        "id": 6,
        "title": "Advanced Features",
        "description": "Generators, context managers, and more",
        "file": "lesson_06_advanced.py"
    }
]

@app.route('/')
def index():
    """Home page with lesson list"""
    return render_template('index.html', lessons=LESSONS)

@app.route('/lesson/<int:lesson_id>')
def lesson(lesson_id):
    """Display a specific lesson"""
    lesson_data = next((l for l in LESSONS if l['id'] == lesson_id), None)
    if not lesson_data:
        return "Lesson not found", 404
    
    # Read lesson file content
    with open(lesson_data['file'], 'r') as f:
        content = f.read()
    
    return render_template('lesson.html', lesson=lesson_data, content=content, lessons=LESSONS)

@app.route('/run', methods=['POST'])
def run_code():
    """Execute Python code and return output"""
    try:
        # Get code from request
        if not request.is_json:
            return jsonify({
                'success': False,
                'output': '',
                'error': 'Request must be JSON'
            }), 400
        
        code = request.json.get('code', '')
        
        if not code:
            return jsonify({
                'success': False,
                'output': '',
                'error': 'No code provided'
            }), 400
        
        # Capture stdout and stderr
        output_buffer = io.StringIO()
        error_buffer = io.StringIO()
        
        try:
            # Redirect stdout and stderr
            with contextlib.redirect_stdout(output_buffer), contextlib.redirect_stderr(error_buffer):
                # Execute the code in a clean namespace
                namespace = {'__name__': '__main__'}
                exec(code, namespace)
            
            output = output_buffer.getvalue()
            error = error_buffer.getvalue()
            
            return jsonify({
                'success': True,
                'output': output if output else 'Code executed successfully (no output)',
                'error': error
            })
        except Exception as e:
            import traceback
            return jsonify({
                'success': False,
                'output': output_buffer.getvalue(),
                'error': f"{type(e).__name__}: {str(e)}\n\n{traceback.format_exc()}"
            })
    except Exception as e:
        # Catch any other errors (like JSON parsing errors)
        return jsonify({
            'success': False,
            'output': '',
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/reference')
def reference():
    """Quick reference page"""
    import markdown
    with open('quick_reference.md', 'r') as f:
        md_content = f.read()
    html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
    return render_template('reference.html', content=html_content)

if __name__ == '__main__':
    print("=" * 50)
    print("Python Tutorial Server Starting...")
    print("=" * 50)
    print("\nOpen your browser and go to:")
    print("  http://localhost:5001")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5001)
