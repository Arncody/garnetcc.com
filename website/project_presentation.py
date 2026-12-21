"""Use authored project sections when available and compose the default from project data."""

from django.conf import settings
from django.contrib.staticfiles import finders
from django.contrib.staticfiles.storage import staticfiles_storage

from .models import ProjectImage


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


def _project_photos(project, hero_photos, lang):
    photos = []
    seen = set()
    # Prefer photos beyond the opening slide for the sections below it.
    for photo in [*hero_photos[1:], *hero_photos[:1]]:
        if photo.image.name in seen:
            continue
        seen.add(photo.image.name)
        url = _photo_url(photo.image)
        if url:
            photos.append({
                "url": url,
                "alt": _copy(photo, "caption", lang) or _copy(project, "title", lang),
                "category": photo.category,
            })
    return photos


def _take_photo(photos, preferred_categories=()):
    if not photos:
        return None
    index = next((index for index, photo in enumerate(photos) if photo["category"] in preferred_categories), 0)
    return photos.pop(index)


def _authored_sections(project, features, hero_photos, lang):
    sections = []
    photos = None
    for feature in features:
        url = _photo_url(feature.image)
        reference_url = "" if url else _reference_url(feature.reference_image)
        if url or reference_url:
            photo = {
                "url": url or reference_url,
                "alt": _copy(feature, "image_alt", lang),
                "is_reference": bool(reference_url),
            }
        elif feature.image or feature.reference_image:
            if photos is None:
                photos = _project_photos(project, hero_photos, lang)
            photo = _take_photo(photos)
        else:
            photo = None
        sections.append({
            "id": f"detail-feature-{feature.pk}",
            "kind": "authored",
            "title": _copy(feature, "title", lang),
            "kicker": _copy(feature, "kicker", lang),
            "description": _copy(feature, "description", lang),
            "highlights": feature.highlight_list_en if lang == "en" else feature.highlight_list,
            "photo": photo,
        })
    return sections


def project_detail_sections(project, hero_photos, lang, texts):
    features = list(project.editorial_features.filter(is_active=True))
    if features:
        return _authored_sections(project, features, hero_photos, lang)

    description = _copy(project, "full_description", lang) or _copy(project, "short_description", lang)
    highlights = project.features_en if lang == "en" else project.features
    location = _copy(project, "location", lang)
    facts = [
        (texts["project_type_label"], _copy(project, "project_type", lang), "building"),
        (texts["project_floors"], project.floor_count, "building"),
        (texts["project_units"], project.unit_count, "house"),
        (texts["project_area"], _copy(project, "unit_area", lang), "expand"),
        (texts["project_bedrooms"], _copy(project, "bedrooms", lang), "bed"),
    ]
    facts = [(label, value, icon) for label, value, icon in facts if value]
    if not (description or highlights or facts or location):
        return []

    photos = _project_photos(project, hero_photos, lang)
    sections = []
    if description:
        sections.append({
            "id": "project-overview-title",
            "kind": "overview",
            "title": _copy(project, "story_title", lang) or texts["project_story_title"],
            "year": project.year,
            "description": description,
            "photo": _take_photo(photos, (ProjectImage.CATEGORY_EXTERIOR,)),
        })
    if highlights or facts:
        sections.append({
            "id": "project-specs-title",
            "kind": "specs",
            "title": texts["project_specs_title"],
            "highlights": highlights,
            "facts": [] if highlights else facts,
            "photo": _take_photo(photos, (ProjectImage.CATEGORY_INTERIOR, ProjectImage.CATEGORY_LOBBY)),
        })
    if location:
        sections.append({
            "id": "project-location-title",
            "kind": "location",
            "title": texts["project_location"],
            "location": location,
            "photo": _take_photo(photos, (ProjectImage.CATEGORY_EXTERIOR,)),
        })
    return sections
