from flask import redirect
from core.system import controller
from core.telegram.commands import load_config, save_config


def register_routes(app):

    from flask import render_template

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
        cfg.setdefault("live_check", {})
        cfg["live_check"]["enabled"] = (state == "on")
        save_config(cfg)
        return redirect("/")


    @app.route("/autodelete/<state>")
    def autodelete(state):
        cfg = load_config()
        cfg.setdefault("auto_delete", {})
        cfg["auto_delete"]["enabled"] = (state == "on")
        save_config(cfg)
        return redirect("/")


    @app.route("/statistics")
    def statistics():
        return render_template("pages/statistics.html")


    @app.route("/sources")
    def sources():
        return render_template("pages/sources.html")


    @app.route("/destinations")
    def destinations():
        return render_template("pages/destinations.html")


    @app.route("/routes")
    def routes():
        return render_template("pages/routes.html")


    @app.route("/settings")
    def settings():
        return render_template("pages/settings.html")


    @app.route("/logs")
    def logs():
        return render_template("pages/logs.html")

