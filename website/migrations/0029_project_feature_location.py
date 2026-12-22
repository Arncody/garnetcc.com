from django.db import migrations, models


def collapse_copy(value):
    return " ".join(value.split())


def hide_legacy_sample_sections(apps, schema_editor):
    db = schema_editor.connection.alias
    features = apps.get_model("website", "ProjectFeature").objects.using(db)
    candidates = features.filter(
        is_active=True, title="", title_en="", kicker="", kicker_en="",
        description="", highlights="", image="", image_alt="", image_alt_en="", reference_illustration="",
    ).select_related("project")
    sample_highlights = (
        "Crafted with disciplined engineering Contemporary residential planning "
        "High-quality materials and common areas"
    )
    # Only retire unchanged English-only seed copy imported from the old project fields.
    for feature in candidates.iterator(chunk_size=200):
        project = feature.project
        if feature.kind == "overview" and feature.order == 10 and project.title_en and not feature.highlights_en.strip():
            sample_intro = (
                f"{project.title_en} — a Garnet residential development "
                "shaped around contemporary planning and precise execution."
            )
            if collapse_copy(feature.description_en) == collapse_copy(project.full_description_en) == collapse_copy(sample_intro):
                features.filter(pk=feature.pk).update(is_active=False)
        elif feature.kind == "specs" and feature.order == 20 and not feature.description_en.strip():
            if collapse_copy(feature.highlights_en) == collapse_copy(project.feature_list_en) == sample_highlights:
                features.filter(pk=feature.pk).update(is_active=False)


class Migration(migrations.Migration):
    dependencies = [("website", "0028_unify_project_sections")]

    operations = [
        migrations.AlterField(
            model_name="projectfeature",
            name="kind",
            field=models.CharField(
                "نوع بخش", max_length=12, default="authored",
                choices=[
                    ("overview", "معرفی پروژه"),
                    ("specs", "مشخصات و امکانات"),
                    ("location", "موقعیت پروژه"),
                    ("authored", "بخش دلخواه"),
                ],
            ),
        ),
        migrations.AlterField(
            model_name="projectfeature",
            name="title",
            field=models.CharField(
                "عنوان", max_length=150, blank=True,
                help_text="در معرفی، مشخصات و موقعیت، کادر خالی از نام عمومی همان بخش استفاده می‌کند.",
            ),
        ),
        # Keep the copy available for review in admin. Reversing does not republish it.
        migrations.RunPython(hide_legacy_sample_sections, migrations.RunPython.noop),
    ]
