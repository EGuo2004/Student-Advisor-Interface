from os import getenv
from urllib.parse import urlparse
from flask import Flask, send_from_directory
from flask_cors import CORS

from api.alerts import alerts_bp
from api.courses import courses_bp
from api.planofstudy import planofstudy_bp
from api.requirements import requirements_bp
from api.student import student_bp
from api.studentrequirements import studentrequirements_bp

app = Flask(__name__, static_url_path='', static_folder='web/static')
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(alerts_bp)
app.register_blueprint(courses_bp)
app.register_blueprint(planofstudy_bp)
app.register_blueprint(requirements_bp)
app.register_blueprint(student_bp)
app.register_blueprint(studentrequirements_bp)

@app.route("/")
@app.route("/<path:path>")
def index():
    """
    Serve front-end.
    """

    return send_from_directory('web/static', 'index.html')

if __name__ == "__main__":  
    app.run(
        host="0.0.0.0",
        debug=bool(getenv("FLASK_DEBUG")),
        port=int(getenv("FLASK_PORT", 5000)),
    )

