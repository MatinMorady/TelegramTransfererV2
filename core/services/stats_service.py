from datetime import datetime


class TransferStats:

    def __init__(self):
        self.started = datetime.now()
        self.transferred = 0
        self.errors = 0


    def add_transfer(self):
        self.transferred += 1


    def add_error(self):
        self.errors += 1


    def report(self):
        uptime = datetime.now() - self.started

        return (
            "\n📊 Transfer Stats\n"
            "━━━━━━━━━━━━━━\n"
            f"Messages transferred: {self.transferred}\n"
            f"Errors: {self.errors}\n"
            f"Runtime: {str(uptime).split('.')[0]}\n"
            "━━━━━━━━━━━━━━"
        )


stats = TransferStats()
