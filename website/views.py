"""
website/views.py
وظیفه: نمایش صفحه اصلی (تک‌صفحه‌ای)، صفحه جزئیات پروژه و پردازش امن فرم مشاوره.
"""
from unicodedata import category, normalize

from django.conf import settings
from django.core.cache import cache
from django.db.models import Count, prefetch_related_objects
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.http import HttpResponseRedirect
from django.utils.http import url_has_allowed_host_and_scheme

from .models import (
    AboutCapability, AboutLeader, HeroSection, NewsletterSubscriber, PhilosophyFeature, Project, ProjectImage, SiteSection,
)
from .context_processors import site_copy
from .forms import ConsultationForm, NewsletterSubscriptionForm
from .project_presentation import project_detail_sections
from .seo import canonical_url

# محدودیت درخواست فرم مشاوره برای هر IP (ضد اسپم ساده، بدون نیاز به Redis)
RATE_LIMIT_MAX_REQUESTS = 3
RATE_LIMIT_WINDOW_SECONDS = 60 * 60  # ۱ ساعت


def _get_client_ip(request):
    # Never trust X-Forwarded-For from arbitrary clients: it is trivially spoofable.
    # Configure a trusted proxy at the host and explicitly opt in only if needed.
    if getattr(settings, "TRUST_PROXY_HEADERS", False):
        forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded:
            return forwarded.split(",")[0].strip()[:64]
    return (request.META.get("REMOTE_ADDR") or "")[:64]


def _is_rate_limited(ip_address):
    if not ip_address:
        return False
    cache_key = f"consultation_rl_{ip_address}"
    count = cache.get(cache_key, 0)
    if count >= RATE_LIMIT_MAX_REQUESTS:
        return True
    cache.set(cache_key, count + 1, RATE_LIMIT_WINDOW_SECONDS)
    return False


def _mixed_home_projects(limit=24):
    """همه‌ی پروژه‌های فعال برای ردیف چرخان صفحه اصلی (به‌صورت یکی‌درمیان در حال اجرا / اتمام‌شده)."""
    base = Project.objects.filter(is_active=True).prefetch_related("images")
    pools = [
        list(base.filter(status=Project.STATUS_ONGOING)[:limit]),
        list(base.filter(status=Project.STATUS_COMPLETED)[:limit]),
    ]
    mixed, turn = [], 0
    while len(mixed) < limit and (pools[0] or pools[1]):
        pool = pools[turn % 2]
        if pool:
            mixed.append(pool.pop(0))
        turn += 1
    return mixed


def _home_context():
    about_section = SiteSection.objects.filter(key=SiteSection.KEY_ABOUT, is_active=True).first()
    return {
        "hero": HeroSection.load(),
        "home_projects": _mixed_home_projects(),
        "about_section": about_section,
        "about_bg": about_section.image if about_section else None,
    }


@require_http_methods(["GET", "POST"])
def home(request):
    context = _home_context()

    if request.method == "POST":
        lang, texts = site_copy(request)
        form = ConsultationForm(request.POST, language=lang, texts=texts)
        ip_address = _get_client_ip(request)

        if _is_rate_limited(ip_address):
            messages.error(request, texts["request_limit"])
            context["form"] = form
            context["consult_keep_open"] = True
            return render(request, "website/home.html", context)

        if form.is_valid():
            consultation = form.save(commit=False)
            consultation.ip_address = ip_address
            consultation.save()
            messages.success(request, texts["request_success"])
            return redirect("website:home")

        messages.error(request, texts["request_invalid"])
        context["form"] = form
        context["consult_keep_open"] = True

    return render(request, "website/home.html", context)



