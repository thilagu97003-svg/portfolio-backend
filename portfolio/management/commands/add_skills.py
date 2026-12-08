from django.core.management.base import BaseCommand
from portfolio.models import Skill

SKILLS = [
    ("React.js", "frontend", "bi-filetype-jsx", "#61dafb"),
    ("React Native ", "frontend", "bi-phone-fill", "#61dafb"),
    ("TypeScript", "frontend", "bi-filetype-tsx", "#3178c6"),
    ("JavaScript", "frontend", "bi-filetype-js", "#f7df1e"),
    ("HTML5", "frontend", "bi-filetype-html", "#e34f26"),
    ("CSS3", "frontend", "bi-filetype-css", "#1572b6"),
    ("Bootstrap 5", "frontend", "bi-bootstrap-fill", "#7952b3"),
    ("Responsive UI", "frontend", "bi-phone", "#38bdf8"),
    ("Python", "backend", "bi-filetype-py", "#3776ab"),
    ("Django", "backend", "bi-hdd-rack-fill", "#44b78b"),
    ("Django REST", "backend", "bi-diagram-2", "#a30000"),
    ("FastAPI", "backend", "bi-lightning-charge-fill", "#05998b"),
    ("REST APIs", "backend", "bi-diagram-3-fill", "#f97316"),
    ("JWT Authentication", "backend", "bi-shield-lock", "#d63aff"),
    ("MySQL", "backend", "bi-database-fill", "#00758f"),
    ("MongoDB", "backend", "bi-database-fill-gear", "#47a248"),
    ("PostgreSQL", "backend", "bi-database-fill-check", "#336791"),
    ("Redis", "backend", "bi-hdd-network", "#dc382d"),
    ("Firebase", "backend", "bi-fire", "#ffca28"),
    ("Generative AI", "ai", "bi-stars", "#f59e0b"),
    ("LLMs & Prompting", "ai", "bi-chat-square-text-fill", "#a78bfa"),
    ("LangChain", "ai", "bi-link-45deg", "#22c55e"),
    ("LangGraph", "ai", "bi-diagram-2-fill", "#38bdf8"),
    ("RAG", "ai", "bi-search", "#38bdf8"),
    ("AI Agents", "ai", "bi-robot", "#f43f5e"),
    ("MCP", "ai", "bi-plug", "#facc15"),
    ("Ollama (Llama)", "ai", "bi-cpu", "#e5e7eb"),
    ("Vector Databases", "ai", "bi-boxes", "#06b6d4"),
    ("ML Basics", "ai", "bi-graph-up-arrow", "#f97316"),
    ("Git & GitHub", "tools", "bi-github", "#f05032"),
    ("VS Code", "tools", "bi-laptop", "#007acc"),
    ("Docker", "tools", "bi-box-seam", "#2496ed"),
    ("Figma to Code", "tools", "bi-bounding-box-circles", "#a259ff"),
    ("Vercel", "tools", "bi-cloud-arrow-up-fill", "#ffffff"),
    ("Render", "tools", "bi-cloud-arrow-up", "#46e3b7"),
    ("Swagger API Docs", "tools", "bi-braces", "#85ea2d"),
    ("QA Testing", "qa", "bi-patch-check-fill", "#22c55e"),
    ("Cross-Browser", "qa", "bi-browser-chrome", "#3b82f6"),
]


class Command(BaseCommand):
    help = "Add or update all portfolio skills"

    def handle(self, *args, **options):
        created = updated = 0
        for order, (name, category, icon, color) in enumerate(SKILLS):
            _, was_created = Skill.objects.update_or_create(
                name=name,
                defaults={
                    "category": category,
                    "icon": icon,
                    "color": color,
                    "order": order,
                    "is_visible": True,
                },
            )
            if was_created:
                created += 1
            else:
                updated += 1
        self.stdout.write(self.style.SUCCESS(f"Done: {created} created, {updated} updated"))