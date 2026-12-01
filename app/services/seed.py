from datetime import date, time, timedelta
from decimal import Decimal

from app import db
from app.models import Category, Event, Festival


def seed_demo_data():
    """Insert a small, clearly labelled local dataset once."""
    categories = {
        "Culture": "Traditional celebrations, performances and community heritage.",
        "Food": "Food fairs, regional flavours and culinary gatherings.",
        "Music": "Live music, concerts and local performances.",
        "Learning": "Workshops, talks and educational gatherings.",
        "Community": "Neighbourhood events, fairs and public gatherings.",
        "Arts": "Exhibitions, crafts and creative showcases.",
    }

    for name, description in categories.items():
        if not Category.query.filter_by(name=name).first():
            db.session.add(Category(name=name, description=description))
    db.session.flush()

    demo_events = [
        {
            "title": "Demo listing: Mysuru Heritage Walk",
            "category": "Culture",
            "days": 4,
            "city": "Mysuru",
            "district": "Mysuru",
            "venue": "Old city centre",
            "latitude": 12.3051,
            "longitude": 76.6551,
            "fee": "0.00",
            "organizer": "EventSphere demonstration",
        },
        {
            "title": "Demo listing: Bengaluru Makers Workshop",
            "category": "Learning",
            "days": 7,
            "city": "Bengaluru",
            "district": "Bengaluru Urban",
            "venue": "Community arts hall",
            "latitude": 12.9716,
            "longitude": 77.5946,
            "fee": "150.00",
            "organizer": "EventSphere demonstration",
        },
        {
            "title": "Demo listing: Vijayapura Food Gathering",
            "category": "Food",
            "days": 10,
            "city": "Vijayapura",
            "district": "Vijayapura",
            "venue": "Town exhibition grounds",
            "latitude": 16.8302,
            "longitude": 75.7100,
            "fee": "0.00",
            "organizer": "EventSphere demonstration",
        },
        {
            "title": "Demo listing: Belagavi Folk Music Evening",
            "category": "Music",
            "days": 13,
            "city": "Belagavi",
            "district": "Belagavi",
            "venue": "Open-air cultural stage",
            "latitude": 15.8497,
            "longitude": 74.4977,
            "fee": "100.00",
            "organizer": "EventSphere demonstration",
        },
        {
            "title": "Demo listing: Dharwad Arts Showcase",
            "category": "Arts",
            "days": 17,
            "city": "Dharwad",
            "district": "Dharwad",
            "venue": "City arts centre",
            "latitude": 15.4589,
            "longitude": 75.0078,
            "fee": "0.00",
            "organizer": "EventSphere demonstration",
        },
        {
            "title": "Demo listing: Hubballi Neighbourhood Fair",
            "category": "Community",
            "days": 20,
            "city": "Hubballi",
            "district": "Dharwad",
            "venue": "Public grounds",
            "latitude": 15.3647,
            "longitude": 75.1240,
            "fee": "0.00",
            "organizer": "EventSphere demonstration",
        },
        {
            "title": "Demo listing: Bagalkot Heritage Gathering",
            "category": "Culture",
            "days": 24,
            "city": "Bagalkot",
            "district": "Bagalkot",
            "venue": "Town cultural centre",
            "latitude": 16.1725,
            "longitude": 75.6557,
            "fee": "50.00",
            "organizer": "EventSphere demonstration",
        },
    ]

    for sample in demo_events:
        if Event.query.filter_by(title=sample["title"]).first():
            continue
        category = Category.query.filter_by(name=sample["category"]).one()
        event_date = date.today() + timedelta(days=sample["days"])
        db.session.add(
            Event(
                title=sample["title"],
                description=(
                    "Demonstration event data for exploring EventSphere's local "
                    "discovery features. This listing is sample content, not a "
                    "real-world event announcement."
                ),
                category=category,
                start_date=event_date,
                end_date=event_date,
                start_time=time(10, 0),
                end_time=time(16, 0),
                state="Karnataka",
                district=sample["district"],
                city=sample["city"],
                venue=sample["venue"],
                address=sample["venue"],
                latitude=sample["latitude"],
                longitude=sample["longitude"],
                organizer=sample["organizer"],
                entry_fee=Decimal(sample["fee"]),
                status="Community Submitted",
                is_published=True,
                is_demo=True,
                reliability_score=65,
            )
        )

    sample_festivals = [
        {
            "name": "Mysuru Dasara",
            "regions": "Mysuru and surrounding districts",
            "history": (
                "Mysuru Dasara is a long-standing royal and public celebration "
                "associated with the former Kingdom of Mysore."
            ),
            "significance": (
                "The festival celebrates the victory of good over evil and "
                "connects regional traditions with the history of Mysuru."
            ),
            "traditions": "Processions, palace illumination and cultural programmes.",
            "activities": "Music, dance, exhibitions and public festivities.",
            "traditional_food": "Regional Karnataka festive dishes.",
            "important_dates": "Observed during Navaratri; dates vary each year.",
        },
        {
            "name": "Ugadi",
            "regions": "Across Karnataka",
            "history": (
                "Ugadi marks the traditional new year in parts of southern India "
                "and is observed according to the lunisolar calendar."
            ),
            "significance": (
                "The day welcomes a new year and reflects on life's mix of "
                "experiences through customary food and family observances."
            ),
            "traditions": "Decorated entrances, prayers and family gatherings.",
            "activities": "Preparing bevu-bella and sharing a festive meal.",
            "traditional_food": "Bevu-bella, holige and regional festive dishes.",
            "important_dates": "Usually falls in March or April; varies each year.",
        },
        {
            "name": "Karnataka Rajyotsava",
            "regions": "Across Karnataka",
            "history": (
                "Karnataka Rajyotsava commemorates the formation of the state "
                "of Karnataka on 1 November 1956."
            ),
            "significance": (
                "It celebrates Kannada language, Karnataka's shared civic "
                "identity and the state's cultural diversity."
            ),
            "traditions": "Kannada flag ceremonies and public cultural events.",
            "activities": "Music, folk performances and community programmes.",
            "traditional_food": "Local dishes vary across the state's regions.",
            "important_dates": "1 November each year.",
        },
    ]

    for sample in sample_festivals:
        if not Festival.query.filter_by(name=sample["name"]).first():
            db.session.add(Festival(**sample, state="Karnataka", is_demo=True))

    db.session.commit()
