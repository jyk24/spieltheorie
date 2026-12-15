"""Lädt Lektions- und Bibliotheksdaten aus JSON-Dateien in die Datenbank."""
import json
from pathlib import Path

from sqlalchemy.orm import Session

from .models import Lesson, UserProgress

DATA_DIR = Path(__file__).parent.parent / "data"

GAME_TYPES = ["gefangenendilemma", "ultimatum", "vertrauen", "verhandlung", "chicken", "public_goods", "beauty_contest", "stag_hunt", "centipede", "rps", "koordination", "auktion", "diktator", "dollarauktion", "minderheit", "habicht-taube", "geschlechter-kampf", "freiwilligen-dilemma", "gleiche-muenzen", "gewinner-fluch", "hollaendische-auktion", "englische-auktion"]


def seed_lessons(db: Session) -> None:
    """Lektionen aus lektionen.json laden – fehlende Einträge werden ergänzt
    und das Feld ``related_game`` bestehender Einträge auf den aktuellen Wert
    gezogen, damit korrigierte Spiel-Slugs (z. B. ``stag-hunt``) auch in
    bereits bestehenden Datenbanken wirksam werden."""
    with open(DATA_DIR / "lektionen.json", encoding="utf-8") as f:
        lessons = json.load(f)

    existing = {l.slug: l for l in db.query(Lesson).all()}
    changed = False
    for item in lessons:
        slug = item["slug"]
        new_related = item.get("related_game")
        if slug in existing:
            lesson = existing[slug]
            if lesson.related_game != new_related:
                lesson.related_game = new_related
                changed = True
            continue
        lesson = Lesson(
            slug=slug,
            title=item["title"],
            category=item["category"],
            difficulty=item["difficulty"],
            content_md=item["content_md"],
            sources_json=json.dumps(item["sources"], ensure_ascii=False),
            related_game=new_related,
            order_index=item["order_index"],
        )
        db.add(lesson)
        changed = True

    if changed:
        db.commit()


def seed_progress(db: Session) -> None:
    """Initialer UserProgress-Eintrag pro Spieltyp."""
    for game_type in GAME_TYPES:
        existing = db.query(UserProgress).filter_by(game_type=game_type).first()
        if not existing:
            db.add(UserProgress(game_type=game_type))
    db.commit()
