#!/usr/bin/env python3
"""
SafeRoute Navigator v2.0
A comprehensive road safety navigation system with AI-powered risk prediction.

Features:
- Real-time route optimization with safety scoring
- Dynamic hotspot detection and avoidance
- Weather-aware risk assessment
- ML-powered incident prediction
- Zero external API dependencies (demo data only)
"""

import os
import sys
import logging
from flask import Flask, render_template, jsonify, redirect, url_for
from flask_cors import CORS
from datetime import datetime, timedelta

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = 'saferoute-navigator-v2-secure-key-2024'
    app.config['DEBUG'] = True
    app.config['ENV'] = 'development'
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)  # 24 hour sessions
    
    # Enable CORS for API endpoints
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Register error handlers
    @app.errorhandler(404)
    def not_found(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f"Internal server error: {error}")
        return render_template('errors/500.html'), 500
    
    @app.errorhandler(Exception)
    def handle_exception(e):
        logger.error(f"Unhandled exception: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'An unexpected error occurred',
            'timestamp': datetime.utcnow().isoformat()
        }), 500
    
    # Main routes
    @app.route('/')
    def index():
        """Landing page."""
        return render_template('index.html')
    
    @app.route('/map')
    def map_view():
        """Interactive map interface."""
        return render_template('map.html')
    
    @app.route('/analytics')
    def analytics():
        """Risk analytics dashboard."""
        return render_template('analytics.html')
    
    @app.route('/about')
    def about():
        """About page."""
        return render_template('about.html')
    
    @app.route('/login')
    def login_page():
        """Login page."""
        return render_template('login.html')
    
    @app.route('/signup')
    def signup_page():
        """Signup page."""
        return render_template('signup.html')
    
    @app.route('/dashboard')
    def dashboard():
        """User dashboard."""
        return render_template('dashboard.html')
    
    @app.route('/admin')
    def admin_panel():
        """Admin panel."""
        return render_template('admin.html')
    
    @app.route('/settings')
    def settings():
        """User settings page."""
        return render_template('settings.html')
    
    @app.route('/profile')
    def profile():
        """User profile page."""
        return render_template('profile.html')
    
    @app.route('/help')
    def help_page():
        """Help and support page."""
        return render_template('help.html')
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        """System health check."""
        return jsonify({
            'status': 'healthy',
            'version': '2.0.0',
            'timestamp': datetime.utcnow().isoformat(),
            'services': {
                'route_service': 'operational',
                'hotspot_service': 'operational', 
                'weather_service': 'operational',
                'ml_service': 'operational'
            }
        })
    
    # Register API blueprints
    try:
        from src.api import api_bp
        app.register_blueprint(api_bp, url_prefix='/api')
        logger.info("✅ API routes registered successfully")
    except ImportError as e:
        logger.error(f"❌ Failed to register API routes: {e}")
    
    return app

if __name__ == '__main__':
    # Create application
    app = create_app()
    
    # Startup information
    print("🚀 SafeRoute Navigator v2.0")
    print("=" * 50)
    print(f"Environment: {app.config['ENV']}")
    print(f"Debug mode: {app.config['DEBUG']}")
    print("Features: AI Risk Prediction, Real-time Hotspots, Weather Integration")
    print("Data Source: Demo Data (No External API Dependencies)")
    print("=" * 50)
    
    # Start the application
    try:
        app.run(
            host='127.0.0.1',
            port=5000,
            debug=True,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n👋 SafeRoute Navigator shutting down...")
        sys.exit(0)
    except Exception as e:
        logger.error(f"❌ Failed to start application: {e}")
        sys.exit(1)