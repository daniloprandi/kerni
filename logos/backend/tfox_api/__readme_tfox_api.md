LOGOS — tfox_api
Environment
- Host: kerni-node
- OS: Ubuntu 24.04
- Repository: /var/www/kerni
- Module: /var/www/kerni/logos/backend/tfox_api
- Virtual environment: /var/www/kerni/.venv
- Python: 3.12
- Flask: 3.1.3
Activate the virtual environment:
source /var/www/kerni/.venv/bin/activate
Check the active Python interpreter:
which python
Expected path:
/var/www/kerni/.venv/bin/python
Python is also installed at system level. The virtual environment provides KERNI with a dedicated interpreter and an isolated environment for Python dependencies.
Current structure
/var/www/kerni/logos/backend/tfox_api/
├── app.py
└── routes.py
routes.py
Defines the Blueprint and the module's HTTP endpoints.
from flask import Blueprint

# Create the ThreatFox Blueprint
tfox_routes = Blueprint("tfox", __name__)

# HTTP endpoint registration
@tfox_routes.route("/status", methods=["GET"])
def status():
    return {"status": "ok"}
Python / Flask components
- Blueprint: Flask class used to group routes within a module.
- tfox_routes: object instantiated from the Blueprint class.
- "tfox": identifier assigned to the Blueprint.
- __name__: special variable identifying the current Python module (routes.py).
- route: Blueprint method used to register a route.
- "/status": HTTP endpoint path.
- methods=["GET"]: parameter specifying the accepted HTTP methods. Its value is a Python list.
- status(): function called when the route is requested.
- {"status": "ok"}: Python dictionary; Flask serializes it as JSON in the HTTP response.
app.py
Creates the Flask application and registers the Blueprint.
from flask import Flask
from routes import tfox_routes

# instance of my flask app
app = Flask(__name__)

# ThreatFox route registration in the Flask app
app.register_blueprint(tfox_routes)

# Run Flask app
if __name__ == "__main__":
    app.run(debug=True)
Python / Flask components
- Flask: class imported from the Flask package.
- app = Flask(__name__): creates the Flask application object.
- from routes import tfox_routes: imports the Blueprint object from routes.py.
- app.register_blueprint(tfox_routes): registers the routes contained in the Blueprint with the application.
- if __name__ == "__main__": executes the block only when app.py is run directly.
- app.run(debug=True): starts the Flask development server with debug mode enabled.
The order matters: app must be created before calling its register_blueprint() method.
Starting the application
From the tfox_api directory, with .venv activated:
python app.py
Observed output:
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
HTTP binding
Field	Value	Meaning
Protocol	HTTP	Application protocol used by the development server
Bind host	127.0.0.1	Loopback address: requests are accepted from the local machine
Port	5000	Flask development server default TCP port
Method	GET	HTTP method allowed by the route
Path	/status	Endpoint path
URL	http://127.0.0.1:5000/status	Full endpoint URL


127.0.0.1 is the loopback address on kerni-node. With this binding, the API is not directly reachable from other hosts on the network.

Port 5000 is the Flask development server default; it is not a mandatory port for Flask applications.
Endpoint test
With Flask running, execute this command from a second terminal on the same machine:
curl http://127.0.0.1:5000/status
Expected response:
{"status":"ok"}
The server terminal displayed a log similar to:
127.0.0.1 - - [26/Nov/2026 20:15:01] "GET /status HTTP/1.1" 200 -
Interpretation:
- 127.0.0.1: client IP address.
- GET: HTTP method.
- /status: requested path.
- HTTP/1.1: HTTP version.
- 200: HTTP status code; the request completed successfully.
- -: response size was not reported in the log.
Socket / port check
Command:
sudo ss -tulnp | grep 5000
ss options:
- -t: TCP sockets.
- -u: UDP sockets.
- -l: listening sockets.
- -n: numeric addresses and ports.
- -p: process associated with the socket.
While Flask is running, a TCP listening socket on 127.0.0.1:5000 is expected.
Flask startup logs
Message	Meaning
Serving Flask app 'app'	Flask loaded the application module app.
Debug mode: on	Debug mode is enabled.
WARNING: This is a development server	The built-in server is intended for development, not production deployment.
Running on http://127.0.0.1:5000	Listening address and port.
Press CTRL+C to quit	CTRL+C stops the server.
Restarting with stat	The reloader monitors file changes and may restart the process.
Debugger is active!	The Flask debugger is active.
Debugger PIN: ...	Interactive debugger PIN; do not share or expose it.


debug=True is suitable for local development. Do not expose the debugger to the network or use Flask's built-in server in production. A WSGI server such as Gunicorn will be used for deployment.
Docker installed on the node
Docker was installed at operating-system level, not inside the Python virtual environment.

Installed components:
- Docker Engine (docker-ce)
- Docker CLI (docker-ce-cli)
- containerd.io
- Docker Buildx plugin
- Docker Compose V2 plugin (docker-compose-plugin)
Compose command:
docker compose
This is the Compose V2 plugin. It is not the old standalone docker-compose command (V1).

The Docker service was enabled and started with:
sudo systemctl enable --now docker
Verification:
sudo systemctl status docker
docker compose version
Test performed:
sudo docker run hello-world
The test returned Hello from Docker!, confirming that the client contacted the daemon, downloaded the image, and started a container.

docker ps showed no containers because hello-world exits after printing its message. To list stopped containers as well:
sudo docker ps -a
Docker concepts
- Image: artefact/template used to create containers; it contains a filesystem and the configuration required to run the application.
- Container: runnable instance created from an image.
- Docker Engine: service that manages images, containers, networks, and volumes.
- Docker Compose: tool used to define and start multiple services/containers from a YAML file.
Compose is not a container: it coordinates the services defined in the configuration file.
tfox_api technical status
Implemented and verified:
- Initial Flask application.
- tfox_routes Blueprint.
- GET /status endpoint.
- Blueprint registration in the application.
- Local startup on 127.0.0.1:5000.
- JSON response {"status":"ok"}.
- HTTP response 200.
Not implemented yet:
- HTTP client for ThreatFox.
- ThreatFox authentication using an API key.
- Parsing and validation of the ThreatFox response.
- IOC normalization.
- Data persistence.
- Periodic synchronization.
- Endpoints for retrieving indicators.
- Containerization of tfox_api.
Quick reference
Application:  /var/www/kerni/logos/backend/tfox_api/app.py
Routes:       /var/www/kerni/logos/backend/tfox_api/routes.py
Python venv:  /var/www/kerni/.venv/
Base URL:     http://127.0.0.1:5000
Health route: GET /status
Test:         curl http://127.0.0.1:5000/status
Port check:   sudo ss -tulnp | grep 5000
Start:        python app.py
Stop:         CTRL+C