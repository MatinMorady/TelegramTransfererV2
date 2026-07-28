from flask import Flask, render_template
from pathlib import Path
import threading

from core.system import controller
from core.storage.logger import get_logs
from core.services.channel_service import get_channels
from core.services.destination_service import get_destinations
from core.services.route_service import list_transfer_routes
from core.system.config_manager import load_config

from web.routes import register_routes
from web.api import register_api

BASE_DIR = Path(__file__).resolve().parents[2]

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "web/templates"),
    static_folder=str(BASE_DIR / "web/static")
)

@app.route("/")
def home():

    cfg = load_config()

    return render_template(
        "pages/dashboard.html",
        cfg=cfg,
        running=controller.status(),
        messages=controller.messages_sent,
        last=controller.last_transfer,
        logs=get_logs(10),
        sources=get_channels(),
        destinations=get_destinations(),
        routes=list_transfer_routes()
    )

register_routes(app)
register_api(app)

def run_web():

    print("Web panel: http://127.0.0.1:8080")

    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )

def start_webpanel():

    thread = threading.Thread(
        target=run_web,
        daemon=True
    )

    thread.start()
