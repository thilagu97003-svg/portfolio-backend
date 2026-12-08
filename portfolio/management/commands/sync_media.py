from pathlib import Path
from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from portfolio.models import Project, ProjectImage


class Command(BaseCommand):
    help = "Re-upload local media images to the configured storage (Cloudinary)"

    def handle(self, *args, **options):
        media_root = Path(settings.MEDIA_ROOT)
        for obj in list(Project.objects.all()) + list(ProjectImage.objects.all()):
            field = obj.image
            if not field:
                continue
            local = media_root / field.name
            if not local.exists():
                self.stdout.write(f"skip (no local file): {field.name}")
                continue
            with open(local, "rb") as f:
                field.save(Path(field.name).name, File(f), save=True)
            self.stdout.write(f"uploaded: {field.name}")