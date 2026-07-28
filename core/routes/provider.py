from core.services.route_service import (
    list_source_transfer_routes
)

from core.routes import service as route_v2


USE_V2 = True



def parse_bool(value):

    if isinstance(value,bool):
        return value

    return str(value).lower() in (
        "1",
        "true",
        "yes",
        "on"
    )



def get_routes_for_source(source):

    if USE_V2:

        result=[]


        for route in route_v2.list_all():

            if not route["enabled"]:
                continue


            if route["status"] != "running":
                continue


            if source not in route["sources"]:
                continue



            settings = route.get(
                "settings",
                {}
            )


            for destination in route["destinations"]:

                result.append(
                    {
                        "route_id":route["id"],

                        "destination":destination,

                        "mode":settings.get(
                            "mode",
                            "copy"
                        ),

                        "delay":int(
                            settings.get(
                                "delay",
                                0
                            )
                        ),

                        "filter":settings.get(
                            "filter",
                            "all"
                        ),

                        "auto_delete":parse_bool(
                            settings.get(
                                "auto_delete",
                                False
                            )
                        ),

                        "caption":settings.get(
                            "caption",
                            "keep"
                        )
                    }
                )


        return result



    return [

        {
            "destination":r[0],
            "mode":r[1],
            "delay":r[2],
            "filter":r[3],
            "auto_delete":r[4]
        }

        for r in list_source_transfer_routes(source)

    ]
