# Vorstellung

- Was ist Split Happens ?
- Welches Problem lösen wir ?
- Wie gehen wir es an ?

# Kernanforderungen

## Funktionale Anforderungen

### Benutzerkonten
- Registrierung/Login (E‑Mail, Passwort)
- Benutzerprofil (Name, Foto)
- Rollen/Verwaltungsrechte (Admin, Mitglied)

#### Gruppenmanagement
- Erstellen/Beitreten von Gruppen
- Einladungslinks
- Mehrere Teilnehmende pro Ausgabe; verschiedene Aufteilungsarten (gleich, prozentual, benutzerdefiniert)

#### Ausgabenverwaltung
- Abrechnung und Smarte Kalkulation
- Hinzufügen von Ausgaben mit Betrag, Beschreibung, Kategorie, Datum

#### Optional
- Speicherung der von Wiederholdenden Ausgaben (Templates)
- Paypal Email
- Anhänge (Belegfoto)
- QR‑Codes



## Nicht Funktionale Anforderungen
- Simples User Interface
- Intuitive / einfache Bedienbarkeit
- Portabilität ( Cross Plattform )
- Modulare Architektur
- Performance (Keine Wartezeiten)
- Einfache Entwicklung (Python)


# Priorisierung
- Usability
- Portabilität
- Fokus auf Kernfunktionen


# Codebase

# Git Entwicklungsprozess

Git Flow

# Clean Code Prinzipien

SOLID

- KISS: Halte Lösungen so einfach wie möglich - unnötige Komplexität vermeiden.
- DRY: Vermeide Wiederholungen im Code, indem du gemeinsame Logik an einer Stelle zentralisierst.
- SOLID Prinzip
- Single Responsibility Principle (SRP) -  Eine Klasse sollte nur einen Grund zur Änderung haben — also nur eine Verantwortlichkeit besitzen.
- Open / Closed Principle - Offen für Erweiterung geschlossen für Modifikation
- Liskov's Substitution Principle
- Interface Segregation Principle (ISP) - Spezifische Schnittstellen
- Dependency Inversion Principle (DIP) - High‑Level‑Module sollen nicht von Low‑Level‑Modulen abhängen


# Aktueller Stand
- Techstack 
- Python
- flet
- Fastapi
- SQLAlchemy

- Beginn mit der Entwicklung