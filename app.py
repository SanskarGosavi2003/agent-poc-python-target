import os
import subprocess
import pickle
import yaml
from flask import Flask, request, render_template_string, jsonify, send_file
import requests
from database import Database
from utils import generate_report, validate_user, hash_password
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = Database()

# Home page with template injection vulnerability
@app.route('/')
def home():
    username = request.args.get('name', 'Guest')
    # VULNERABILITY: Template injection - user input directly in template
    template = f'''
    <html>
        <head><title>Vulnerable Python App</title></head>
        <body style="font-family: sans-serif; padding: 20px;">
            <h1>Welcome {username}!</h1>
            <p>This is a deliberately vulnerable Flask application for testing.</p>
            <hr>
            <h2>Available Endpoints:</h2>
            <ul>
                <li><a href="/users">View Users</a></li>
                <li><a href="/search?query=admin">Search Users</a></li>
                <li><a href="/execute?cmd=ls">Execute Command</a></li>
                <li><a href="/api/user/1">API User Info</a></li>
                <li><a href="/download?file=config.txt">Download File</a></li>
                <li><a href="/fetch?url=http://example.com">Fetch URL</a></li>
                <li><a href="/report/generate">Generate Report</a></li>
            </ul>
        </body>
    </html>
    '''
    return render_template_string(template)

# SQL Injection vulnerability
@app.route('/search')
def search():
    query = request.args.get('query', '')
    # VULNERABILITY: SQL injection - unsanitized user input in query
    results = db.search_users(query)
    return jsonify({'results': results})

# Command Injection vulnerability
@app.route('/execute')
def execute_command():
    cmd = request.args.get('cmd', 'echo "No command"')
    # VULNERABILITY: Command injection - user input directly in shell command
    try:
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT)
        return jsonify({'output': output.decode('utf-8')})
    except Exception as e:
        return jsonify({'error': str(e)})

# Path Traversal vulnerability
@app.route('/download')
def download_file():
    filename = request.args.get('file', '')
    # VULNERABILITY: Path traversal - no validation of file path
    file_path = os.path.join('/tmp', filename)
    try:
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)})

# SSRF vulnerability
@app.route('/fetch')
def fetch_url():
    url = request.args.get('url', '')
    # VULNERABILITY: SSRF - no validation of URL
    try:
        response = requests.get(url)
        return jsonify({'content': response.text, 'status': response.status_code})
    except Exception as e:
        return jsonify({'error': str(e)})

# Insecure Deserialization vulnerability
@app.route('/api/restore', methods=['POST'])
def restore_data():
    data = request.data
    # VULNERABILITY: Insecure deserialization - unpickling untrusted data
    try:
        obj = pickle.loads(data)
        return jsonify({'message': 'Data restored', 'data': str(obj)})
    except Exception as e:
        return jsonify({'error': str(e)})

# YAML Deserialization vulnerability
@app.route('/config/load', methods=['POST'])
def load_config():
    yaml_data = request.data.decode('utf-8')
    # VULNERABILITY: YAML deserialization with unsafe loader
    try:
        config = yaml.load(yaml_data, Loader=yaml.Loader)
        return jsonify({'config': str(config)})
    except Exception as e:
        return jsonify({'error': str(e)})

# Hardcoded credentials vulnerability
@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    username = request.json.get('username')
    password = request.json.get('password')
    # VULNERABILITY: Hardcoded credentials
    if username == 'admin' and password == 'admin123':
        return jsonify({'token': 'secret-admin-token-12345', 'message': 'Login successful'})
    return jsonify({'error': 'Invalid credentials'}), 401

# Information disclosure vulnerability
@app.route('/api/debug')
def debug_info():
    # VULNERABILITY: Exposes sensitive system information
    return jsonify({
        'environment': dict(os.environ),
        'current_user': os.getlogin(),
        'cwd': os.getcwd(),
        'python_path': os.sys.path,
        'app_config': str(app.config)
    })

# Weak cryptography
@app.route('/api/user/create', methods=['POST'])
def create_user():
    username = request.json.get('username')
    password = request.json.get('password')
    # VULNERABILITY: Weak password hashing (uses custom weak implementation)
    hashed = hash_password(password)
    user_id = db.create_user(username, hashed)
    return jsonify({'user_id': user_id, 'message': 'User created'})

# Missing authentication
@app.route('/api/users/all')
def get_all_users():
    # VULNERABILITY: No authentication required for sensitive data
    users = db.get_all_users()
    return jsonify({'users': users})

# XSS vulnerability
@app.route('/comment')
def add_comment():
    comment = request.args.get('text', '')
    # VULNERABILITY: XSS - user input rendered without escaping
    html = f'''
    <html>
        <body>
            <h2>Your comment:</h2>
            <div>{comment}</div>
            <a href="/">Back to home</a>
        </body>
    </html>
    '''
    return html

# User profile with SQL injection
@app.route('/api/user/<user_id>')
def get_user(user_id):
    # VULNERABILITY: SQL injection in user_id parameter
    user = db.get_user_by_id(user_id)
    return jsonify({'user': user})

# Report generation with potential RCE
@app.route('/report/generate')
def generate_user_report():
    report_type = request.args.get('type', 'summary')
    # VULNERABILITY: Potential code injection in report generation
    report = generate_report(report_type)
    return jsonify({'report': report})

# File upload without validation
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['file']
    # VULNERABILITY: No file type validation, arbitrary file upload
    filename = file.filename
    file.save(os.path.join('/tmp/uploads', filename))
    return jsonify({'message': f'File {filename} uploaded successfully'})

# List users endpoint
@app.route('/users')
def list_users():
    users = db.get_all_users()
    html = '<html><body><h1>Users</h1><ul>'
    for user in users:
        html += f'<li>{user["username"]} - {user["email"]}</li>'
    html += '</ul><a href="/">Back</a></body></html>'
    return html

if __name__ == '__main__':
    # VULNERABILITY: Debug mode enabled in production
    app.run(host='0.0.0.0', port=5000, debug=True)