@require_http_methods(["POST"])
def subscribe_newsletter(request):
    """Validate and store newsletter emails; duplicate submissions are idempotent."""
    _, texts = site_copy(request)
    ip_address = _get_client_ip(request)
    if ip_address:
        key = f"newsletter_rl_{ip_address}"
        count = cache.get(key, 0)
        if count >= 5:
            messages.error(request, texts["newsletter_limit"])
            return redirect("website:home")
        cache.set(key, count + 1, 60 * 60)
    form = NewsletterSubscriptionForm(request.POST)
    if form.is_valid():
        email = form.cleaned_data["email"]
        subscriber, created = NewsletterSubscriber.objects.get_or_create(
            email=email, defaults={"is_active": True}
        )
        if not subscriber.is_active:
            subscriber.is_active = True
            subscriber.save(update_fields=["is_active", "updated_at"])
        if created:
            messages.success(request, texts["newsletter_success"])
        else:
            messages.info(request, texts["newsletter_exists"])
    else:
        messages.error(request, texts["newsletter_invalid"])
    referer = request.META.get("HTTP_REFERER", "")
    if referer and url_has_allowed_host_and_scheme(referer, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        return HttpResponseRedirect(referer + ("#newsletter" if "#" not in referer else ""))
    return redirect("website:home")

def set_language(request):
    lang = request.GET.get("lang", "fa")
    if lang not in {"fa", "en"}:
        lang = "fa"
    request.session["site_lang"] = lang
    referer = request.META.get("HTTP_REFERER", "")
    if referer and url_has_allowed_host_and_scheme(
        referer, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return HttpResponseRedirect(referer)
    return HttpResponseRedirect("/")


def _editorial_sections(*keys):
    return SiteSection.objects.filter(key__in=keys, is_active=True).in_bulk(field_name="key")


def project_detail(request, slug):
    active = Project.objects.filter(is_active=True).prefetch_related("images")
    project = get_object_or_404(active, slug=slug)
    gallery, progress_gallery = [], []
    for item in project.images.all():
        if not item.image:
            continue
        if item.category == ProjectImage.CATEGORY_PROGRESS:
            progress_gallery.append(item)
        else:
            gallery.append(item)

    hero_photos = gallery
    if project.main_image:
        primary = next((photo for photo in gallery if photo.image.name == project.main_image.name), None)
        if primary:
            hero_photos = [primary, *(photo for photo in gallery if photo.pk != primary.pk)]
        else:
            hero_photos = [ProjectImage(project=project, image=project.main_image.name), *gallery]

    candidates = active.exclude(pk=project.pk)
    related_projects = list(candidates.filter(status=project.status)[:2])
    related_projects += list(candidates.exclude(status=project.status)[:1])
    section = SiteSection.KEY_PROJECT_DETAIL_CTA
    lang, texts = site_copy(request)
    return render(request, "website/projects/detail.html", {
        "project": project,
        "detail_sections": project_detail_sections(project, hero_photos, lang, texts),
        "hero_photos": hero_photos,
        "progress_gallery": progress_gallery,
        "related_projects": related_projects,
        "related_section": _editorial_sections(section).get(section),
    })


def about(request):
    sections = _editorial_sections(
        SiteSection.KEY_ABOUT_HERO, SiteSection.KEY_ABOUT_STORY, SiteSection.KEY_ABOUT_PHILOSOPHY,
        SiteSection.KEY_ABOUT_PRINCIPLES, SiteSection.KEY_ABOUT_QUOTE, SiteSection.KEY_ABOUT_CTA,
        SiteSection.KEY_ABOUT_LEADERSHIP, SiteSection.KEY_ABOUT_CAPABILITIES,
    )
    counts = dict(Project.objects.filter(is_active=True).values("status").annotate(
        total=Count("pk")
    ).values_list("status", "total"))
    return render(request, "website/about.html", {
        "sections": sections,
        "completed_count": counts.get(Project.STATUS_COMPLETED, 0),
        "ongoing_count": counts.get(Project.STATUS_ONGOING, 0),
        "principles": PhilosophyFeature.objects.filter(is_active=True),
        "leaders": AboutLeader.objects.filter(is_active=True) if SiteSection.KEY_ABOUT_LEADERSHIP in sections else (),
        "capabilities": AboutCapability.objects.filter(is_active=True) if SiteSection.KEY_ABOUT_CAPABILITIES in sections else (),
    })


def robots_txt(request):
    from django.http import HttpResponse
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        f"Sitemap: {canonical_url(request, reverse('sitemap'))}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


_PROJECT_SEARCH_CHARACTERS = str.maketrans(
    {"ي": "ی", "ى": "ی", "ك": "ک", "\u200c": None, "\u200d": None, "ـ": None}
    | dict(zip("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"))
)


def _project_search_text(text):
    text = normalize("NFKD", text).casefold().translate(_PROJECT_SEARCH_CHARACTERS)
    return "".join(" " if category(char).startswith("P") else char for char in text if category(char) != "Mn")


def projects_list(request):
    query = request.GET.get("q", "")[:100].strip()
    terms = _project_search_text(query).split()
    projects = list(Project.objects.filter(is_active=True))
    hero_key = SiteSection.KEY_PROJECTS_HERO
    context = {"hero_section": _editorial_sections(hero_key).get(hero_key)}
    if terms:
        def matches(project):
            searchable = _project_search_text(" ".join((
                project.title, project.title_en, project.code, project.location, project.location_en,
            )))
            return all(term in searchable for term in terms)

        projects = [project for project in projects if matches(project)]
        context.update(project_query=query, search_results=projects)
    else:
        context.update(
            ongoing_projects=[project for project in projects if project.status == Project.STATUS_ONGOING],
            completed_projects=[project for project in projects if project.status == Project.STATUS_COMPLETED],
        )
    prefetch_related_objects(projects, "images")
    return render(request, "website/projects/list.html", context)


def favicon_ico(request):
    """/favicon.ico: گوگل و مرورگرها این مسیر را مستقیم درخواست می‌کنند."""
    from django.http import HttpResponseRedirect, Http404
    from .models import SiteSettings
    fav = SiteSettings.load().favicon
    if not fav:
        raise Http404
    return HttpResponseRedirect(fav.url)
