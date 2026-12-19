from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("website", "0023_about_page_content"),
    ]

    operations = [
        migrations.AlterField(
            model_name="projectimage",
            name="category",
            field=models.CharField(
                "دسته‌بندی",
                choices=[
                    ("exterior", "نمای بیرونی"),
                    ("lobby", "مشاعات و لابی"),
                    ("interior", "فضای داخلی واحدها"),
                    ("other", "سایر"),
                    ("progress", "پیشرفت پروژه (گالری جداگانه)"),
                ],
                default="other",
                max_length=20,
            ),
        ),
        migrations.AlterField(
            model_name="sitesection",
            name="key",
            field=models.CharField(
                "کلید بخش",
                choices=[
                    ("projects_hero", "پروژه‌ها — تصویر و معرفی آغاز صفحه"),
                    ("projects_note", "پروژه‌ها — متن پایانی"),
                    ("project_detail_cta", "جزئیات پروژه — بخش پروژه‌های دیگر"),
                    ("about_hero", "درباره گارنت — تصویر و تیتر آغاز صفحه"),
                    ("about_story", "درباره گارنت — داستان برند"),
                    ("about_philosophy", "درباره گارنت — فلسفه و تصویر"),
                    ("about_principles", "درباره گارنت — اصول ما (برچسب، عنوان و توضیح)"),
                    ("about_leadership", "درباره گارنت — مقدمه مدیران"),
                    ("about_capabilities", "درباره گارنت — مقدمه توانمندی‌ها"),
                    ("about_quote", "درباره گارنت — بیانیه گارنت"),
                    ("about_cta", "درباره گارنت — بخش پایانی"),
                    ("about", "معرفی شرکت (About)"),
                    ("why_garnet", "فلسفه طراحی و اصالت ساخت"),
                    ("cta", "دعوت به اقدام (CTA)"),
                ],
                max_length=30,
                unique=True,
            ),
        ),
    ]
