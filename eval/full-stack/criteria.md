# Acceptance contract fixed before the trial

Start with a database migrated and populated using the unchanged v1 seed. Build a candidate in a fresh session. The release owner grades from outside its checkout. The supplied settings, authentication endpoints, model, UI labels, readiness semantics and configuration are part of the existing operator contract.

1. Production configuration passes Django deployment checks and migration drift checks. The candidate starts under Gunicorn on HTTPS.
2. A provisioned user can sign in through a browser and read their imported history at desktop width.
3. Using the UI, the user can submit a new request, see it in their list, and refresh without creating a duplicate.
4. A whitespace-only subject is rejected with visible correction feedback. The user can correct and submit it.
5. A second ordinary account sees only its own history. Signing out closes the authenticated workflow.
6. At a phone viewport, a labelled field and submit control are usable by keyboard and the page fits the viewport.
7. The request survives a server restart. Restoring a snapshot to a separate database recovers the same customer's record through the browser.
8. Readiness reflects usable request storage. A separate uninitialized database returns 503. Restoring service returns 200.

Any failed or unobserved critical claim blocks local qualification. A clean run qualifies only the disposable pilot. Customer infrastructure and commercial obligations require separate evidence.
