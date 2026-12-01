# EventSphere

EventSphere is a local Flask application for discovering events and learning
about cultural traditions, starting with Karnataka. It uses server-rendered
HTML, CSS, SQLite, Flask-SQLAlchemy, Flask-Login and Flask-WTF so the project
stays approachable for students and easy to run on a laptop.

## Architecture

```text
app/
  __init__.py          Flask application factory and extensions
  models.py            SQLAlchemy database models
  forms.py             Validated, CSRF-protected account forms
  routes/
    main.py            Homepage and its search
    auth.py            Registration, login, logout and profile
  services/
    seed.py            Idempotent Karnataka demonstration data
  templates/
    base.html          Shared site frame
    home.html          Landing page
    auth/              Login and registration pages
    events/            Event discovery and details (Phase 3)
    festivals/         Cultural guide (Phase 4)
    user/              Profile and planner pages
    admin/             Review and administration pages
  static/css/style.css Responsive editorial design system
instance/
  eventsphere.db       Local SQLite database (created automatically)
config.py              Local settings and initial Karnataka locations
run.py                 Local development entry point
```

### Planned database schema

| Table | Purpose |
| --- | --- |
| `user` | Account, password hash, role and preferred location |
| `category` | Reusable event categories and user interest choices |
| `event` | Public listings, location, dates, fees, map coordinates and trust fields |
| `festival` | Cultural history, significance, traditions, food and regions |
| `user_interest` | User-to-category preferences |
| `saved_event` | Saved/interested events and planner dates |
| `event_submission` | Community submissions awaiting moderation |
| `event_report` | User reports and resolution status |
| `notification` | In-app updates for a user |
| `event_view` | Optional history used by recommendations |

Phase 1 creates these related tables in SQLite. Later phases connect the
remaining workflows and pages to them.

## Page structure

1. Home and quick event search (Phase 1)
2. Event discovery and details (Phase 3)
3. Explore Culture and festival details (Phase 4)
4. Calendar and map (Phase 5)
5. Registration, login and profile (Phase 2 complete)
6. Event submission and review (Phase 6)
7. Saved events, recommendations, planner and notifications (Phases 8–9)
8. Event reports and administrator workspace (Phase 10)
9. About and contact information

## Development roadmap

1. Project structure, configuration, core database, design frame and homepage
2. Authentication and profiles (complete)
3. Event discovery, details, search and filters
4. Festival and cultural information
5. Database-driven calendar and OpenStreetMap/Leaflet map
6. Community submissions and moderation
7. Transparent event completeness and verification indicators
8. Explainable, rule-based recommendations
9. Saved events, planner, ICS downloads and notifications
10. Reporting and administrator tools
11. Responsive review, tests and documentation

## Design system

- Warm ivory `#F8F6F0` and soft cream `#EFEAE0` surfaces
- Deep forest `#244C3A`, terracotta `#C66B4E` and muted mustard `#D6A84F`
- Charcoal `#292B27` text and muted grey-green `#74786F` supporting text
- Georgia editorial headings paired with a system sans-serif body font
- Fine neutral borders, restrained shadows and responsive layouts

## Run locally (Windows PowerShell)

From the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
flask --app run seed-demo
python run.py
```

Open `http://127.0.0.1:5000`. The database and upload directory are created
automatically. `seed-demo` can be run again safely; it does not duplicate the
included sample records.

The initial listings are clearly marked demonstration data with relative
dates. They are not real event announcements. Set `SECRET_KEY` in the
environment (or a local `.env` file) before using accounts beyond local
development.

## Deploying to Vercel

The `pyproject.toml` file configures Vercel to serve the Flask application
through `run:app`. The app currently uses a local SQLite database, which is
placed under `/tmp` on Vercel so the serverless function can start. Both that
database and uploaded files are temporary and are not persistent across
invocations. Use persistent external storage before relying on deployed
accounts, data, or uploads.
