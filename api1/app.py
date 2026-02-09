from flask import Flask
from flask_migrate import Migrate
from API.login import auth_bp
from models.users import db
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:root@localhost:3306/apis"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

app.register_blueprint(auth_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
