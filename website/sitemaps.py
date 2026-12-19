"""
website/sitemaps.py
وظیفه: تولید sitemap.xml شامل صفحه اصلی و صفحات جزئیات پروژه‌ها (برای SEO).
"""
from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Project


class CanonicalSitemap(Sitemap):
    def get_protocol(self, protocol=None):
        return urlsplit(getattr(settings, "SITE_CANONICAL_ORIGIN", "")).scheme or super().get_protocol(protocol)

    def get_domain(self, site=None):
        return urlsplit(getattr(settings, "SITE_CANONICAL_ORIGIN", "")).netloc or super().get_domain(site)


class StaticViewSitemap(CanonicalSitemap):
    priority = 1.0
    changefreq = "weekly"

    def items(self):
        return ["website:home", "website:projects_list", "website:about"]

    def location(self, item):
        return reverse(item)


class ProjectSitemap(CanonicalSitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Project.objects.filter(is_active=True)

    def location(self, obj):
        return obj.get_absolute_url()
