from core.system.config_manager import (
    load_config,
    save_config
)



last_transfer = "None"
messages_sent = 0





def start():

    cfg = load_config()

    cfg.setdefault(
        "system",
        {}
    )

    cfg["system"]["paused"] = False

    save_config(cfg)



def stop():

    cfg = load_config()

    cfg.setdefault(
        "system",
        {}
    )

    cfg["system"]["paused"] = True

    save_config(cfg)



def status():

    cfg = load_config()

    return not cfg.get(
        "system",
        {}
    ).get(
        "paused",
        False
    )



def add_stat():

    global messages_sent

    messages_sent += 1



def set_last_transfer(value):

    global last_transfer

    last_transfer = value

