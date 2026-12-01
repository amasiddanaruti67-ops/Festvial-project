from urllib.parse import urljoin, urlsplit

from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy.exc import IntegrityError

from app import db
from app.forms import LoginForm, ProfileForm, RegistrationForm
from app.models import Category, User, UserInterest


auth = Blueprint("auth", __name__)


def _safe_next_url(target):
    if not target:
        return None

    host_url = urlsplit(request.host_url)
    redirect_url = urlsplit(urljoin(request.host_url, target))
    if redirect_url.scheme in {"http", "https"} and redirect_url.netloc == host_url.netloc:
        return target
    return None


def _populate_profile_choices(form):
    locations = current_app.config["PROFILE_LOCATIONS"]
    form.location.choices = [
        ("", "Choose a city or district"),
        *[
            (f"{city}|{district}", city)
            for city, district in locations.items()
        ],
    ]
    form.interests.choices = [
        (category.id, category.name)
        for category in Category.query.order_by(Category.name).all()
    ]


@auth.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = RegistrationForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        if User.query.filter_by(email=email).first():
            form.email.errors.append("An account with this email already exists.")
        else:
            user = User(name=form.name.data.strip(), email=email)
            user.set_password(form.password.data)
            db.session.add(user)
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                form.email.errors.append(
                    "An account with this email already exists."
                )
            else:
                login_user(user)
                flash("Your account is ready. Welcome to EventSphere.", "success")
                return redirect(url_for("auth.profile"))

    return render_template("auth/register.html", form=form)


@auth.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        user = User.query.filter_by(email=email).first()
        if user is None or not user.check_password(form.password.data):
            flash("Email or password is incorrect.", "error")
        else:
            login_user(user)
            flash("You are signed in.", "success")
            return redirect(
                _safe_next_url(request.args.get("next"))
                or url_for("main.index")
            )

    return render_template("auth/login.html", form=form)


@auth.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been signed out.", "success")
    return redirect(url_for("main.index"))


@auth.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    form = ProfileForm()
    _populate_profile_choices(form)

    if request.method == "GET":
        form.name.data = current_user.name
        if current_user.selected_city and current_user.selected_district:
            form.location.data = (
                f"{current_user.selected_city}|{current_user.selected_district}"
            )
        form.interests.data = [
            interest.category_id for interest in current_user.interests
        ]

    if form.validate_on_submit():
        city, district = form.location.data.split("|", maxsplit=1)
        current_user.name = form.name.data.strip()
        current_user.selected_state = "Karnataka"
        current_user.selected_city = city
        current_user.selected_district = district
        current_user.interests = [
            UserInterest(category_id=category_id)
            for category_id in form.interests.data
        ]
        db.session.commit()
        flash("Your profile and interests have been updated.", "success")
        return redirect(url_for("auth.profile"))

    return render_template("user/profile.html", form=form)
