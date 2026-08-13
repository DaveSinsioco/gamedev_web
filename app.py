import os
import json
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-fallback-not-for-prod')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/projects')
def api_projects():
    projects_path = os.path.join(app.root_path, 'data', 'projects.json')
    try:
        with open(projects_path, 'r', encoding='utf-8') as file:
            projects = json.load(file)
    except FileNotFoundError:
        return jsonify({'error': 'Projects data file not found.'}), 500
    return jsonify(projects)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    # Form handling logic placeholder
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True)