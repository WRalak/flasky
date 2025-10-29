from flask import Flask
from models import db
from auth import auth_bp
from flask_migrate import Migrate
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

app.register_blueprint(auth_bp, url_prefix='/api/auth')

@app.route('/')
def home():
    return "Flask Auth API Running"

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(port=5050, debug=True)