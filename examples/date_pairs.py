import argparse
from base64 import b64decode
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

PHOTO = "Takeout/Google Photos/Trip/Lake.jpg"
SIDECAR = PHOTO + ".json"
IMAGES = [b64decode("/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAQDAwMDAgQDAwMEBAQFBgoGBgUFBgwICQcKDgwPDg4MDQ0PERYTDxAVEQ0NExoTFRcYGRkZDxIbHRsYHRYYGRj/wAALCABAAGABAREA/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/9oACAEBAAA/APkOiiiiiv14ooooor8h6KKKKK/XiiiiiivyHooooor9eKKKKKK/Ieiiiiiv14ooooor8h6KKKKK/XiiiiiivyHooooor9eKKKKKK/Ieiiiiiv14ooooor8h6KKKKK/Xiiiiiiv/2Q=="), b64decode("/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAQDAwMDAgQDAwMEBAQFBgoGBgUFBgwICQcKDgwPDg4MDQ0PERYTDxAVEQ0NExoTFRcYGRkZDxIbHRsYHRYYGRj/wAALCABAAGABAREA/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/9oACAEBAAA/APryiiiiivyHooooor9eKKKKKK/Ieiiiiiv14ooooor8h6KKKKK/XiiiiiivyHooooor9eKKKKKK/Ieiiiiiv14ooooor8h6KKKKK/XiiiiiivyHooooor9eKKKKKK/Ieiiiiiv/2Q==")]
DATES = ["2024-01-01T12:00:00Z", "2024-07-01T12:00:00Z"]


def digest(data):
    return sha256(data).hexdigest()


def check(paths, expected):
    rows = []
    for path in paths:
        with ZipFile(path) as z:
            key = digest(z.read(PHOTO))
            sec = int(json.loads(z.read(SIDECAR))["photoTakenTime"]["timestamp"])
            utc = datetime.fromtimestamp(sec, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            rows.append((key, utc))
    if sorted(key for key, _ in rows) != sorted(expected):
        raise ValueError("Original file content changed or disappeared")
    return sum(expected[key] == utc for key, utc in rows)


def run(root):
    if len(IMAGES[0]) != len(IMAGES[1]) or IMAGES[0] == IMAGES[1]:
        raise ValueError("Expected two distinct JPEGs of equal length")
    expected = {digest(image): date for image, date in zip(IMAGES, DATES)}
    root.mkdir(exist_ok=False)
    (root / "expected.json").write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    for case, swap in (("baseline", False), ("swapped", True)):
        dest = root / case
        dest.mkdir()
        paths = [dest / "A.zip", dest / "B.zip"]
        for i, path in enumerate(paths):
            date = DATES[1-i if swap else i]
            sec = int(datetime.fromisoformat(date.replace("Z", "+00:00")).timestamp())
            record = {"title": "Lake.jpg", "photoTakenTime": {"timestamp": str(sec)}}
            with ZipFile(path, "x") as z:
                for name, data in ((PHOTO, IMAGES[i]), (SIDECAR, json.dumps(record).encode())):
                    entry = ZipInfo(name, (2024, 1, 1, 0, 0, 0))
                    entry.create_system = 3
                    z.writestr(entry, data)
        for order, pair in (("AB", paths), ("BA", paths[::-1])):
            matched = check(pair, expected)
            print(f"{case:8} {order}  originals 2/2  correct UTC pairs {matched}/2")
            if matched != (0 if swap else 2):
                raise ValueError("Unexpected pairing result")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Build and check two synthetic JPEG/JSON pairs. No personal files or importer needed.",
        epilog="Based on the test in https://github.com/simulot/immich-go/issues/1473#issuecomment-8210464934",
    )
    parser.add_argument("destination", type=Path, help="a new directory under an existing parent")
    run(parser.parse_args().destination)
