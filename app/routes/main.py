from datetime import date

from flask import Blueprint, current_app, render_template, request

from app.models import Category, Event, Festival


main = Blueprint("main", __name__)


@main.route("/")
def index():
    query = request.args.get("q", "").strip()
    location = request.args.get("location", "").strip()
    event_date = request.args.get("date", "").strip()

    events_query = Event.query.filter(
        Event.is_published.is_(True),
        Event.start_date >= date.today(),
        Event.status.notin_(("Cancelled", "Rejected")),
    )

    if query:
        search_pattern = f"%{query}%"
        events_query = events_query.filter(
            Event.title.ilike(search_pattern)
            | Event.description.ilike(search_pattern)
            | Event.city.ilike(search_pattern)
            | Event.district.ilike(search_pattern)
            | Event.organizer.ilike(search_pattern)
            | Event.category.has(Category.name.ilike(search_pattern))
        )

    if location:
        location_pattern = f"%{location}%"
        events_query = events_query.filter(
            Event.city.ilike(location_pattern)
            | Event.district.ilike(location_pattern)
        )

    if event_date:
        try:
            selected_date = date.fromisoformat(event_date)
        except ValueError:
            selected_date = None
        if selected_date:
            events_query = events_query.filter(Event.start_date == selected_date)

    events = events_query.order_by(Event.start_date, Event.start_time).limit(6).all()
    upcoming_events = (
        Event.query.filter(
            Event.is_published.is_(True),
            Event.start_date >= date.today(),
            Event.status.notin_(("Cancelled", "Rejected")),
        )
        .order_by(Event.start_date, Event.start_time)
        .limit(4)
        .all()
    )

    return render_template(
        "home.html",
        events=events,
        upcoming_events=upcoming_events,
        categories=Category.query.order_by(Category.name).all(),
        festivals=Festival.query.order_by(Festival.name).limit(3).all(),
        locations=current_app.config["INITIAL_LOCATIONS_BY_STATE"]["Karnataka"],
        search_query=query,
        selected_location=location,
        selected_date=event_date,
        today=date.today(),
    )
