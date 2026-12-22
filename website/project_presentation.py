"""Render explicitly published sections from the project editor."""

from django.conf import settings
from django.contrib.staticfiles import finders
from django.contrib.staticfiles.storage import staticfiles_storage

from .models import ProjectFeature


def _copy(obj, field, lang):
    if lang == "en":
        translation = getattr(obj, f"{field}_en").strip()
        if translation:
            return translation
    return getattr(obj, field).strip()


def _reference_url(path):
    if not path:
        return ""
    if settings.DEBUG:
        return staticfiles_storage.url(path) if finders.find(path) else ""
    try:
        collected_name = staticfiles_storage.stored_name(path)
    except ValueError:
        return ""
    return staticfiles_storage.url(path) if staticfiles_storage.exists(collected_name) else ""


def _photo_url(image):
    return image.url if image and image.storage.exists(image.name) else ""


def project_detail_sections(project, lang, texts):
    titles = {
        ProjectFeature.Kind.OVERVIEW: texts["project_story_title"],
        ProjectFeature.Kind.SPECS: texts["project_specs_title"],
        ProjectFeature.Kind.LOCATION: texts["project_location"],
    }
    sections = []
    for feature in project.editorial_features.filter(is_active=True):
        kind = feature.kind
        description = _copy(feature, "description", lang)
        highlights = feature.highlight_list_en if lang == "en" else feature.highlight_list
        url = _photo_url(feature.image)
        reference_url = "" if url else _reference_url(feature.reference_image)
        if not (description or highlights or url or reference_url):
            continue

        photo = None
        if url or reference_url:
            photo = {
                "url": url or reference_url,
                "alt": _copy(feature, "image_alt", lang),
                "is_reference": bool(reference_url),
            }
        sections.append({
            "id": f"detail-feature-{feature.pk}",
            "kind": kind,
            "title": _copy(feature, "title", lang) or titles.get(kind, ""),
            "year": project.year if kind == ProjectFeature.Kind.OVERVIEW else None,
            "kicker": _copy(feature, "kicker", lang),
            "description": description,
            "highlights": highlights,
            "photo": photo,
        })
    return sections
