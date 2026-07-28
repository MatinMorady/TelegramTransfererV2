from core.storage.admin_manager import (
    init_admins,
    add_admin,
    remove_admin,
    get_admins,
    is_admin
)


def initialize_admins():

    return init_admins()



def create_admin(user_id):

    return add_admin(
        user_id
    )



def delete_admin(user_id):

    return remove_admin(
        user_id
    )



def list_admins():

    return get_admins()



def check_admin(user_id):

    return is_admin(
        user_id
    )
