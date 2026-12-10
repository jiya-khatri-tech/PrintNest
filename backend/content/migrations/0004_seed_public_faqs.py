from django.db import migrations


FAQS = [
    {
        "question": "What is 3D printing?",
        "answer": (
            "3D printing makes an object by building successive layers from "
            "a digital design. This lets a design take shape directly from "
            "a digital model."
        ),
    },
    {
        "question": "How are PrintNest products made?",
        "answer": (
            "PrintNest products are 3D printed one layer at a time. Materials, "
            "colors, and other details can vary by product, so check the "
            "individual product information for specifics."
        ),
    },
    {
        "question": "Where can I see the products currently available?",
        "answer": (
            "Browse the featured products and collections on the homepage. "
            "They show items currently marked active by PrintNest, and "
            "availability may change."
        ),
    },
]


def create_public_faqs(apps, schema_editor):
    WebFAQ = apps.get_model("content", "WebFAQ")
    for position, faq in enumerate(FAQS, start=1):
        WebFAQ.objects.get_or_create(
            question=faq["question"],
            defaults={
                "answer": faq["answer"],
                "position": position,
                "is_published": True,
            },
        )


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0003_webfaq"),
    ]

    operations = [
        migrations.RunPython(create_public_faqs, migrations.RunPython.noop),
    ]
