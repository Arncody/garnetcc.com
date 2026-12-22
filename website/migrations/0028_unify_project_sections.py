from django.db import migrations, models
from django.db.models import Exists, OuterRef


def copy_legacy_sections(apps, schema_editor):
    db = schema_editor.connection.alias
    projects = apps.get_model("website", "Project").objects.using(db)
    sections = apps.get_model("website", "ProjectFeature").objects.using(db)
    published = sections.filter(project_id=OuterRef("pk"), is_active=True)

    # Only these projects showed legacy copy. Authored pages already had their own body.
    for project in projects.filter(~Exists(published)).order_by("pk").iterator(chunk_size=200):
        title, title_en = project.story_title.strip(), project.story_title_en.strip()
        description = project.full_description.strip()
        description_en = project.full_description_en.strip()
        if description or description_en:
            sections.create(
                project_id=project.pk, kind="overview", order=10,
                title=title, title_en=title_en, description=description, description_en=description_en,
            )
        elif title or title_en:
            title_only = dict(
                project_id=project.pk, order=10, title=title, title_en=title_en,
                description="", description_en="", is_active=False,
            )
            if not sections.filter(**title_only).exists():
                sections.create(kind="overview", **title_only)
        highlights, highlights_en = project.feature_list.strip(), project.feature_list_en.strip()
        if highlights or highlights_en:
            sections.create(
                project_id=project.pk, kind="specs", order=20,
                highlights=highlights, highlights_en=highlights_en,
            )


class Migration(migrations.Migration):
    dependencies = [("website", "0027_reference_content")]

    operations = [
        migrations.AddField(
            model_name="projectfeature",
            name="kind",
            field=models.CharField(
                "نوع بخش", max_length=12, default="authored",
                choices=[("overview", "معرفی پروژه"), ("specs", "مشخصات و امکانات"), ("authored", "بخش دلخواه")],
            ),
        ),
        migrations.AlterField(
            model_name="projectfeature",
            name="title",
            field=models.CharField(
                "عنوان", max_length=150, blank=True,
                help_text="برای معرفی و مشخصات می‌توانید از نام پیش‌فرض بخش استفاده کنید.",
            ),
        ),
        # Keep all editorial rows on reverse so that admin edits are never deleted.
        migrations.RunPython(copy_legacy_sections, migrations.RunPython.noop),
    ]
