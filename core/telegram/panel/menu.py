def nav_footer():

    return (
        "\n\n"
        "⬅️ Back (B)\n"
        "🏠 Menu (M)\n"
        "❌ Close (C)"
    )


def main_panel():

    return (
        "🤖 Telegram Transferer\n\n"

        "📊 Dashboard\n\n"

        "1) 📥 Source\n"
        "2) 📤 Destination\n"
        "3) 🔀 Transfer Routes\n"
        "4) ⚙️ Settings\n"
        "5) 📜 Logs\n"
        "6) 👤 Admins\n"
        "7) 🖥 System Status\n\n"

        "0) Exit"
    )


def sources_menu():

    return (
        "📥 Source\n\n"

        "1) Add Source\n"
        "2) Remove Source\n"
        "3) List Source\n"
        "4) Enable/Disable Source"

        + nav_footer()
    )


def destinations_menu():

    return (
        "📤 Destination\n\n"

        "1) Add Destination\n"
        "2) Remove Destination\n"
        "3) Edit Destination\n"
        "4) List Destination"

        + nav_footer()
    )


def routes_menu():

    return (
        "🔀 Transfer Routes\n\n"

        "1) 📋 List Routes\n"
        "2) ➕ Create Route\n"
        "3) ⚙️ Manage Routes"

        + nav_footer()
    )



def settings_menu():

    return (
        "⚙️ Settings\n\n"

        "1) Transfer Settings\n"
        "2) Advanced Settings\n"
        "3) Database Settings\n"
        "4) 🧹 Auto Delete Panel Messages"

        + nav_footer()
    )



def logs_menu():

    return (
        "📜 Logs\n\n"

        "1) Recent Logs\n"
        "2) Search Logs\n"
        "3) Clear Logs"

        + nav_footer()
    )


def admins_menu():

    return (
        "👤 Admins\n\n"

        "1) Add Admin\n"
        "2) Remove Admin\n"
        "3) List Admins"

        + nav_footer()
    )


def system_menu():

    return (
        "🖥 System Status\n\n"

        "1) Status\n"
        "2) Restart\n"
        "3) Health Check"

        + nav_footer()
    )
