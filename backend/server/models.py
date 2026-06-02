from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy_serializer import SerializerMixin
from sqlalchemy import MetaData, Enum

metadata = MetaData()
db = SQLAlchemy(metadata=metadata)


# =========================
# USER MODEL
# =========================
class User(db.Model, SerializerMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    phone_number = db.Column(db.String(20), unique=True, nullable=True)

    role = db.Column(
        Enum('tenant', 'landlord', name='role_enum'),
        nullable=False,
        default='tenant'
    )

    plan_type = db.Column(
        Enum('free', 'premium', name='plan_enum'),
        nullable=False,
        default='free'
    )

    plan_expiry = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # RELATIONSHIPS
    listings = db.relationship('Listing', backref='landlord', lazy=True)
    bookings = db.relationship('Booking', backref='tenant', lazy=True)
    payments = db.relationship('Payment', backref='user', lazy=True)

    # SECURITY
    serialize_rules = ('-password_hash',)

    def __repr__(self):
        return f'<User {self.email}>'

    # =========================
    # BUSINESS LOGIC
    # =========================
    def active_listings_count(self):
        return Listing.query.filter_by(
            landlord_id=self.id,
            is_active=True
        ).count()

    def can_add_listing(self):
        MAX_FREE_LISTINGS = 3

        if self.role != 'landlord':
            return False

        if self.plan_type == 'free':
            return self.active_listings_count() < MAX_FREE_LISTINGS

        return True


# =========================
# LISTING MODEL
# =========================
class Listing(db.Model, SerializerMixin):
    __tablename__ = 'listings'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)

    price = db.Column(db.Float, nullable=False)
    deposit = db.Column(db.Float, nullable=False)

    county = db.Column(db.String(255), nullable=False)
    area = db.Column(db.String(255), nullable=False)
    estate = db.Column(db.String(255), nullable=False)

    room_type = db.Column(db.String(255), nullable=False)
    amenities = db.Column(db.Text, nullable=True)

    status = db.Column(
        Enum('available', 'taken', name='status_enum'),
        nullable=False,
        default='available'
    )

    is_active = db.Column(db.Boolean, default=True)

    whatsapp_number = db.Column(db.String(20), nullable=True)

    is_featured = db.Column(db.Boolean, default=False)
    featured_until = db.Column(db.DateTime, nullable=True)

    landlord_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # RELATIONSHIPS
    bookings = db.relationship('Booking', backref='listing', lazy=True)
    payments = db.relationship('Payment', backref='listing', lazy=True)
    images = db.relationship('ListingImage', backref='listing', lazy=True)

    def __repr__(self):
        return f'<Listing {self.title}>'


# =========================
# LISTING IMAGE MODEL
# =========================
class ListingImage(db.Model, SerializerMixin):
    __tablename__ = 'listing_images'

    id = db.Column(db.Integer, primary_key=True)
    image_url = db.Column(db.String(255), nullable=False)

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey('listings.id'),
        nullable=False
    )

    def __repr__(self):
        return f'<ListingImage {self.id}>'


# =========================
# BOOKING MODEL
# =========================
class Booking(db.Model, SerializerMixin):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)

    tenant_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey('listings.id'),
        nullable=False
    )

    message = db.Column(db.Text, nullable=True)

    move_in_date = db.Column(db.DateTime, nullable=False)

    status = db.Column(
        Enum('pending', 'accepted', 'rejected', name='booking_status_enum'),
        nullable=False,
        default='pending'
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Booking User {self.tenant_id} -> Listing {self.listing_id}>'


# =========================
# PAYMENT MODEL
# =========================
class Payment(db.Model, SerializerMixin):
    __tablename__ = 'payments'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey('listings.id'),
        nullable=True  # NULL for subscriptions
    )

    amount = db.Column(db.Float, nullable=False)

    payment_type = db.Column(
        Enum('featured', 'subscription', name='payment_type_enum'),
        nullable=False
    )

    payment_method = db.Column(db.String(50), nullable=False)

    mpesa_code = db.Column(db.String(100), nullable=True)

    status = db.Column(
        Enum('pending', 'successful', 'failed', name='payment_status_enum'),
        nullable=False,
        default='pending'
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Payment {self.amount} - {self.status}>'                                            