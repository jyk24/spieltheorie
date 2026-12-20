"""Literaturverzeichnis – Kernerkenntnisse aus wichtigen Sachbüchern."""
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/literatur")
templates = Jinja2Templates(directory="app/templates")

BUECHER = [
    {
        "id": "give-and-take",
        "autor": "Adam Grant",
        "titel_de": "Geben und Nehmen",
        "titel_original": "Give and Take",
        "jahr": 2013,
        "icon": "🤝",
        "kategorie": "Soziale Intelligenz",
        "farbe": "emerald",
        "kurzfassung": (
            "Adam Grant unterscheidet drei Typen: Geber, Nehmer und Tauscher. "
            "Überraschend: Geber finden sich sowohl ganz unten als auch ganz oben auf der "
            "Erfolgsskala. Der Unterschied liegt nicht im Geben selbst, sondern darin, "
            "wie klug und nachhaltig es geschieht."
        ),
        "kernkonzept": "Geber, Nehmer, Tauscher",
        "schluessel_erkenntnisse": [
            {
                "titel": "Die drei Typen",
                "text": (
                    "Geber helfen anderen, ohne direkte Gegenleistung zu erwarten. "
                    "Nehmer versuchen, mehr zu bekommen als sie geben. "
                    "Tauscher halten Geben und Nehmen im Gleichgewicht. "
                    "Die meisten Menschen agieren je nach Situation als Tauscher."
                ),
            },
            {
                "titel": "Das Geber-Paradox",
                "text": (
                    "In Studien mit Ingenieuren, Ärzten und Verkäufern zeigt sich: "
                    "Geber sind überproportional an beiden Enden der Leistungsskala vertreten – "
                    "ganz unten (ausgenutzt) und ganz oben (erfolgreich durch ihr Netzwerk). "
                    "Nehmer und Tauscher landen im soliden Mittelfeld."
                ),
            },
            {
                "titel": "Powerless Communication",
                "text": (
                    "Geber sprechen oft tentativ ('Ich könnte falsch liegen, aber…') statt autoritär. "
                    "Das wirkt paradoxerweise überzeugender: Es signalisiert Offenheit, lädt zum Dialog "
                    "ein und baut weniger Widerstand auf als dominante Rhetorik."
                ),
            },
            {
                "titel": "Die 5-Minuten-Gefälligkeit",
                "text": (
                    "Adam Rifkin (LinkedIn-Netzwerker des Jahres) nutzt eine einfache Regel: "
                    "Jede Gefälligkeit, die weniger als 5 Minuten kostet, ist es wert, getan zu werden. "
                    "Dieses konsequente Geben kleiner Hilfen schafft ein enormes Netzwerk an Goodwill."
                ),
            },
            {
                "titel": "Chunking vs. Sprinkling",
                "text": (
                    "Geber vermeiden Burnout, indem sie Hilfe bündeln (Chunking): einen festen "
                    "Tag pro Woche für Anfragen einplanen, statt täglich kleine Unterbrechungen zu haben. "
                    "Das Glücksgefühl durch Helfen ist bei konzentrierter Hilfe größer."
                ),
            },
            {
                "titel": "Sincerity Screening",
                "text": (
                    "Geber entwickeln mit der Zeit ein Gespür dafür, wer echte Hilfe braucht "
                    "und wer nur die eigene Gutmütigkeit ausnutzt. Sie lernen, bei Nehmern "
                    "in den Tauschermodus zu wechseln – ohne ihre Gebermentalität aufzugeben."
                ),
            },
            {
                "titel": "Netzwerke und Star-Performer",
                "text": (
                    "Top-Performer verlieren einen großen Teil ihres Vorsprungs, wenn sie die "
                    "Firma wechseln – weil ihr Netzwerk nicht mitkommt. Geber bauen Netzwerke, "
                    "die auf gegenseitigem Vertrauen basieren und daher tragfähiger sind."
                ),
            },
        ],
        "zitate": [
            "Der beste Weg, die eigene Karriere voranzubringen, ist oft, anderen bei ihrer zu helfen.",
            "Erfolgreiche Geber fragen sich nicht 'Was kann ich bekommen?', sondern 'Was kann ich beitragen?'",
        ],
        "anwendung": (
            "In Verhandlungen: Zeige echtes Interesse an den Bedürfnissen der Gegenseite (Geber-Modus). "
            "Stelle Fragen, statt zu fordern. Das schafft Vertrauen und öffnet kreative Lösungsräume. "
            "Gleichzeitig: Erkenne Nehmer-Muster früh – sie eskalieren bei Weichheit."
        ),
        "verwandte_seiten": [
            {"url": "/soziales", "label": "Soziale Intelligenz"},
            {"url": "/ted", "label": "TED Insights"},
            {"url": "/raetsel", "label": "Rätsel & Experimente"},
        ],
    },
    {
        "id": "thinking-fast-and-slow",
        "autor": "Daniel Kahneman",
        "titel_de": "Schnelles Denken, Langsames Denken",
        "titel_original": "Thinking, Fast and Slow",
        "jahr": 2011,
        "icon": "🧠",
        "kategorie": "Entscheidung",
        "farbe": "blue",
        "kurzfassung": (
            "Nobelpreisträger Kahneman beschreibt zwei Denksysteme: System 1 (schnell, intuitiv, emotional) "
            "und System 2 (langsam, logisch, anstrengend). Die meisten Fehler entstehen, weil wir "
            "System 1 für System 2 halten."
        ),
        "kernkonzept": "System 1 & System 2",
        "schluessel_erkenntnisse": [
            {
                "titel": "Zwei Denksysteme",
                "text": (
                    "System 1 läuft automatisch, schnell und mühelos – es erkennt Muster, "
                    "reagiert auf Gefahr, verarbeitet Sprache. System 2 ist langsam, logisch "
                    "und kostet mentale Energie. Das Problem: System 1 übernimmt viel öfter die "
                    "Kontrolle, als wir glauben."
                ),
            },
            {
                "titel": "Kognitive Verzerrungen",
                "text": (
                    "Ankereffekt, Verfügbarkeitsheuristik, Bestätigungsfehler, Planungsfehlschluss – "
                    "all diese Biases entstehen, wenn System 1 Abkürzungen nimmt. "
                    "Kahneman zeigt, dass selbst Experten (Richter, Ärzte, Ökonomen) "
                    "regelmäßig in diese Fallen tappen."
                ),
            },
            {
                "titel": "WYSIATI",
                "text": (
                    "'What You See Is All There Is': System 1 baut aus den verfügbaren "
                    "Informationen die kohärenteste Geschichte zusammen – ohne zu bemerken, "
                    "was fehlt. Je überzeugender die Geschichte, desto weniger hinterfragen wir sie."
                ),
            },
            {
                "titel": "Verlustaversion",
                "text": (
                    "Verluste schmerzen etwa doppelt so stark wie gleich große Gewinne Freude bereiten. "
                    "Das erklärt viele irrationale Entscheidungen: festhalten an verlierenden Investments, "
                    "risikoscheu bei Gewinnen, risikofreudig bei Verlusten."
                ),
            },
            {
                "titel": "Der Erfahrungs-Erinnerungs-Konflikt",
                "text": (
                    "Das erlebende Ich empfindet jeden Moment. Das erinnernde Ich bewertet rückblickend. "
                    "Ein schmerzhafter Eingriff, der sanft endet, wird als weniger schlimm erinnert "
                    "als ein kürzerer, der abrupt endet. Wir leben für das erinnernde Ich."
                ),
            },
        ],
        "zitate": [
            "Nichts in der Entscheidungstheorie ist so wichtig wie der Unterschied zwischen dem, was passiert, und dem, was wir darüber denken.",
            "Die Illusion der Verstehbarkeit der Vergangenheit führt zur Illusion der Vorhersehbarkeit der Zukunft.",
        ],
        "anwendung": (
            "Vor wichtigen Entscheidungen: Aktiviere bewusst System 2. Stelle dir vor, "
            "ein Außenstehender betrachtet deine Entscheidung ('Außenansicht'). "
            "In Verhandlungen: Setze Anker bewusst – und erkenne sie bei der Gegenseite."
        ),
        "verwandte_seiten": [
            {"url": "/verhaltensoko", "label": "Verhaltensökonomie"},
            {"url": "/ted/daniel-kahneman", "label": "TED: Erleben vs. Erinnern"},
            {"url": "/raetsel", "label": "Biases & Rätsel"},
        ],
    },
    {
        "id": "mindset",
        "autor": "Carol S. Dweck",
        "titel_de": "Selbstbild – Wie unser Denken Erfolg oder Misserfolg bestimmt",
        "titel_original": "Mindset: The New Psychology of Success",
        "jahr": 2006,
        "icon": "🌱",
        "kategorie": "Persönlichkeitsentwicklung",
        "farbe": "green",
        "kurzfassung": (
            "Stanford-Psychologin Carol Dweck entdeckte, dass die Überzeugung über die eigene "
            "Intelligenz und Fähigkeiten mehr bestimmt als die Fähigkeiten selbst. "
            "Ein 'Growth Mindset' – die Überzeugung, dass man sich entwickeln kann – "
            "führt zu mehr Lernbereitschaft, Resilienz und langfristigem Erfolg."
        ),
        "kernkonzept": "Fixed vs. Growth Mindset",
        "schluessel_erkenntnisse": [
            {
                "titel": "Fixed vs. Growth Mindset",
                "text": (
                    "Fixed Mindset: Intelligenz und Talent sind angeboren und unveränderlich. "
                    "Fehler bedeuten Versagen und bedrohen das Selbstbild. "
                    "Growth Mindset: Fähigkeiten sind durch Anstrengung und Lernen entwickelbar. "
                    "Fehler sind Informationen, keine Urteile."
                ),
            },
            {
                "titel": "Das Lob-Experiment",
                "text": (
                    "Kinder, die für Intelligenz gelobt wurden ('Du bist so klug!'), "
                    "wählten danach leichtere Aufgaben und schnitten schlechter ab. "
                    "Kinder, die für Anstrengung gelobt wurden ('Du hast wirklich hart gearbeitet!'), "
                    "suchten Herausforderungen und verbesserten sich."
                ),
            },
            {
                "titel": "Die Macht des 'Noch'",
                "text": (
                    "Ein einfaches Wort verändert die Perspektive: Statt 'Ich kann das nicht' "
                    "wird 'Ich kann das noch nicht' zu einem völlig anderen Signal an das Gehirn. "
                    "Es öffnet den Weg zum Lernen, anstatt ihn zu verschließen."
                ),
            },
            {
                "titel": "Mindset in Beziehungen",
                "text": (
                    "Fixed Mindset in Partnerschaften: 'Der Richtige sollte mich kennen, ohne "
                    "dass ich kommuniziere.' Growth Mindset: Beziehungen sind arbeitswürdig "
                    "und wachsen durch Kommunikation und Auseinandersetzung."
                ),
            },
            {
                "titel": "Mindset ist veränderbar",
                "text": (
                    "Das Ironische: Auch das Mindset selbst ist entwickelbar. "
                    "Wer versteht, wie Neuroplastizität funktioniert – dass das Gehirn "
                    "bei Herausforderungen buchstäblich neue Verbindungen bildet – "
                    "findet es leichter, ins Growth Mindset zu wechseln."
                ),
            },
        ],
        "zitate": [
            "Anstrengung ist das, was Intelligenz wirklich ausmacht.",
            "Der Weg zum Erfolg ist nicht nur Talent und Glück – es ist die Bereitschaft zu wachsen.",
        ],
        "anwendung": (
            "In Verhandlungen und Konflikten: Betrachte schwierige Gespräche als Lernchance, "
            "nicht als Bedrohung. Wer ein Growth Mindset kultiviert, bereitet sich intensiver vor, "
            "lernt aus Rückschlägen und gibt nicht auf, wenn die erste Strategie scheitert."
        ),
        "verwandte_seiten": [
            {"url": "/skills", "label": "Skills & Kompetenzen"},
            {"url": "/lernpfade", "label": "Lernpfade"},
            {"url": "/ted/carol-dweck", "label": "TED: Die Kraft des Wachstums"},
        ],
    },
    {
        "id": "grit",
        "autor": "Angela Duckworth",
        "titel_de": "Grit – Die neue Formel zum Erfolg",
        "titel_original": "Grit: The Power of Passion and Perseverance",
        "jahr": 2016,
        "icon": "💪",
        "kategorie": "Persönlichkeitsentwicklung",
        "farbe": "orange",
        "kurzfassung": (
            "Psychologin Angela Duckworth fand nach jahrelanger Forschung heraus: "
            "Was langfristigen Erfolg in West Point, Rechtschreibwettbewerben und "
            "Vertrieb am stärksten vorhersagt, ist weder IQ noch Talent – "
            "sondern 'Grit': die Kombination aus Leidenschaft und Ausdauer für langfristige Ziele."
        ),
        "kernkonzept": "Leidenschaft × Ausdauer = Grit",
        "schluessel_erkenntnisse": [
            {
                "titel": "Talent vs. Grit",
                "text": (
                    "Talent beschreibt, wie schnell man sich verbessert, wenn man sich anstrengt. "
                    "Grit beschreibt, ob man sich überhaupt anstrengt und durchhält. "
                    "Duckworths Formel: Talent × Anstrengung = Fähigkeit. Fähigkeit × Anstrengung = Leistung. "
                    "Anstrengung zählt doppelt."
                ),
            },
            {
                "titel": "Die vier psychologischen Eigenschaften",
                "text": (
                    "Grit-starke Menschen zeigen: (1) Interesse – echte Leidenschaft für ein Thema. "
                    "(2) Übung – gezieltes, reflektiertes Üben (deliberate practice). "
                    "(3) Zweck – die Überzeugung, dass die eigene Arbeit anderen nützt. "
                    "(4) Hoffnung – Glaube an die eigene Entwicklungsfähigkeit auch nach Rückschlägen."
                ),
            },
            {
                "titel": "Deliberate Practice",
                "text": (
                    "Anders als blindes Wiederholen: Gezieltes Üben bedeutet, "
                    "an der Schwäche zu arbeiten, sofortiges Feedback zu suchen "
                    "und sich immer wieder in die Diskomfortzone zu begeben. "
                    "Es ist anstrengend – und genau deshalb wirksam."
                ),
            },
            {
                "titel": "Grit ist erlernbar",
                "text": (
                    "Duckworth unterscheidet zwischen 'grit from the inside' "
                    "(intrinsische Überzeugungen, Growth Mindset) und "
                    "'grit from the outside' (eine Kultur, die Ausdauer wertschätzt und fördert). "
                    "Beides lässt sich gestalten."
                ),
            },
        ],
        "zitate": [
            "Es ist nicht Talent, das uns von Durchschnitt zu Weltklasse bringt.",
            "Grit ist Leidenschaft und Ausdauer für sehr langfristige Ziele.",
        ],
        "anwendung": (
            "Identifiziere dein 'top-level goal' – ein übergeordnetes Ziel, dem alle anderen Aktivitäten dienen. "
            "Unterscheide zwischen Aufgeben (wenn etwas nicht zum Weg zum Ziel beiträgt) "
            "und Durchhalten (wenn Widerstände normal und temporär sind)."
        ),
        "verwandte_seiten": [
            {"url": "/ted/angela-duckworth", "label": "TED: Biss – Leidenschaft & Ausdauer"},
            {"url": "/skills", "label": "Skills & Kompetenzen"},
            {"url": "/lernpfade", "label": "Lernpfade"},
        ],
    },
    {
        "id": "atomic-habits",
        "autor": "James Clear",
        "titel_de": "Die 1%-Methode",
        "titel_original": "Atomic Habits",
        "jahr": 2018,
        "icon": "⚛️",
        "kategorie": "Persönlichkeitsentwicklung",
        "farbe": "violet",
        "kurzfassung": (
            "James Clear argumentiert: Ziele setzen ist überbewertet. Systeme sind entscheidend. "
            "Kleine Gewohnheiten – 1% besser pro Tag – akkumulieren sich zu dramatischen Ergebnissen. "
            "Und Gewohnheiten lassen sich durch vier einfache Gesetze gezielt aufbauen oder brechen."
        ),
        "kernkonzept": "Kleine Gewohnheiten, große Wirkung",
        "schluessel_erkenntnisse": [
            {
                "titel": "Die 4 Gesetze der Gewohnheiten",
                "text": (
                    "Jede Gewohnheit besteht aus: Reiz → Verlangen → Reaktion → Belohnung. "
                    "Aufbauen: Mach es sichtbar (Reiz), attraktiv (Verlangen), einfach (Reaktion), befriedigend (Belohnung). "
                    "Abbauen: Das genaue Gegenteil – unsichtbar, unattraktiv, schwierig, unbefriedigend."
                ),
            },
            {
                "titel": "Identitäts-basierte Gewohnheiten",
                "text": (
                    "Der wirksamste Ansatz: Ändere nicht das Verhalten, ändere das Selbstbild. "
                    "Statt 'Ich versuche aufzuhören zu rauchen' → 'Ich bin kein Raucher.' "
                    "Jede neue Gewohnheit ist eine Stimme für die Person, die du werden willst."
                ),
            },
            {
                "titel": "Der 1%-Effekt",
                "text": (
                    "1% täglich besser: Nach einem Jahr bist du 37× besser als am Anfang (1,01^365). "
                    "1% täglich schlechter: Du fällst auf 0,03 deines Ausgangsniveaus. "
                    "Der Unterschied zwischen Erfolg und Misserfolg ist meist nicht die Entscheidung, "
                    "sondern die tägliche Routine."
                ),
            },
            {
                "titel": "Habit Stacking",
                "text": (
                    "Neue Gewohnheiten an bestehende koppeln: "
                    "'Nach [bestehende Gewohnheit] werde ich [neue Gewohnheit].' "
                    "Die bestehende Gewohnheit dient als Reiz für die neue."
                ),
            },
            {
                "titel": "Die Two-Minute Rule",
                "text": (
                    "Jede neue Gewohnheit sollte in weniger als zwei Minuten umsetzbar sein. "
                    "Nicht 30 Minuten lesen – sondern ein Buch aufschlagen. "
                    "Einmal begonnen, ist Weitermachen die natürliche nächste Handlung."
                ),
            },
        ],
        "zitate": [
            "Du wirst nicht auf das Niveau deiner Ziele steigen, sondern auf das Niveau deiner Systeme fallen.",
            "Jede Handlung ist eine Abstimmung für die Art von Person, die du werden möchtest.",
        ],
        "anwendung": (
            "Design deine Umgebung: Platziere den Apfel auf dem Tisch, nicht im Kühlschrank. "
            "Verknüpfe Gewohnheiten: 'Nach dem Morgenkaffee lerne ich 10 Minuten Verhandlungstechniken.' "
            "Tracke Gewohnheiten visuell – die 'Kette nicht brechen' ist ein starker Motivator."
        ),
        "verwandte_seiten": [
            {"url": "/lernpfade", "label": "Lernpfade"},
            {"url": "/fortschritt", "label": "Fortschritt tracken"},
            {"url": "/skills", "label": "Skills aufbauen"},
        ],
    },
    {
        "id": "harvard-konzept",
        "autor": "Roger Fisher & William Ury",
        "titel_de": "Das Harvard-Konzept",
        "titel_original": "Getting to Yes",
        "jahr": 1981,
        "icon": "🤝",
        "kategorie": "Verhandlung",
        "farbe": "amber",
        "kurzfassung": (
            "Das meistgelesene Verhandlungsbuch der Welt. Fisher und Ury entwickelten "
            "das 'principled negotiation' – eine Methode, die harte Verhandlungsergebnisse "
            "erzielt, ohne die Beziehung zu zerstören. Kern: Trenne Personen von Problemen, "
            "fokussiere auf Interessen statt Positionen."
        ),
        "kernkonzept": "Interessen statt Positionen",
        "schluessel_erkenntnisse": [
            {
                "titel": "Menschen und Probleme trennen",
                "text": (
                    "Sei hart in der Sache, weich zur Person. Verhandlungspartner sind keine Gegner, "
                    "sondern Menschen mit Emotionen, Werten und Perspektiven. "
                    "Wer die Beziehungsebene vernachlässigt, gewinnnt vielleicht einen Deal – "
                    "aber verliert oft mehr."
                ),
            },
            {
                "titel": "Positionen vs. Interessen",
                "text": (
                    "Position: 'Ich will 50.000 €.' Interesse: 'Ich will finanziell abgesichert sein "
                    "und anerkannt werden.' Hinter jeder Position stecken mehrere mögliche Interessen. "
                    "Wer die Interessen versteht, findet kreativere Lösungen."
                ),
            },
            {
                "titel": "Optionen erfinden",
                "text": (
                    "Bevor verhandelt wird: Brainstorming ohne Bewertung. "
                    "Viele Verhandlungen scheitern daran, dass beide Seiten nur ihre erste Lösung "
                    "verteidigen. Die beste Vereinbarung entsteht oft aus einer Option, "
                    "die keiner am Anfang auf dem Zettel hatte."
                ),
            },
            {
                "titel": "Objektive Kriterien",
                "text": (
                    "Bezieht euch auf externe, neutrale Standards: Marktwert, Expertenmeinungen, "
                    "Präzedenzfälle, gesetzliche Normen. Das verlagert die Diskussion von "
                    "'Wer setzt sich durch?' zu 'Was ist fair?'."
                ),
            },
            {
                "titel": "BATNA",
                "text": (
                    "Best Alternative To a Negotiated Agreement: Deine stärkste Verhandlungswaffe. "
                    "Wer weiß, was er tun würde, wenn die Verhandlung scheitert, "
                    "verhandelt aus einer Position der Stärke – und kann nein sagen, wenn nötig."
                ),
            },
        ],
        "zitate": [
            "Sei hart in der Sache, weich zur Person.",
            "Deine Macht in einer Verhandlung ist deine BATNA – nicht deine Position.",
        ],
        "anwendung": (
            "Vor jeder Verhandlung: Schreibe deine BATNA auf. Überlege, welche Interessen hinter "
            "der Position der Gegenseite stecken könnten. Bereite mindestens drei kreative Optionen vor. "
            "Benenne klare objektive Kriterien, auf die du dich beziehen kannst."
        ),
        "verwandte_seiten": [
            {"url": "/spieltheorie", "label": "Spieltheorie & Kooperation"},
            {"url": "/ted/william-ury", "label": "TED: Der Weg vom Nein zum Ja"},
            {"url": "/raetsel", "label": "Verhandlungsrätsel"},
        ],
    },
    {
        "id": "never-split-the-difference",
        "autor": "Chris Voss",
        "titel_de": "Kompromisslos verhandeln",
        "titel_original": "Never Split the Difference",
        "jahr": 2016,
        "icon": "🎯",
        "kategorie": "Verhandlung",
        "farbe": "red",
        "kurzfassung": (
            "Ex-FBI-Geiselunterhändler Chris Voss bricht mit klassischen Verhandlungstheorien: "
            "Menschen sind nicht rational, sie sind emotional. "
            "Taktische Empathie, kalibrierte Fragen und das 'Nein' als Ausgangspunkt "
            "machen Verhandlungen effektiver als jeder logische Kompromiss."
        ),
        "kernkonzept": "Taktische Empathie & kalibrierte Fragen",
        "schluessel_erkenntnisse": [
            {
                "titel": "Taktische Empathie",
                "text": (
                    "Emotionen der Gegenseite benennen, ohne zu werten: 'Es scheint, als ob Sie "
                    "sich in einer schwierigen Lage befinden.' Diese 'Labeling'-Technik baut "
                    "Rapport auf, entwaffnet negative Emotionen und macht das Gegenüber gesprächsbereit."
                ),
            },
            {
                "titel": "Kalibrierte Fragen",
                "text": (
                    "Offene Fragen, die mit 'Wie' oder 'Was' beginnen: 'Wie soll ich das schaffen?' "
                    "oder 'Was ist für Sie dabei am wichtigsten?' Diese Fragen geben Kontrolle ab, "
                    "ohne selbst Zugeständnisse zu machen, und lassen das Gegenüber "
                    "die Lösung mitentwickeln."
                ),
            },
            {
                "titel": "Das 'Nein' als Startpunkt",
                "text": (
                    "Ein früh gesagtes 'Ja' ist oft wertlos – es kann Zustimmung vortäuschen. "
                    "Ein 'Nein' hingegen gibt dem Gegenüber ein Gefühl von Kontrolle und Sicherheit. "
                    "'Wäre es falsch zu sagen, dass…' lädt zum Nein ein und schafft paradoxerweise Offenheit."
                ),
            },
            {
                "titel": "Mirroring (Spiegeln)",
                "text": (
                    "Die letzten 1-3 Wörter des Gegenübers wiederholen, mit leicht fragender Intonation. "
                    "Das signalisiert Aufmerksamkeit und bringt das Gegenüber dazu, mehr zu erzählen – "
                    "ohne dass man selbst Position beziehen muss."
                ),
            },
            {
                "titel": "Die Ackerman-Methode",
                "text": (
                    "Preisverhandlungs-Technik: Setze ein klares Ziel. Biete 65%, dann 85%, "
                    "dann 95%, dann 100% deines Ziels an – in abnehmenden Schritten. "
                    "Das signalisiert, dass du an deine Grenze kommst. Letztes Angebot: "
                    "eine ungerade Zahl – wirkt berechneter und glaubwürdiger."
                ),
            },
        ],
        "zitate": [
            "Niemals den Unterschied teilen – wer bei 100 und 200 bei 150 landet, hat zweimal verloren.",
            "Die beste Verhandlung ist eine, in der die Gegenseite das Gefühl hat, selbst die Lösung gefunden zu haben.",
        ],
        "anwendung": (
            "Nächste Gehaltsverhandlung: Nutze Mirroring und Labeling, um mehr Informationen zu bekommen. "
            "Stelle kalibrierte Fragen statt Forderungen zu stellen. "
            "Plane mehrere Preisstufen nach der Ackerman-Methode."
        ),
        "verwandte_seiten": [
            {"url": "/soziales", "label": "Soziale Intelligenz"},
            {"url": "/spieltheorie", "label": "Spieltheorie"},
            {"url": "/raetsel", "label": "Verhandlungsrätsel"},
        ],
    },
    {
        "id": "evolution-der-kooperation",
        "autor": "Robert Axelrod",
        "titel_de": "Die Evolution der Kooperation",
        "titel_original": "The Evolution of Cooperation",
        "jahr": 1984,
        "icon": "♟️",
        "kategorie": "Spieltheorie",
        "farbe": "indigo",
        "kurzfassung": (
            "Politikwissenschaftler Robert Axelrod ließ in Computerturnieren verschiedene "
            "Strategien gegeneinander im Gefangenendilemma antreten. "
            "Der überraschende Gewinner: 'Tit for Tat' – kooperiere zunächst, dann "
            "imitiere die letzte Aktion des Gegners. Einfach, fair, vergeltend, verzeihend."
        ),
        "kernkonzept": "Tit for Tat & iterated Prisoner's Dilemma",
        "schluessel_erkenntnisse": [
            {
                "titel": "Das Turnier",
                "text": (
                    "Axelrod lud Wissenschaftler ein, Strategien für das wiederholte Gefangenendilemma "
                    "einzureichen. 62 Strategien traten an – von aggressiv bis gutmütig. "
                    "Die kürzeste Strategie (4 Zeilen Code) gewann beide Turniere: Tit for Tat."
                ),
            },
            {
                "titel": "Eigenschaften der besten Strategien",
                "text": (
                    "(1) Nett: Niemals zuerst defektieren. "
                    "(2) Vergeltend: Auf Defektion sofort mit Defektion antworten. "
                    "(3) Verzeihend: Nach Vergeltung sofort wieder kooperieren. "
                    "(4) Transparent: Klar und vorhersehbar agieren. "
                    "Schlechte Strategien: übermäßig nachgiebig oder dauerhaft aggressiv."
                ),
            },
            {
                "titel": "Schatten der Zukunft",
                "text": (
                    "Kooperation entsteht, wenn die Interaktion sich voraussichtlich wiederholt. "
                    "Je länger und regelmäßiger die Beziehung, desto mehr lohnt sich Kooperation. "
                    "In einmaligen Interaktionen (z.B. anonyme Online-Käufe) sinkt der Anreiz."
                ),
            },
            {
                "titel": "Invadierbarkeit",
                "text": (
                    "Tit for Tat kann gegen eine Gemeinschaft von 'Allways Defect'-Spielern "
                    "nicht eindringen. Aber sobald genug Kooperatoren zusammen agieren, "
                    "schlagen sie Defektoren. Cluster gleichgesinnter Kooperatoren sind der Keim "
                    "evolutionärer Kooperation."
                ),
            },
        ],
        "zitate": [
            "Kooperation kann auch zwischen Egoisten entstehen – ohne zentrale Autorität.",
            "Die beste langfristige Strategie ist eine, die die Gegenseite motiviert, ebenfalls gut zu spielen.",
        ],
        "anwendung": (
            "In langfristigen Geschäftsbeziehungen: Starte kooperativ, reagiere auf Vertragsbruch "
            "klar und schnell – aber vergib und kooperiere sofort wieder. "
            "Mache deine Reaktionsweise transparent, damit die Gegenseite die Konsequenzen kennt."
        ),
        "verwandte_seiten": [
            {"url": "/spieltheorie", "label": "Spieltheorie Hub"},
            {"url": "/raetsel", "label": "Gefangenendilemma"},
            {"url": "/grundlagen", "label": "Grundlagen"},
        ],
    },
    {
        "id": "nudge",
        "autor": "Richard Thaler & Cass Sunstein",
        "titel_de": "Nudge – Wie man kluge Entscheidungen anstößt",
        "titel_original": "Nudge",
        "jahr": 2008,
        "icon": "👆",
        "kategorie": "Entscheidung",
        "farbe": "teal",
        "kurzfassung": (
            "Nobelpreisträger Thaler und Rechtsprofessor Sunstein zeigen: Die Art, wie Optionen "
            "präsentiert werden, verändert Entscheidungen dramatisch – ohne Verbote oder Gebote. "
            "'Libertärer Paternalismus': Freiheit erhalten, aber kluge Entscheidungen einfacher machen."
        ),
        "kernkonzept": "Choice Architecture & libertärer Paternalismus",
        "schluessel_erkenntnisse": [
            {
                "titel": "Choice Architecture",
                "text": (
                    "Jede Entscheidungsumgebung hat eine Architektur, die Entscheidungen beeinflusst. "
                    "Kantinen, die gesunde Speisen an erster Stelle platzieren, erhöhen deren Konsum "
                    "ohne Verbote. 'Keine Architektur' gibt es nicht – nur bewusste und unbewusste."
                ),
            },
            {
                "titel": "Defaults entscheiden",
                "text": (
                    "Menschen tendieren stark zur Standardoption. Opt-out-Systeme bei Organspende, "
                    "Betriebsrente oder Datenschutz erzeugen dramatisch andere Ergebnisse als Opt-in. "
                    "Die 'richtige' Default-Option ist die mit größtem gesellschaftlichem Nutzen."
                ),
            },
            {
                "titel": "Soziale Normen als Nudge",
                "text": (
                    "'90% Ihrer Nachbarn zahlen ihre Steuern pünktlich' – diese Information "
                    "reduzierte Steuervermeidung in Großbritannien messbar. "
                    "Menschen orientieren sich an dem, was andere tun ('descriptive norms')."
                ),
            },
            {
                "titel": "Feedback und Salienz",
                "text": (
                    "Echtzeit-Feedback über Energieverbrauch, Ausgaben oder Fortschritte "
                    "verändert Verhalten effektiver als abstrakte Ziele. "
                    "'Smiley-Faces' auf Stromrechnungen (wie viel Nachbarn verbrauchen) "
                    "reduzierten Energieverbrauch um 2%, ohne Preisänderungen."
                ),
            },
        ],
        "zitate": [
            "Die Gestaltung von Entscheidungsarchitektur ist unvermeidlich. Die Frage ist nur, ob man es bewusst oder unbewusst tut.",
            "Ein Nudge ist alles, was die Entscheidung in vorhersehbarer Weise beeinflusst, ohne Optionen zu verbieten.",
        ],
        "anwendung": (
            "Gestalte Meetings: Platziere Wasser vor Cola. Nutze in Formularen kluge Defaults. "
            "In Verhandlungen: Platziere dein bevorzugtes Angebot als 'mittlere' Option "
            "zwischen zwei Extremen (Ankereffekt + Decoy-Effekt)."
        ),
        "verwandte_seiten": [
            {"url": "/verhaltensoko", "label": "Verhaltensökonomie"},
            {"url": "/raetsel", "label": "Biases & Rätsel"},
            {"url": "/glossar", "label": "Glossar"},
        ],
    },
]

KATEGORIEN = sorted(set(b["kategorie"] for b in BUECHER))


@router.get("", response_class=HTMLResponse)
async def literatur_index(request: Request):
    return templates.TemplateResponse(request, "literatur.html", {
        "buecher": BUECHER,
        "kategorien": KATEGORIEN,
        "active_page": "literatur",
    })


@router.get("/{buch_id}", response_class=HTMLResponse)
async def literatur_detail(request: Request, buch_id: str):
    buch = next((b for b in BUECHER if b["id"] == buch_id), None)
    if not buch:
        from fastapi.responses import RedirectResponse
        return RedirectResponse("/literatur")
    return templates.TemplateResponse(request, "literatur_detail.html", {
        "buch": buch,
        "active_page": "literatur",
    })
