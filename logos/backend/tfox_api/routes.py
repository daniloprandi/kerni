# this file contains routes http of my api 'tfox_api'

from flask import Blueprint
# flask = library installed
# Blueprint = Flask component to organize endpoints

# Blueprint creation:
tfox_routes = Blueprint('tfox', __name__)
# tfox_routes = blueprint object
# tfox = blueprint name
# __name__ = currentPython module (routes.py)

# endpoint HTTP registration
@tfox_routes.route('/status', methods=['GET'])
def status():
  return {'status': 'ok'} # Python dict that Flask converts in JSON
# @ = decorator
# /status = HTTP endpoint path

@tfox_routes.route('/my_test', methods=['GET'])
def my_test():
  return {'message': 'test passato'} #if requests.get("http://192.168.200.130:5999/status_dp")