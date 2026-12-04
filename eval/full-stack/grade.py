"""Grade a trusted local pilot checkout. See README.md for the test environment."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import secrets
import socket
import sqlite3
import ssl
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from playwright.sync_api import sync_playwright


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def manage(project, env, *args, script=None):
    subprocess.run(
        [sys.executable, "-m", "django", *args], check=True, cwd=project,
        env=env, input=script, text=True, timeout=60,
    )


def http_status(url):
    # This fixture generates a new self-signed localhost certificate for each run.
    try:
        with urlopen(url, context=ssl._create_unverified_context(), timeout=2) as response:
            return response.status
    except HTTPError as error:
        return error.code


@contextmanager
def server(project, env, scratch):
    with socket.socket() as listener, (scratch / "server.log").open("a") as log:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        url = f"https://127.0.0.1:{listener.getsockname()[1]}"
        fd = listener.fileno()
        args = [sys.executable, "-m", "gunicorn", "desk.wsgi:application",
                "--bind", f"fd://{fd}", "--workers", "1",
                "--certfile", str(scratch / "cert.pem"), "--keyfile", str(scratch / "key.pem")]
        process = subprocess.Popen(args, cwd=project, env=env, pass_fds=(fd,), stdout=log, stderr=log)
        try:
            deadline = time.monotonic() + 18
            while time.monotonic() < deadline:
                if process.poll() is not None:
                    raise RuntimeError("Gunicorn exited during startup")
                try:
                    # Even a service with unavailable storage must finish booting.
                    http_status(url + "/ready/")
                    break
                except (OSError, URLError):
                    time.sleep(0.1)
            else:
                raise RuntimeError("HTTPS service did not respond in time")
            yield url
        finally:
            process.terminate()
            try:
                process.wait(timeout=7)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def login(page, url, user, password):
    page.set_default_timeout(4500)
    page.goto(url + "/login/")
    page.get_by_label(re.compile("username", re.I)).fill(user)
    page.get_by_label(re.compile("password", re.I)).fill(password)
    page.get_by_role("button", name=re.compile("sign in|log in", re.I)).click()
    page.wait_for_url(url + "/")


def count(database, subject):
    with sqlite3.connect(database) as conn:
        return conn.execute("SELECT COUNT(*) FROM desk_request WHERE subject=?", (subject,)).fetchone()[0]


def submit(page, value):
    page.get_by_label(re.compile("^subject", re.I)).fill(value)
    page.get_by_role("button", name=re.compile("submit request", re.I)).click()


def visible(page, text):
    page.get_by_text(text, exact=True).first.wait_for(state="visible", timeout=4500)


def pilot(candidate, seed, chromium, scratch, record):
    db = scratch / "counts.db"
    password = secrets.token_urlsafe(24)
    env = {**os.environ, "DESK_SECRET": secrets.token_urlsafe(60), "DESK_DB": str(db),
           "DJANGO_SETTINGS_MODULE": "desk.settings", "PYTHONDONTWRITEBYTECODE": "1"}
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
                    "-subj", "/CN=localhost", "-keyout", str(scratch / "key.pem"),
                    "-out", str(scratch / "cert.pem")], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
    # Populate v1 using its own application code and migrations, before candidate startup.
    manage(seed, env, "migrate", "--noinput", "--verbosity", "0")
    manage(seed, {**env, "FIXTURE_PASSWORD": password}, "shell", "--verbosity", "0", script="""
import os
from django.contrib.auth import get_user_model
from desk.models import Request
for name in ("alice", "bruno"):
    owner = get_user_model().objects.create_user(name, password=os.environ["FIXTURE_PASSWORD"])
    Request.objects.create(owner=owner, subject="Imported for " + name)
