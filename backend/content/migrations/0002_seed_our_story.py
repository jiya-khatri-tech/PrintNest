from django.db import migrations


def create_our_story(apps, schema_editor):
    WebPage = apps.get_model("content", "WebPage")
    WebPage.objects.get_or_create(
        slug="our-story",
        defaults={
            "title": "Our Story",
            "summary": (
                "A small idea, a curious team, and a belief that useful "
                "things can be delightful too."
            ),
            "body": (
                "PrintNest began with a simple question: what if the everyday "
                "things around us felt a little more personal?\n\n"
                "We are a small team of makers who love turning sketches, "
                "experiments, and the occasional what-if into thoughtful "
                "objects. 3D printing lets us make in small batches, try "
                "ideas quickly, and give every design the attention it "
                "deserves.\n\n"
                "From a tidy desk to a cozier corner at home, our hope is to "
                "make pieces that feel useful, considered, and unmistakably "
                "yours. Every object starts as an idea and takes shape one "
                "layer at a time.\n\n"
                "Have an idea of your own? We would love to hear what you "
                "are imagining."
            ),
            "is_published": True,
        },
    )


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_our_story, migrations.RunPython.noop),
    ]
