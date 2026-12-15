from pathlib import Path

from django.conf import settings
from django.http import HttpResponse


def portal_service_worker(request):
    worker_path = (
        Path(settings.BASE_DIR)
        / "static"
        / "js"
        / "portal-service-worker.js"
    )

    response = HttpResponse(
        worker_path.read_text(encoding="utf-8"),
        content_type="application/javascript",
    )
    response["Cache-Control"] = "no-cache"
    return response
