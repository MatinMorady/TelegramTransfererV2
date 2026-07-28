from flask import jsonify, request

from core.system import controller
from core.storage.logger import (
    get_logs,
    get_transfer_count
)

from core.system.config_manager import (
    load_config,
    save_config
)

from core.services.channel_service import (
    add_channel,
    remove_channel,
    get_channels,
    enable_channel,
    disable_channel
)

from core.services.destination_service import (
    add_destination,
    remove_destination,
    get_destinations,
    enable_destination,
    disable_destination
)

from core.services.route_service import (
    create_transfer_route,
    list_transfer_routes,
    disable_transfer_route
)


def register_api(app):


    @app.route("/api/status")
    def api_status():

        cfg = load_config()

        return jsonify({

            "running": controller.status(),

            "messages": get_transfer_count(),

            "last": controller.last_transfer,

            "live":
                cfg.get(
                    "live_check",
                    {}
                ).get(
                    "enabled",
                    False
                ),

            "logs": get_logs(10)

        })



    @app.route("/api/control/<action>")
    def api_control(action):

        if action == "pause":

            controller.stop()

            return jsonify(
                {"status": "paused"}
            )


        if action == "resume":

            controller.start()

            return jsonify(
                {"status": "running"}
            )


        return jsonify(
            {"error":"unknown action"}
        ),400



    # ---------- SOURCES ----------


    @app.route("/api/sources")
    def api_sources():

        return jsonify(
            get_channels()
        )



    @app.route("/api/source/add", methods=["POST"])
    def api_source_add():

        data = request.json

        add_channel(
            data["channel_id"],
            data.get("name")
        )

        return jsonify(
            {"status":"added"}
        )



    @app.route("/api/source/remove", methods=["POST"])
    def api_source_remove():

        data = request.json

        remove_channel(
            data["channel_id"]
        )

        return jsonify(
            {"status":"removed"}
        )



    # ---------- DESTINATIONS ----------


    @app.route("/api/destinations")
    def api_destinations():

        return jsonify(
            get_destinations()
        )



    @app.route("/api/destination/add", methods=["POST"])
    def api_destination_add():

        data=request.json

        add_destination(
            data["channel_id"],
            data.get("name"),
            data.get(
                "transfer_mode",
                "copy"
            ),
            data.get(
                "delete_message",
                0
            ),
            data.get(
                "delete_database",
                0
            ),
            data.get(
                "delay_seconds",
                0
            )
        )

        return jsonify(
            {"status":"added"}
        )



    @app.route("/api/destination/remove", methods=["POST"])
    def api_destination_remove():

        data=request.json

        remove_destination(
            data["channel_id"]
        )

        return jsonify(
            {"status":"removed"}
        )



    # ---------- ROUTES ----------


    @app.route("/api/routes")
    def api_routes():

        return jsonify(
            list_transfer_routes()
        )



    @app.route("/api/route/add", methods=["POST"])
    def api_route_add():

        data=request.json

        create_transfer_route(
            data["source"],
            data["destination"],
            data.get(
                "mode",
                "copy"
            ),
            data.get(
                "delay",
                0
            ),
            data.get(
                "filter",
                "all"
            ),
            data.get(
                "auto_delete",
                0
            )
        )


        return jsonify(
            {"status":"added"}
        )


    @app.route("/api/route/disable", methods=["POST"])
    def api_route_disable():

        data=request.json

        disable_transfer_route(
            data["source"],
            data["destination"]
        )

        return jsonify(
            {"status":"disabled"}
        )
