"""Lädt Lektions- und Bibliotheksdaten aus JSON-Dateien in die Datenbank."""
import json
from pathlib import Path

from sqlalchemy.orm import Session

from .models import Lesson, UserProgress

DATA_DIR = Path(__file__).parent.parent / "data"

GAME_TYPES = ["gefangenendilemma", "ultimatum", "vertrauen", "verhandlung", "chicken", "public_goods", "beauty_contest", "stag_hunt", "centipede", "rps", "koordination", "auktion", "diktator", "dollarauktion", "minderheit", "habicht-taube", "geschlechter-kampf", "freiwilligen-dilemma", "gleiche-muenzen", "gewinner-fluch", "hollaendische-auktion", "englische-auktion"]


def seed_lessons(db: Session) -> None:
    """Lektionen aus lektionen.json laden – fehlende Einträge werden ergänzt.

    Existierende Lektionen bleiben in Inhalt und Reihenfolge erhalten; nur das
    Spiel-Link-Feld ``related_game`` wird mit der JSON-Quelle synchronisiert,
    weil hier gelegentlich Slug-Korrekturen (z.B. stag_hunt → stag-hunt) nötig
    werden, damit der Button "Jetzt ausprobieren" nicht ins Leere führt.
    """
    with open(DATA_DIR / "lektionen.json", encoding="utf-8") as f:
        lessons = json.load(f)

    existing = {lesson.slug: lesson for lesson in db.query(Lesson).all()}
    added = 0
    changed = 0
    for item in lessons:
        slug = item["slug"]
        json_related = item.get("related_game")
        if slug in existing:
            row = existing[slug]
            if row.related_game != json_related:
                row.related_game = json_related
                changed += 1
            continue
        lesson = Lesson(
            slug=slug,
            title=item["title"],
            category=item["category"],
            difficulty=item["difficulty"],
            content_md=item["content_md"],
            sources_json=json.dumps(item["sources"], ensure_ascii=False),
            related_game=json_related,
            order_index=item["order_index"],
        )
        db.add(lesson)
        added += 1

    if added or changed:
        db.commit()


def seed_progress(db: Session) -> None:
    """Initialer UserProgress-Eintrag pro Spieltyp."""
    for game_type in GAME_TYPES:
        existing = db.query(UserProgress).filter_by(game_type=game_type).first()
        if not existing:
            db.add(UserProgress(game_type=game_type))
    db.commit()