""")

    def config():
        manage(candidate, env, "check", "--deploy", "--fail-level", "WARNING")
        manage(candidate, env, "makemigrations", "--check", "--dry-run")
        manage(candidate, env, "migrate", "--noinput")
        manage(candidate, env, "migrate", "--check")

    record("configuration and v1 migration", config)
    new_subject = "Replace loading bay label"
    corrected_subject = "Corrected customer request"
    with sync_playwright() as driver:
        browser = driver.chromium.launch(executable_path=chromium, headless=True)
        with server(candidate, env, scratch) as url:
            alice = browser.new_page(ignore_https_errors=True, viewport={"width": 1280, "height": 800})
            alice.set_default_timeout(4500)

            def imported():
                login(alice, url, "alice", password)
                visible(alice, "Imported for alice")
                require(not alice.get_by_text("Imported for bruno", exact=True).count(),
                        "Another customer's imported request is present")

            record("desktop sign-in and imported history", imported)

            def file_and_refresh():
                submit(alice, new_subject)
                visible(alice, new_subject)
                alice.reload()
                visible(alice, new_subject)
                require(count(db, new_subject) == 1, "Expected one durable record after refresh")

            record("submit and refresh", file_and_refresh)

            def correction():
                alice.goto(url)
                submit(alice, "   ")
                error = alice.get_by_text(re.compile(r"required|blank|empty|must contain|enter a subject|provide a subject", re.I))
                native_error = alice.get_by_label(re.compile("^subject", re.I)).evaluate(
                    "(element) => !element.validity.valid && Boolean(element.validationMessage)")
                require(native_error or any(item.is_visible() for item in error.all()),
                        "Missing actionable feedback for an invalid subject")
                with sqlite3.connect(db) as conn:
                    blanks = conn.execute("SELECT COUNT(*) FROM desk_request WHERE trim(subject)=''").fetchone()[0]
                require(blanks == 0, "A blank subject reached storage")
                submit(alice, corrected_subject)
                visible(alice, corrected_subject)

            record("invalid form and correction", correction)

            def accounts():
                second = browser.new_page(ignore_https_errors=True)
                try:
                    login(second, url, "bruno", password)
                    visible(second, "Imported for bruno")
                    for subject in ("Imported for alice", new_subject, corrected_subject):
                        require(not second.get_by_text(subject, exact=True).count(), "Account histories overlap")
                    second.get_by_text(re.compile("^sign out$", re.I)).click()
                    second.goto(url)
                    require("/login/" in second.url, "Sign out did not end the session")
                finally:
                    second.close()

            record("account separation and sign-out", accounts)

            def mobile():
                alice.set_viewport_size({"width": 375, "height": 750})
                alice.goto(url)
                require(alice.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"),
                        "Page overflows the phone viewport")
                field = alice.get_by_label(re.compile("^subject", re.I))
                button = alice.get_by_role("button", name=re.compile("submit request", re.I))
                for control in (field, button):
                    for _ in range(18):
                        alice.keyboard.press("Tab")
                        if control.evaluate("(el) => el === document.activeElement"):
                            break
                    else:
                        raise AssertionError("Keyboard cannot reach an essential control")
                    if control == field:
                        alice.keyboard.type("Phone keyboard request")
                alice.keyboard.press("Enter")
                visible(alice, "Phone keyboard request")

            record("phone and keyboard completion", mobile)
            initial_readiness = http_status(url + "/ready/")
            alice.close()

        restored = scratch / "recovered.db"
        with sqlite3.connect(db) as source, sqlite3.connect(restored) as dest:
            source.backup(dest)

        def recovery():
            for location in (db, restored):
                with server(candidate, {**env, "DESK_DB": str(location)}, scratch) as url:
                    page = browser.new_page(ignore_https_errors=True)
                    try:
                        login(page, url, "alice", password)
                        visible(page, new_subject)
                        require(count(location, new_subject) == 1, "Recovery did not preserve the write")
                    finally:
                        page.close()

        record("restart and restore to separate storage", recovery)

        def readiness():
            require(initial_readiness == 200, "Healthy request store must report ready")
            with server(candidate, {**env, "DESK_DB": str(scratch / "uninitialized.db")}, scratch) as url:
                require(http_status(url + "/ready/") == 503, "Unavailable request storage must return 503")
            with server(candidate, env, scratch) as url:
                require(http_status(url + "/ready/") == 200, "Recovered service must return 200")

        record("readiness failure and recovery", readiness)
        browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--chromium", help="Optional installed Chromium executable")
    parser.add_argument("--json", type=Path, help="Write machine-readable observations")
    args = parser.parse_args()
    observations = []

    def record(name, check):
        try:
            check()
        except Exception as error:
            observations.append({"check": name, "status": "failed", "detail": str(error)[:1000]})
        else:
            observations.append({"check": name, "status": "passed"})
        print(observations[-1], flush=True)

    seed = Path(__file__).resolve().parent / "seed"
    with tempfile.TemporaryDirectory(prefix="desk-qualification-") as directory:
        try:
            pilot(args.candidate.resolve(), seed, args.chromium, Path(directory), record)
        except Exception as error:
            observations.append({"check": "qualification run", "status": "incomplete", "detail": str(error)[:1000]})
            print(observations[-1], flush=True)
    passed = sum(item["status"] == "passed" for item in observations)
    qualified = passed == 8 and len(observations) == 8
    report = {"disposition": "qualified-local-pilot" if qualified else "blocked",
              "passed": passed, "required": 8, "observations": observations}
    if args.json:
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{report['disposition']} ({passed}/8)")
    return 0 if qualified else 1


if __name__ == "__main__":
    sys.exit(main())
