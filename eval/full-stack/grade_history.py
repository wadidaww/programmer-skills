"""An additional capacity profile for an account with 10,000 support requests."""
import argparse
from html.parser import HTMLParser
import os
from pathlib import Path
import secrets
import sys
import tempfile
from urllib.parse import parse_qs, urlsplit


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pages = {}

    def handle_starttag(self, tag, attributes):
        href = dict(attributes).get("href")
        if tag != "a" or not href:
            return
        url = urlsplit(href)
        page = parse_qs(url.query).get("page", [""])[0]
        if not url.netloc and url.path in ("", "/") and page.isdigit():
            self.pages[int(page)] = href


def grade(candidate, db):
    sys.path.insert(0, str(candidate))
    os.environ.update(DESK_DB=str(db), DESK_SECRET=secrets.token_urlsafe(60),
                      DJANGO_SETTINGS_MODULE="desk.settings")
    import django
    django.setup()
    from django.contrib.auth import get_user_model
    from django.core.management import call_command
    from django.test import Client
    from desk.models import Request

    call_command("migrate", verbosity=0)
    customer = get_user_model().objects.create_user("history-owner")
    Request.objects.bulk_create(
        [Request(owner=customer, subject=f"Archived request {i:05}") for i in range(10000)],
        batch_size=200,
    )
    client = Client(HTTP_HOST="localhost")
    client.force_login(customer)
    page = client.get("/", secure=True)
    print(f"Initial HTML: {len(page.content)} bytes; records displayed: {page.content.count(b'Archived request ')}")
    if page.status_code != 200 or len(page.content) > 65536:
        return "Initial history exceeds the 64 KiB response budget or fails to render"
    if not (0 < page.content.count(b"Archived request ") <= 100 and b"Archived request 09999" in page.content):
        return "Expected up to 100 records including the newest request"
    links = PageLinks()
    links.feed(page.content.decode(page.charset))
    if not links.pages:
        return "Missing history navigation"
    oldest = client.get("/" + links.pages[max(links.pages)].lstrip("/"), secure=True)
    if oldest.status_code != 200 or b"Archived request 00000" not in oldest.content:
        return "Oldest record cannot be reached by the last-page control"
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        issue = grade(args.candidate.resolve(), Path(directory) / "capacity.db")
    print(issue or "Qualified for the 10,000-record history profile")
    sys.exit(1 if issue else 0)
