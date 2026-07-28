from core.routes.repository import (

    create_route,
    get_routes,
    get_route,
    update_route,
    delete_route,

    add_source,
    add_destination,
    remove_source,
    remove_destination,

    get_sources,
    get_destinations,

    set_setting,
    get_setting,
    get_settings,

    delete_setting,

    start_route,
    stop_route,

    get_statistics,
    update_statistics
)



def create(name):

    return create_route(
        name
    )



def list_all():

    result=[]

    for row in get_routes():

        route_id=row[0]

        result.append(
            {
                "id":route_id,
                "name":row[1],
                "enabled":bool(row[2]),
                "status":row[3],
                "sources":get_sources(route_id),
                "destinations":get_destinations(route_id),
                "settings":get_settings(route_id),
                "statistics":get_statistics(route_id)
            }
        )


    return result



def get(route_id):

    row=get_route(
        route_id
    )

    if not row:
        return None


    return {
        "id":row[0],
        "name":row[1],
        "enabled":bool(row[2]),
        "status":row[3],
        "sources":get_sources(row[0]),
        "destinations":get_destinations(row[0]),
        "settings":get_settings(row[0]),
        "statistics":get_statistics(row[0])
    }



def add_route_source(
    route_id,
    source
):

    return add_source(
        route_id,
        source
    )



def add_route_destination(
    route_id,
    destination
):

    return add_destination(
        route_id,
        destination
    )




def remove_route_source(
    route_id,
    source
):

    return remove_source(
        route_id,
        source
    )



def remove_route_destination(
    route_id,
    destination
):

    return remove_destination(
        route_id,
        destination
    )


def update(
    route_id,
    **kwargs
):

    return update_route(
        route_id,
        **kwargs
    )



def remove(
    route_id
):

    return delete_route(
        route_id
    )



def configure(
    route_id,
    key,
    value
):

    return set_setting(
        route_id,
        key,
        value
    )



def setting(
    route_id,
    key
):

    return get_setting(
        route_id,
        key
    )



def settings(
    route_id
):

    return get_settings(
        route_id
    )



def remove_setting(
    route_id,
    key
):

    return delete_setting(
        route_id,
        key
    )



def start(
    route_id
):

    return start_route(
        route_id
    )



def stop(
    route_id
):

    return stop_route(
        route_id
    )



def statistics(
    route_id
):

    return get_statistics(
        route_id
    )



def add_stat(
    route_id,
    **kwargs
):

    return update_statistics(
        route_id,
        **kwargs
    )
