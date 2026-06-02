from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timedelta

from models import db, User, Listing, Payment

payments_bp = Blueprint(
    'payments',
    __name__,
    url_prefix='/payments'
)


# =========================================
# FEATURE LISTING PAYMENT
# =========================================
@payments_bp.route('/featured-listing', methods=['POST'])
@jwt_required()
def pay_feature_listing():

    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if not user:
        return jsonify(message="User not found"), 404

    if user.role != 'landlord':
        return jsonify(
            message="Only landlords can feature listings"
        ), 403

    data = request.get_json()

    if not data:
        return jsonify(message="Invalid JSON"), 400

    listing_id = data.get('listing_id')

    if not listing_id:
        return jsonify(message="listing_id is required"), 400

    amount = data.get('amount', 300)

    listing = db.session.get(Listing, listing_id)

    if not listing:
        return jsonify(message="Listing not found"), 404

    # Ensure ownership
    if listing.landlord_id != user_id:
        return jsonify(message="Unauthorized"), 403

    # Prevent duplicate active featured listing
    if listing.is_featured and (
        listing.featured_until and
        listing.featured_until > datetime.utcnow()
    ):
        return jsonify(
            message="Listing is already featured"
        ), 400

    payment = Payment(
        user_id=user_id,
        listing_id=listing_id,
        amount=amount,
        payment_type='featured',
        payment_method=data.get(
            'payment_method',
            'mpesa'
        ),
        mpesa_code=data.get('mpesa_code'),
        status='pending'
    )

    db.session.add(payment)
    db.session.commit()

    return jsonify(
        message="Payment initiated successfully",
        payment_id=payment.id,
        payment_status=payment.status
    ), 201


# =========================================
# SUBSCRIPTION PAYMENT
# =========================================
@payments_bp.route('/subscription', methods=['POST'])
@jwt_required()
def pay_subscription():

    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if not user:
        return jsonify(message="User not found"), 404

    if user.role != 'landlord':
        return jsonify(
            message="Only landlords can subscribe"
        ), 403

    data = request.get_json()

    if not data:
        return jsonify(message="Missing JSON body"), 400

    amount = data.get('amount', 1000)

    payment = Payment(
        user_id=user_id,
        listing_id=None,
        amount=amount,
        payment_type='subscription',
        payment_method=data.get(
            'payment_method',
            'mpesa'
        ),
        mpesa_code=data.get('mpesa_code'),
        status='pending'
    )

    db.session.add(payment)
    db.session.commit()

    return jsonify(
        message="Subscription payment initiated",
        payment_id=payment.id,
        payment_status=payment.status
    ), 201


# =========================================
# CONFIRM PAYMENT
# =========================================
@payments_bp.route('/<int:payment_id>/confirm', methods=['PATCH'])
@jwt_required()
def confirm_payment(payment_id):

    user_id = int(get_jwt_identity())

    payment = db.session.get(Payment, payment_id)

    if not payment:
        return jsonify(message="Payment not found"), 404

    # Ensure payment belongs to user
    if payment.user_id != user_id:
        return jsonify(message="Unauthorized"), 403

    # Prevent double confirmation
    if payment.status == 'successful':
        return jsonify(
            message="Payment already confirmed"
        ), 400

    # Mark payment successful
    payment.status = 'successful'

    # =====================================
    # FEATURED LISTING PAYMENT
    # =====================================
    if payment.payment_type == 'featured':

        listing = payment.listing

        if listing:

            listing.is_featured = True

            listing.featured_until = (
                datetime.utcnow() + timedelta(days=7)
            )

    # =====================================
    # SUBSCRIPTION PAYMENT
    # =====================================
    elif payment.payment_type == 'subscription':

        user = payment.user

        user.plan_type = 'premium'

        # Extend existing premium plan
        if (
            user.plan_expiry and
            user.plan_expiry > datetime.utcnow()
        ):

            user.plan_expiry = (
                user.plan_expiry + timedelta(days=30)
            )

        else:

            user.plan_expiry = (
                datetime.utcnow() + timedelta(days=30)
            )

    db.session.commit()

    return jsonify(
        message="Payment confirmed successfully",
        payment_status=payment.status
    ), 200


# =========================================
# GET MY PAYMENTS
# =========================================
@payments_bp.route('/my', methods=['GET'])
@jwt_required()
def get_my_payments():

    user_id = int(get_jwt_identity())

    payments = Payment.query.filter_by(
        user_id=user_id
    ).order_by(
        Payment.created_at.desc()
    ).all()

    return jsonify([
        {
            'id': p.id,
            'amount': p.amount,
            'payment_type': p.payment_type,
            'payment_method': p.payment_method,
            'mpesa_code': p.mpesa_code,
            'status': p.status,

            'listing': {
                'id': p.listing.id,
                'title': p.listing.title
            } if p.listing else None,

            'created_at': (
                p.created_at.isoformat()
                if p.created_at else None
            )
        }
        for p in payments
    ]), 200