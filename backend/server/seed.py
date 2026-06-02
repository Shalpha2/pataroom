from app import app
from models import (
    db,
    User,
    Listing,
    ListingImage,
    Booking,
    Payment
)

from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random


# =========================================
# RESET DATABASE
# =========================================
with app.app_context():

    print("Deleting old data...")

    Booking.query.delete()
    Payment.query.delete()
    ListingImage.query.delete()
    Listing.query.delete()
    User.query.delete()

    db.session.commit()

    print("Old data deleted successfully")


    # =========================================
    # CREATE USERS
    # =========================================
    print("Creating users...")


    landlord1 = User(
        name="John Kamau",
        email="john@example.com",
        password_hash=generate_password_hash("123456"),
        phone_number="0711111111",
        role="landlord",
        plan_type="premium",
        plan_expiry=datetime.utcnow() + timedelta(days=30)
    )

    landlord2 = User(
        name="Mary Wanjiku",
        email="mary@example.com",
        password_hash=generate_password_hash("123456"),
        phone_number="0722222222",
        role="landlord",
        plan_type="free"
    )

    tenant1 = User(
        name="Brian Otieno",
        email="brian@example.com",
        password_hash=generate_password_hash("123456"),
        phone_number="0733333333",
        role="tenant"
    )

    tenant2 = User(
        name="Faith Njeri",
        email="faith@example.com",
        password_hash=generate_password_hash("123456"),
        phone_number="0744444444",
        role="tenant"
    )

    db.session.add_all([
        landlord1,
        landlord2,
        tenant1,
        tenant2
    ])

    db.session.commit()

    print("Users created successfully")


    # =========================================
    # CREATE LISTINGS
    # =========================================
    print("Creating listings...")


    listing1 = Listing(
        title="Modern Bedsitter in Roysambu",
        price=8500,
        deposit=8500,
        county="Nairobi",
        area="Roysambu",
        estate="Lumumba Drive",
        room_type="Bedsitter",
        amenities="WiFi, Water, Security, Parking",
        whatsapp_number="0711111111",
        status="available",
        is_active=True,
        is_featured=True,
        featured_until=datetime.utcnow() + timedelta(days=7),
        landlord_id=landlord1.id
    )

    listing2 = Listing(
        title="Single Room in Kahawa West",
        price=5000,
        deposit=5000,
        county="Nairobi",
        area="Kahawa West",
        estate="Stage 2",
        room_type="Single Room",
        amenities="Water, Electricity",
        whatsapp_number="0722222222",
        status="available",
        is_active=True,
        landlord_id=landlord2.id
    )

    listing3 = Listing(
        title="One Bedroom Apartment in Rongai",
        price=15000,
        deposit=15000,
        county="Kajiado",
        area="Rongai",
        estate="Maasai Lodge",
        room_type="1 Bedroom",
        amenities="Parking, Balcony, Security",
        whatsapp_number="0711111111",
        status="taken",
        is_active=False,
        landlord_id=landlord1.id
    )

    db.session.add_all([
        listing1,
        listing2,
        listing3
    ])

    db.session.commit()

    print("Listings created successfully")


    # =========================================
    # CREATE LISTING IMAGES
    # =========================================
    print("Creating listing images...")


    image1 = ListingImage(
        image_url="https://example.com/room1.jpg",
        listing_id=listing1.id
    )

    image2 = ListingImage(
        image_url="https://example.com/room2.jpg",
        listing_id=listing1.id
    )

    image3 = ListingImage(
        image_url="https://example.com/room3.jpg",
        listing_id=listing2.id
    )

    db.session.add_all([
        image1,
        image2,
        image3
    ])

    db.session.commit()

    print("Listing images created successfully")


    # =========================================
    # CREATE BOOKINGS
    # =========================================
    print("Creating bookings...")


    booking1 = Booking(
        tenant_id=tenant1.id,
        listing_id=listing1.id,
        message="I would like to view the room tomorrow.",
        move_in_date=datetime.utcnow() + timedelta(days=5),
        status="pending"
    )

    booking2 = Booking(
        tenant_id=tenant2.id,
        listing_id=listing2.id,
        message="Is water available throughout?",
        move_in_date=datetime.utcnow() + timedelta(days=10),
        status="accepted"
    )

    db.session.add_all([
        booking1,
        booking2
    ])

    db.session.commit()

    print("Bookings created successfully")


    # =========================================
    # CREATE PAYMENTS
    # =========================================
    print("Creating payments...")


    payment1 = Payment(
        user_id=landlord1.id,
        listing_id=listing1.id,
        amount=300,
        payment_type="featured",
        payment_method="mpesa",
        mpesa_code="QWE123XYZ",
        status="successful"
    )

    payment2 = Payment(
        user_id=landlord1.id,
        listing_id=None,
        amount=1000,
        payment_type="subscription",
        payment_method="mpesa",
        mpesa_code="ABC456DEF",
        status="successful"
    )

    db.session.add_all([
        payment1,
        payment2
    ])

    db.session.commit()

    print("Payments created successfully")


    # =========================================
    # FINISHED
    # =========================================
    print("Database seeded successfully!")