from urllib.parse import urlsplit

from django.conf import settings
from django.utils.encoding import iri_to_uri


def canonical_origin(request):
    """The configured public origin, or the current origin for local and custom setups."""
    configured = getattr(settings, "SITE_CANONICAL_ORIGIN", "")
    return configured or f"{request.scheme}://{request.get_host()}"


def canonical_url(request, path):
    return canonical_origin(request) + iri_to_uri(path)


def share_image_url(request, field):
    if not field:
        return ""
    url = field.url
    return url if urlsplit(url).netloc else canonical_url(request, url)
