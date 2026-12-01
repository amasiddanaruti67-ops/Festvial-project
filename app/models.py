from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app import db


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")
    selected_state = db.Column(db.String(80), default="Karnataka")
    selected_district = db.Column(db.String(100))
    selected_city = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    interests = db.relationship(
        "UserInterest", back_populates="user", cascade="all, delete-orphan"
    )
    saved_events = db.relationship(
        "SavedEvent", back_populates="user", cascade="all, delete-orphan"
    )
    notifications = db.relationship(
        "Notification", back_populates="user", cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(240))

    events = db.relationship("Event", back_populates="category")
    interests = db.relationship(
        "UserInterest", back_populates="category", cascade="all, delete-orphan"
    )


class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=False, index=True)
    description = db.Column(db.Text, nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"), nullable=False)
    start_date = db.Column(db.Date, nullable=False, index=True)
    end_date = db.Column(db.Date)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    state = db.Column(db.String(80), nullable=False, default="Karnataka")
    district = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False, index=True)
    venue = db.Column(db.String(180), nullable=False)
    address = db.Column(db.String(300))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    organizer = db.Column(db.String(140))
    contact = db.Column(db.String(100))
    entry_fee = db.Column(db.Numeric(8, 2), nullable=False, default=0)
    image_filename = db.Column(db.String(255))
    status = db.Column(db.String(30), nullable=False, default="Pending")
    is_published = db.Column(db.Boolean, nullable=False, default=False)
    is_demo = db.Column(db.Boolean, nullable=False, default=False)
    reliability_score = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    category = db.relationship("Category", back_populates="events")
    saved_by = db.relationship(
        "SavedEvent", back_populates="event", cascade="all, delete-orphan"
    )
    reports = db.relationship(
        "EventReport", back_populates="event", cascade="all, delete-orphan"
    )


class Festival(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), unique=True, nullable=False)
    state = db.Column(db.String(80), nullable=False, default="Karnataka")
    regions = db.Column(db.String(300))
    history = db.Column(db.Text, nullable=False)
    significance = db.Column(db.Text, nullable=False)
    traditions = db.Column(db.Text)
    activities = db.Column(db.Text)
    traditional_food = db.Column(db.Text)
    important_dates = db.Column(db.String(240))
    image_filename = db.Column(db.String(255))
    is_demo = db.Column(db.Boolean, nullable=False, default=False)


class UserInterest(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), primary_key=True)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"), primary_key=True)

    user = db.relationship("User", back_populates="interests")
    category = db.relationship("Category", back_populates="interests")


class SavedEvent(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("event.id"), primary_key=True)
    is_interested = db.Column(db.Boolean, nullable=False, default=False)
    saved_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    user = db.relationship("User", back_populates="saved_events")
    event = db.relationship("Event", back_populates="saved_by")


class EventSubmission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    submitted_by_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    city = db.Column(db.String(100), nullable=False)
    district = db.Column(db.String(100), nullable=False)
    venue = db.Column(db.String(180), nullable=False)
    address = db.Column(db.String(300))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    organizer = db.Column(db.String(140))
    contact = db.Column(db.String(100))
    entry_fee = db.Column(db.Numeric(8, 2), nullable=False, default=0)
    status = db.Column(db.String(20), nullable=False, default="pending")
    review_note = db.Column(db.Text)
    reviewed_by_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    submitted_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    reviewed_at = db.Column(db.DateTime)


class EventReport(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("event.id"), nullable=False)
    reported_by_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    report_type = db.Column(db.String(40), nullable=False)
    explanation = db.Column(db.String(1000), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="open")
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    resolved_at = db.Column(db.DateTime)

    event = db.relationship("Event", back_populates="reports")


class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    message = db.Column(db.String(500), nullable=False)
    is_read = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    user = db.relationship("User", back_populates="notifications")


class EventView(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    event_id = db.Column(db.Integer, db.ForeignKey("event.id"), nullable=False)
    viewed_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
