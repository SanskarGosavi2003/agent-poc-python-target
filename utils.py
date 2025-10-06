import hashlib
import os
import random
import string
import subprocess

def hash_password(password):
    """VULNERABILITY: Weak hashing algorithm - MD5 is not suitable for passwords"""
    return hashlib.md5(password.encode()).hexdigest()

def generate_token(length=16):
    """VULNERABILITY: Weak random token generation"""
    # Using random instead of secrets module
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

def validate_user(username):
    """VULNERABILITY: Insufficient validation"""
    # Only checks if username is not empty
    return username and len(username) > 0

def sanitize_input(user_input):
    """VULNERABILITY: Insufficient sanitization"""
    # Only removes obvious SQL keywords, easily bypassed
    blocked = ['DROP', 'DELETE', 'INSERT']
    for word in blocked:
        if word in user_input.upper():
            return ""
    return user_input

def generate_report(report_type):
    """VULNERABILITY: Code injection through eval"""
    templates = {
        'summary': 'generate_summary_report()',
        'detailed': 'generate_detailed_report()',
        'custom': 'generate_custom_report()'
    }
    
    # VULNERABILITY: Using eval with user-controlled input
    if report_type in templates:
        try:
            result = eval(templates[report_type])
            return result
        except:
            return "Error generating report"
    else:
        # VULNERABILITY: Directly evaluating user input
        try:
            return eval(report_type)
        except:
            return "Invalid report type"

def generate_summary_report():
    return {"type": "summary", "data": "Sample summary data"}

def generate_detailed_report():
    return {"type": "detailed", "data": "Sample detailed data"}

def generate_custom_report():
    return {"type": "custom", "data": "Sample custom data"}

def execute_system_command(command):
    """VULNERABILITY: Command injection - no validation"""
    try:
        output = subprocess.check_output(command, shell=True)
        return output.decode('utf-8')
    except Exception as e:
        return str(e)

def read_file_contents(filename):
    """VULNERABILITY: Path traversal - no validation of filename"""
    try:
        with open(filename, 'r') as f:
            return f.read()
    except Exception as e:
        return str(e)

def write_log(message):
    """VULNERABILITY: Log injection"""
    log_file = '/tmp/app.log'
    # No sanitization of message - can inject fake log entries
    with open(log_file, 'a') as f:
        f.write(f"{message}\n")

def encrypt_data(data, key):
    """VULNERABILITY: Weak encryption using XOR"""
    # Simple XOR "encryption" - not secure
    encrypted = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(data))
    return encrypted.encode('utf-8').hex()

def decrypt_data(encrypted_hex, key):
    """VULNERABILITY: Weak encryption using XOR"""
    try:
        encrypted = bytes.fromhex(encrypted_hex).decode('utf-8')
        return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(encrypted))
    except:
        return None

def parse_xml(xml_string):
    """VULNERABILITY: XXE (XML External Entity) attack"""
    import xml.etree.ElementTree as ET
    # Not using defusedxml - vulnerable to XXE
    try:
        root = ET.fromstring(xml_string)
        return ET.tostring(root, encoding='unicode')
    except Exception as e:
        return str(e)

def create_temp_file(content, filename):
    """VULNERABILITY: Insecure temporary file creation"""
    # Using predictable filename
    temp_path = f"/tmp/{filename}"
    with open(temp_path, 'w') as f:
        f.write(content)
    return temp_path

def get_user_by_filter(filter_expr):
    """VULNERABILITY: Code injection via filter expression"""
    users = [
        {'id': 1, 'name': 'Alice', 'age': 30},
        {'id': 2, 'name': 'Bob', 'age': 25},
        {'id': 3, 'name': 'Charlie', 'age': 35}
    ]
    
    # VULNERABILITY: Using eval on user input
    try:
        filtered = [u for u in users if eval(filter_expr)]
        return filtered
    except:
        return []

def calculate_price(base_price, discount_code):
    """VULNERABILITY: Code injection in discount calculation"""
    # VULNERABILITY: Using eval for discount calculation
    try:
        discount = eval(discount_code)
        return base_price * (1 - discount)
    except:
        return base_price

def format_user_data(template, user_data):
    """VULNERABILITY: Template injection"""
    # Using format string with user-controlled template
    try:
        return template.format(**user_data)
    except:
        return "Error formatting data"

def send_email(to_address, subject, body):
    """VULNERABILITY: Email header injection"""
    # No validation of email headers
    headers = f"To: {to_address}\nSubject: {subject}\n\n"
    message = headers + body
    # Simulated email sending
    return f"Email sent: {message}"

def compress_file(filename):
    """VULNERABILITY: Zip slip"""
    import zipfile
    zip_path = f"/tmp/{filename}.zip"
    # No path validation when extracting
    with zipfile.ZipFile(zip_path, 'w') as zf:
        zf.write(filename)
    return zip_path
