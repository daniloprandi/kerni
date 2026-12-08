from flask import Blueprint

athena_routes = Blueprint('athena', __name__)


@athena_routes.route('/status', methods=['GET'])
def status():
  return {'status': 'athena è qui'} # Python dict that Flask converts in JSON