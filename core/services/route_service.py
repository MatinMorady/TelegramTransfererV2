from core.routes import service


def create_transfer_route(
    source,
    destination
):
    route_id = service.create(
        f"{source} -> {destination}"
    )

    service.add_route_source(
        route_id,
        source
    )

    service.add_route_destination(
        route_id,
        destination
    )

    return route_id



def disable_transfer_route(
    source,
    destination
):
    routes = service.list_all()

    for route in routes:
        if source in route["sources"] and destination in route["destinations"]:
            service.stop(
                route["id"]
            )
            return True

    return False



def list_transfer_routes():
    return service.list_all()



def list_source_transfer_routes(
    source
):
    result = []

    for route in service.list_all():

        if source in route["sources"]:
            result.append(route)

    return result
