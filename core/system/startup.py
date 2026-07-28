import logging

logger = logging.getLogger('TelegramTransferer')

from core.storage.sqlite_db import init_database, get_connection
from core.storage.admin_manager import init_admins
from core.storage.settings import get_setting, set_setting


def initialize():

    logger.info("⚙️ Initializing system")


    # database
    init_database()

    logger.info("🗄 Database initialized")


    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    UPDATE transfer_queue
    SET status='pending'
    WHERE status='running'
    """)

    conn.commit()
    conn.close()

    logger.info("🔄 Queue recovery completed")


    # admins table
    init_admins()

    logger.info("👤 Admin manager loaded")


    # default settings

    defaults = {

        "mode": "copy",

        "check_limit": 5,

        "transfer_delay": 30,

        "live_check": {
            "enabled": True,
            "interval": 30
        },

        "auto_delete": {
            "enabled": True,
            "seconds": 60
        }

    }


    for key,value in defaults.items():

        if get_setting(key) is None:

            set_setting(
                key,
                value
            )

            logger.info(
                "Default setting created: %s",
                key
            )


    logger.info("✅ Startup checks completed")
