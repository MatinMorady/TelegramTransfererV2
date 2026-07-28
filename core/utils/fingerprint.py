import hashlib
import json
import os


DATABASE_FILE = "data/fingerprint.json"


def create_fingerprint(msg):

    data = {
        "text": msg.text or "",
        "media": False,
        "file_name": "",
        "file_size": 0
    }


    if msg.media:

        data["media"] = True


        if hasattr(msg.media, "document") and msg.media.document:

            document = msg.media.document


            data["file_size"] = document.size


            for attr in document.attributes:

                if hasattr(attr, "file_name"):

                    data["file_name"] = attr.file_name



    raw = json.dumps(
        data,
        sort_keys=True,
        ensure_ascii=False
    )


    return hashlib.sha256(
        raw.encode("utf-8")
    ).hexdigest()



def load_fingerprints():

    if not os.path.exists(DATABASE_FILE):

        return []


    with open(
        DATABASE_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)



def save_fingerprint(fp):

    data = load_fingerprints()


    if fp not in data:

        data.append(fp)


    with open(
        DATABASE_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )



def fingerprint_exists(fp):

    return fp in load_fingerprints()

