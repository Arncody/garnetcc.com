from django import template
from django.urls import reverse
from django.utils.text import Truncator

from website.seo import canonical_url, share_image_url

register = template.Library()


def localized(obj, field, english, *, fallback=True):
    if obj is None:
        return ""
    value = getattr(obj, f"{field}_en", "").strip() if english else ""
    if not english or (not value and fallback):
        return getattr(obj, field, "").strip()
    return value


@register.simple_tag(takes_context=True)
def site_seo(context):
    request = context["request"]
    site = context["site_settings"]
    english = context["is_en"]
    texts = context["T"]
    page = request.resolver_match.url_name
    brand = site.brand_name
    owner = site
    image = getattr(site, "share_image", None) or site.logo

    if page == "project_detail":
        owner = context["project"]
        page_title = localized(owner, "title", english)
        location = localized(owner, "location", english)
        if location:
            page_title = f"{page_title}، {location}" if not english else f"{page_title}, {location}"
        title = f"{page_title} | {brand}"
        sections = context.get("detail_sections", ())
        description = (
            localized(owner, "short_description", english)
            or next((section["description"] for section in sections if section.get("description")), "")
            or f"{texts['project_collection']} · {page_title}"
        )
        image = getattr(owner, "share_image", None) or image
    elif page == "projects_list":
        owner = context["hero_section"]
        title = localized(owner, "title", english) or texts["portfolio_title"]
        description = texts.get("seo_portfolio_description") or title
    elif page == "about":
        owner = context["sections"].get("about_hero")
        title = texts["home_about_link"]
        description = (
            localized(owner, "content", english, fallback=False)
            or texts.get("seo_about_description")
            or title
        )
    else:
        title = f"{brand} | {texts['home_title_suffix']}"
        description = (
            localized(site, "tagline", english, fallback=False)
            or texts.get("seo_home_description")
            or title
        )

    description = localized(owner, "meta_description", english, fallback=False) or description
    return {
        "title": localized(owner, "meta_title", english, fallback=False) or title,
        "description": Truncator(" ".join(description.split())).chars(160),
        "canonical": canonical_url(request, request.path),
        "image": share_image_url(request, image),
        "organization_url": canonical_url(request, reverse("website:home")),
        "logo": share_image_url(request, site.logo),
    }
