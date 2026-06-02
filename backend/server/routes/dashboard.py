from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func

from models import db, User, Listing, Booking, Payment


dashboard_bp = Blueprint(
    'dashboard',
    __name__,
    url_prefix='/dashboard'
)


# =========================================
# LANDLORD DASHBOARD SUMMARY
# =========================================
@dashboard_bp.route('/landlord', methods=['GET'])
@jwt_required()
def landlord_dashboard():

    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if not user:
        return jsonify(message='User not found'), 404

    # 🔒 Only landlords allowed
    if user.role != 'landlord':
        return jsonify(
            message='Only landlords can access dashboard'
        ), 403

    # =========================================
    # LISTING STATS
    # =========================================
    total_listings = Listing.query.filter_by(
        landlord_id=user_id
    ).count()

    active_listings = Listing.query.filter_by(
        landlord_id=user_id,
        is_active=True
    ).count()

    taken_listings = Listing.query.filter_by(
        landlord_id=user_id,
        status='taken'
    ).count()

    featured_listings = Listing.query.filter_by(
        landlord_id=user_id,
        is_featured=True
    ).count()

    # =========================================
    # BOOKING STATS
    # =========================================
    total_bookings = db.session.query(func.count(Booking.id)) \
        .join(Listing) \
        .filter(Listing.landlord_id == user_id) \
        .scalar()

    pending_bookings = db.session.query(func.count(Booking.id)) \
        .join(Listing) \
        .filter(
            Listing.landlord_id == user_id,
            Booking.status == 'pending'
        ) \
        .scalar()

    accepted_bookings = db.session.query(func.count(Booking.id)) \
        .join(Listing) \
        .filter(
            Listing.landlord_id == user_id,
            Booking.status == 'accepted'
        ) \
        .scalar()

    rejected_bookings = db.session.query(func.count(Booking.id)) \
        .join(Listing) \
        .filter(
            Listing.landlord_id == user_id,
            Booking.status == 'rejected'
        ) \
        .scalar()

    # =========================================
    # PAYMENT STATS
    # =========================================
    total_payments = Payment.query.filter_by(
        user_id=user_id,
        status='successful'
    ).count()

    total_spent = db.session.query(
        func.sum(Payment.amount)
    ).filter(
        Payment.user_id == user_id,
        Payment.status == 'successful'
    ).scalar()

    if total_spent is None:
        total_spent = 0

    # =========================================
    # RECENT LISTINGS
    # =========================================
    recent_listings = Listing.query.filter_by(
        landlord_id=user_id
    ).order_by(
        Listing.created_at.desc()
    ).limit(5).all()

    # =========================================
    # RECENT BOOKINGS
    # =========================================
    recent_bookings = Booking.query.join(Listing).filter(
        Listing.landlord_id == user_id
    ).order_by(
        Booking.created_at.desc()
    ).limit(5).all()

    return jsonify({
        'landlord': {
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'plan_type': user.plan_type,
            'plan_expiry': (
                user.plan_expiry.isoformat()
                if user.plan_expiry else None
            )
        },

        'listing_stats': {
            'total_listings': total_listings,
            'active_listings': active_listings,
            'taken_listings': taken_listings,
            'featured_listings': featured_listings
        },

        'booking_stats': {
            'total_bookings': total_bookings,
            'pending_bookings': pending_bookings,
            'accepted_bookings': accepted_bookings,
            'rejected_bookings': rejected_bookings
        },

        'payment_stats': {
            'total_payments': total_payments,
            'total_spent': total_spent
        },

        'recent_listings': [
            {
                'id': listing.id,
                'title': listing.title,
                'price': listing.price,
                'county': listing.county,
                'area': listing.area,
                'status': listing.status,
                'is_featured': listing.is_featured,
                'created_at': (
                    listing.created_at.isoformat()
                    if listing.created_at else None
                )
            }
            for listing in recent_listings
        ],

        'recent_bookings': [
            {
                'booking_id': booking.id,

                'tenant': {
                    'name': booking.tenant.name,
                    'email': booking.tenant.email,
                    'phone_number': booking.tenant.phone_number
                },

                'listing': {
                    'id': booking.listing.id,
                    'title': booking.listing.title,
                    'price': booking.listing.price
                },

                'status': booking.status,

                'move_in_date': (
                    booking.move_in_date.isoformat()
                    if booking.move_in_date else None
                ),

                'created_at': (
                    booking.created_at.isoformat()
                    if booking.created_at else None
                )
            }
            for booking in recent_bookings
        ]
    }), 200