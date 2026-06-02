from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from datetime import datetime

from models import db, User, Listing, Booking

bookings_bp = Blueprint(
    'bookings',
    __name__,
    url_prefix='/bookings'
)


# =========================================
# CREATE BOOKING
# =========================================
@bookings_bp.route('', methods=['POST'])
@jwt_required()
def create_booking():

    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if not user:
        return jsonify(
            message="User not found"
        ), 404

    # 🔒 Only tenants can book
    if user.role != 'tenant':
        return jsonify(
            message="Only tenants can create bookings"
        ), 403

    data = request.get_json()

    if 'listing_id' not in data:
        return jsonify(
            message="listing_id is required"
        ), 400

    if 'move_in_date' not in data:
        return jsonify(
            message="move_in_date is required"
        ), 400

    listing = db.session.get(
        Listing,
        data['listing_id']
    )

    if not listing or not listing.is_active:
        return jsonify(
            message="Listing not found"
        ), 404

    # 🔒 Prevent booking own listing
    if listing.landlord_id == user_id:
        return jsonify(
            message="You cannot book your own listing"
        ), 400

    # 🔒 Listing must be available
    if listing.status != 'available':
        return jsonify(
            message="Listing not available"
        ), 400

    # 🔒 Prevent duplicate pending booking
    existing_booking = Booking.query.filter_by(
        tenant_id=user_id,
        listing_id=listing.id,
        status='pending'
    ).first()

    if existing_booking:
        return jsonify(
            message="You already have a pending booking"
        ), 400

    booking = Booking(
        tenant_id=user_id,
        listing_id=listing.id,
        message=data.get('message'),
        move_in_date=datetime.strptime(
            data['move_in_date'],
            '%Y-%m-%d'
        )
    )

    db.session.add(booking)
    db.session.commit()

    return jsonify(
        message="Booking request sent successfully",
        booking_id=booking.id
    ), 201


# =========================================
# UPDATE BOOKING STATUS
# =========================================
@bookings_bp.route('/<int:booking_id>/status', methods=['PATCH'])
@jwt_required()
def update_booking_status(booking_id):

    user_id = int(get_jwt_identity())

    booking = db.session.get(
        Booking,
        booking_id
    )

    if not booking:
        return jsonify(
            message="Booking not found"
        ), 404

    listing = booking.listing

    # 🔒 Only listing owner can update
    if listing.landlord_id != user_id:
        return jsonify(
            message="Unauthorized"
        ), 403

    data = request.get_json()

    new_status = data.get('status')

    if new_status not in [
        'accepted',
        'rejected'
    ]:
        return jsonify(
            message="Invalid status"
        ), 400

    booking.status = new_status

    # ✅ Mark listing unavailable if accepted
    if new_status == 'accepted':
        listing.status = 'taken'
        listing.is_active = False

    db.session.commit()

    return jsonify(
        message="Booking status updated successfully"
    ), 200


# =========================================
# GET MY BOOKINGS (TENANT)
# =========================================
@bookings_bp.route('/my', methods=['GET'])
@jwt_required()
def get_my_bookings():

    user_id = get_jwt_identity()

    bookings = Booking.query.filter_by(
        tenant_id=user_id
    ).order_by(
        Booking.created_at.desc()
    ).all()

    return jsonify([
        {
            'id': booking.id,

            'listing': {
                'id': booking.listing.id,
                'title': booking.listing.title,
                'price': booking.listing.price,
                'county': booking.listing.county,
                'area': booking.listing.area,
                'estate': booking.listing.estate,
            },

            'message': booking.message,

            'move_in_date': (
                booking.move_in_date.isoformat()
                if booking.move_in_date else None
            ),

            'status': booking.status,

            'created_at': (
                booking.created_at.isoformat()
                if booking.created_at else None
            )
        }
        for booking in bookings
    ]), 200


# =========================================
# GET LANDLORD BOOKINGS
# =========================================
@bookings_bp.route('/landlord', methods=['GET'])
@jwt_required()
def get_landlord_bookings():

    user_id = get_jwt_identity()

    bookings = Booking.query.join(Listing).filter(
        Listing.landlord_id == user_id
    ).order_by(
        Booking.created_at.desc()
    ).all()

    return jsonify([
        {
            'booking_id': booking.id,

            'tenant': {
                'id': booking.tenant.id,
                'name': booking.tenant.name,
                'email': booking.tenant.email,
                'phone_number': booking.tenant.phone_number
            },

            'listing': {
                'id': booking.listing.id,
                'title': booking.listing.title,
                'price': booking.listing.price
            },

            'message': booking.message,

            'move_in_date': (
                booking.move_in_date.isoformat()
                if booking.move_in_date else None
            ),

            'status': booking.status,

            'created_at': (
                booking.created_at.isoformat()
                if booking.created_at else None
            )
        }
        for booking in bookings
    ]), 200
