from flask import Flask 
from routes import tfox_routes

# instance of my flask app
app = Flask(__name__)

# app: object of our flask app
# register_blueprint: Flask method
# tfox_routes: Blueprint object to link

# ThreatFox route registration in the Flask app

app.register_blueprint(tfox_routes)

# Run Flask app
if __name__ == "__main__":  # this condition verify if app.py is run directly
  app.run(host="0.0.0.0", port=5999,debug=True)

# __name__ = current Python module
# __main__ = module executed directly
# debug = enable debug mode