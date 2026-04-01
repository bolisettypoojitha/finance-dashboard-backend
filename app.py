
from flask import Flask, jsonify
from models import db
from routes.users import user_bp
from routes.records import record_bp
from routes.dashboard import dashboard_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///finance.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return """
    <html>
        <head>
            <title>Finance API Explorer</title>
            <style>
                body { font-family: sans-serif; max-width: 800px; margin: 40px auto; line-height: 1.6; padding: 0 20px; background: #f4f7f6; }
                .card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }
                h1 { color: #2c3e50; }
                code { background: #eee; padding: 2px 5px; border-radius: 3px; }
                .endpoint { margin-bottom: 10px; border-left: 4px solid #3498db; padding-left: 15px; }
                .role { font-weight: bold; color: #e67e22; }
                .footer { font-size: 0.9em; color: #7f8c8d; text-align: center; margin-top: 40px; }
            </style>
        </head>
        <body>
            <h1>💰 Finance Dashboard API</h1>
            <div class="card">
                <p>Welcome! This is a mock backend. To test the endpoints, you need to send a <code>role</code> header.</p>
                <p><strong>Auth Method:</strong> Mock headers (<code>role</code> and <code>email</code>).</p>
            </div>

            <div class="card">
                <h3>Available Endpoints</h3>
                <div class="endpoint">
                    <strong>GET /users</strong> - <span class="role">Admin Only</span><br>
                    <small>List all users and their status.</small>
                </div>
                <div class="endpoint">
                    <strong>GET /records</strong> - <span class="role">Admin, Analyst, Viewer</span><br>
                    <small>List financial transactions. Supports filtering: <code>?type=income</code>, <code>?category=Salary</code>, <code>?q=keyword</code>.</small>
                </div>
                <div class="endpoint">
                    <strong>GET /dashboard/summary</strong> - <span class="role">Admin, Analyst</span><br>
                    <small>Get aggregated totals, trends, and recent activity.</small>
                </div>
            </div>

            <div class="card">
                <h3>Quick Test (via Curl)</h3>
                <pre style="background: #2c3e50; color: #ecf0f1; padding: 15px; border-radius: 5px; overflow-x: auto;">
curl -H "role: admin" http://127.0.0.1:5000/dashboard/summary</pre>
            </div>

            <div class="footer">
                Built with Flask & SQLAlchemy for the Finance Assignment.
            </div>
        </body>
    </html>
    """

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        "error": "Endpoint not found",
        "message": "Please check the available endpoints at the root (/) route."
    }), 404

app.register_blueprint(user_bp)
app.register_blueprint(record_bp)
app.register_blueprint(dashboard_bp)

if __name__ == "__main__":
    app.run(debug=True)
