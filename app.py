"""
Portfolio Website Backend - Flask Application
A simple backend to handle contact form submissions and serve portfolio data
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)

# In-memory storage for demo (replace with database in production)
messages_storage = []

# Portfolio data
PORTFOLIO_DATA = {
    "name": "Sudharsan U",
    "title": "Full Stack Developer",
    "email": "ssudharsan657@gmail.com",
    "phone": "6384315094",
    "summary": "Aspiring Full Stack Developer with hands-on experience in building dynamic and responsive web applications.",
    "skills": {
        "frontend": ["HTML5", "CSS3", "JavaScript", "React.js"],
        "backend": ["Python", "Node.js", "Express", "REST APIs"],
        "database": ["MySQL", "MongoDB"],
        "tools": ["GitHub", "VS Code", "Docker", "Google Analytics"]
    },
    "projects": [
        {
            "id": 1,
            "title": "Aircraft Black Box Data Management System",
            "description": "Full-stack system for managing aircraft sensor data with real-time analytics",
            "technologies": ["Node.js", "React", "MySQL", "Chart.js"],
            "type": "Final Year Project"
        },
        {
            "id": 2,
            "title": "E-Commerce Web Application",
            "description": "Full-stack e-commerce platform with shopping cart and user authentication",
            "technologies": ["HTML/CSS", "JavaScript", "Node.js", "MySQL"],
            "type": "Naan Mudhalvan"
        },
        {
            "id": 3,
            "title": "Digital Marketing Campaigns",
            "description": "Executed digital marketing strategy with SEO and social media optimization",
            "technologies": ["SEO", "Analytics", "Content Marketing"],
            "type": "Internship"
        }
    ]
}

# Routes

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        "message": "Welcome to Sudharsan's Portfolio API",
        "version": "1.0",
        "endpoints": {
            "portfolio": "/api/portfolio",
            "skills": "/api/skills",
            "projects": "/api/projects",
            "contact": "/api/contact (POST)"
        }
    })

@app.route('/api/portfolio', methods=['GET'])
def get_portfolio():
    """Get complete portfolio data"""
    return jsonify(PORTFOLIO_DATA)

@app.route('/api/skills', methods=['GET'])
def get_skills():
    """Get skills data"""
    return jsonify(PORTFOLIO_DATA["skills"])

@app.route('/api/projects', methods=['GET'])
def get_projects():
    """Get projects data"""
    return jsonify(PORTFOLIO_DATA["projects"])

@app.route('/api/projects/<int:project_id>', methods=['GET'])
def get_project(project_id):
    """Get specific project by ID"""
    project = next((p for p in PORTFOLIO_DATA["projects"] if p["id"] == project_id), None)
    if project:
        return jsonify(project)
    return jsonify({"error": "Project not found"}), 404

@app.route('/api/contact', methods=['POST'])
def contact_form():
    """
    Handle contact form submission
    Expected JSON: {
        "name": "Your Name",
        "email": "your@email.com",
        "subject": "Subject",
        "message": "Your message"
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'subject', 'message']
        if not all(field in data for field in required_fields):
            return jsonify({
                "success": False,
                "error": "Missing required fields: name, email, subject, message"
            }), 400
        
        # Validate email format
        if '@' not in data['email']:
            return jsonify({
                "success": False,
                "error": "Invalid email format"
            }), 400
        
        # Store message
        message = {
            "id": len(messages_storage) + 1,
            "name": data['name'],
            "email": data['email'],
            "subject": data['subject'],
            "message": data['message'],
            "timestamp": datetime.now().isoformat(),
            "read": False
        }
        
        messages_storage.append(message)
        
        # Here you would typically:
        # 1. Send email to admin
        # 2. Send confirmation email to user
        # 3. Save to database
        
        return jsonify({
            "success": True,
            "message": "Your message has been received! I'll get back to you soon.",
            "message_id": message['id']
        }), 201
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/messages', methods=['GET'])
def get_messages():
    """Get all contact messages (for admin panel)"""
    return jsonify(messages_storage)

@app.route('/api/messages/<int:message_id>', methods=['GET'])
def get_message(message_id):
    """Get specific message by ID"""
    message = next((m for m in messages_storage if m["id"] == message_id), None)
    if message:
        message['read'] = True
        return jsonify(message)
    return jsonify({"error": "Message not found"}), 404

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get portfolio statistics"""
    return jsonify({
        "total_projects": len(PORTFOLIO_DATA["projects"]),
        "total_messages": len(messages_storage),
        "unread_messages": len([m for m in messages_storage if not m['read']]),
        "total_skills": sum(len(v) for v in PORTFOLIO_DATA["skills"].values())
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Development server
    app.run(debug=True, host='0.0.0.0', port=5000)
