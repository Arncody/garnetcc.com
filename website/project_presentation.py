"""Render the project editor's sections and supplement them with structured project facts."""

from django.conf import settings
from django.contrib.staticfiles import finders
from django.contrib.staticfiles.storage import staticfiles_storage

from .models import ProjectFeature, ProjectImage


PHOTO_CATEGORIES = {
    ProjectFeature.Kind.OVERVIEW: (ProjectImage.CATEGORY_EXTERIOR,),
    ProjectFeature.Kind.SPECS: (ProjectImage.CATEGORY_INTERIOR, ProjectImage.CATEGORY_LOBBY),
    "location": (ProjectImage.CATEGORY_EXTERIOR,),
}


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


def _take_photo(photos, kind):
    if not photos:
        return None
    categories = PHOTO_CATEGORIES.get(kind, ())
    index = next((index for index, photo in enumerate(photos) if photo["category"] in categories), 0)
    return photos.pop(index)


def _project_facts(project, lang, texts):
    facts = [
        (texts["project_type_label"], _copy(project, "project_type", lang), "building"),
        (texts["project_floors"], project.floor_count, "building"),
        (texts["project_units"], project.unit_count, "house"),
        (texts["project_area"], _copy(project, "unit_area", lang), "expand"),
        (texts["project_bedrooms"], _copy(project, "bedrooms", lang), "bed"),
    ]
    return [(label, value, icon) for label, value, icon in facts if value]


def project_detail_sections(project, hero_photos, lang, texts):
    features = list(project.editorial_features.filter(is_active=True))
    kinds = {feature.kind for feature in features}
    use_defaults = kinds != {ProjectFeature.Kind.CUSTOM}
    facts = _project_facts(project, lang, texts) if use_defaults else []
    location = _copy(project, "location", lang) if use_defaults else ""
    titles = {
        ProjectFeature.Kind.OVERVIEW: texts["project_story_title"],
        ProjectFeature.Kind.SPECS: texts["project_specs_title"],
    }
    sections = []
    photos = None

    def take_photo(kind):
        nonlocal photos
        if photos is None:
            photos = _project_photos(project, hero_photos, lang)
        return _take_photo(photos, kind)

    for feature in features:
        kind = feature.kind
        url = _photo_url(feature.image)
        reference_url = "" if url else _reference_url(feature.reference_image)
        photo = None
        if url or reference_url:
            photo = {
                "url": url or reference_url,
                "alt": _copy(feature, "image_alt", lang),
                "is_reference": bool(reference_url),
            }
        elif kind in PHOTO_CATEGORIES or feature.image or feature.reference_image:
            photo = take_photo(kind)
        highlights = feature.highlight_list_en if lang == "en" else feature.highlight_list
        sections.append({
            "id": f"detail-feature-{feature.pk}",
            "kind": kind,
            "title": _copy(feature, "title", lang) or titles.get(kind, ""),
            "year": project.year if kind == ProjectFeature.Kind.OVERVIEW else None,
            "kicker": _copy(feature, "kicker", lang),
            "description": _copy(feature, "description", lang),
            "highlights": highlights,
            "facts": facts if kind == ProjectFeature.Kind.SPECS and not highlights else (),
            "photo": photo,
        })

    if facts and ProjectFeature.Kind.SPECS not in kinds:
        sections.append({
            "id": "project-specs-title",
            "kind": ProjectFeature.Kind.SPECS,
            "title": titles[ProjectFeature.Kind.SPECS],
            "facts": facts,
            "photo": take_photo(ProjectFeature.Kind.SPECS),
        })
    if location:
        sections.append({
            "id": "project-location-title",
            "kind": "location",
            "title": texts["project_location"],
            "location": location,
            "photo": take_photo("location"),
        })
    return sections
