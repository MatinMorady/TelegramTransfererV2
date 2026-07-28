from core.services.channel_service import (
    get_channels
)

from core.services.destination_service import (
    get_destinations
)

from core.services.route_service import (
    list_transfer_routes
)

from core.services.log_service import (
    transfer_statistics
)

from core.services.admin_service import (
    list_admins
)

from core.services.system_service import (
    system_status
)



def get_statistics():

    return {

        "sources": len(
            get_channels()
        ),

        "destinations": len(
            get_destinations()
        ),

        "routes": len(
            list_transfer_routes()
        ),

        "transfers": transfer_statistics(),

        "admins": len(
            list_admins()
        ),

        "running": system_status()

    }
