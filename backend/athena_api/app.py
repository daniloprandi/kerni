from flask import Flask 
from routes import athena_routes

app = Flask(__name__)

app.register_blueprint(athena_routes)

if __name__ == "__main__": 
  app.run(host="0.0.0.0", port=6999,debug=True)