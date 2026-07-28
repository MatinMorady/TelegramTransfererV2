
from flask import Flask, render_template, redirect
import threading

from core.system import controller
from core.storage.logger import get_logs
from core.telegram.commands import load_config, save_config


app = Flask(
    __name__,
    template_folder="../web/templates",
    static_folder="../web/static"
)


@app.route("/")
def home():

    cfg = load_config()

    return render_template(
        "index.html",
        cfg=cfg,
        running=controller.status(),
        messages=controller.messages_sent,
        last=controller.last_transfer,
        logs=get_logs(10)
    )


@app.route("/pause")
def pause():

    controller.stop()

    return redirect("/")


@app.route("/resume")
def resume():

    controller.start()

    return redirect("/")


@app.route("/live/<state>")
def live(state):

    cfg = load_config()

    cfg.setdefault(
        "live_check",
        {}
    )

    cfg["live_check"]["enabled"] = (
        state == "on"
    )

    save_config(cfg)

    return redirect("/")


@app.route("/autodelete/<state>")
def autodelete(state):

    cfg = load_config()

    cfg.setdefault(
        "auto_delete",
        {}
    )

    cfg["auto_delete"]["enabled"] = (
        state == "on"
    )

    save_config(cfg)

    return redirect("/")


def run_web():

    print(
        "Web panel: http://127.0.0.1:8080"
    )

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
