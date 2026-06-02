from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

from models import db, User, Listing

listings_bp = Blueprint(
    'listings',
    __name__,
    url_prefix='/listings'
)


# =========================================
# CREATE LISTING
# =========================================
@listings_bp.route('', methods=['POST'])
@jwt_required()
def create_listing():

    user_id = get_jwt_identity()

    user = db.session.get(User, user_id)

    if not user:
        return jsonify(message="User not found"), 404

    # 🔒 Only landlords can create listings
    if user.role != 'landlord':
        return jsonify(
            message="Only landlords can create listings"
        ), 403

    # 🔒 Free plan listing limit
    if not user.can_add_listing():
        return jsonify(
            message="Free plan listing limit reached"
        ), 403

    data = request.get_json()

    required_fields = [
        'title',
        'price',
        'deposit',
        'county',
        'area',
        'estate',
        'room_type'
    ]

    for field in required_fields:
        if field not in data:
            return jsonify(
                message=f"{field} is required"
            ), 400

    listing = Listing(
        title=data['title'],
        price=data['price'],
        deposit=data['deposit'],
        county=data['county'],
        area=data['area'],
        estate=data['estate'],
        room_type=data['room_type'],
        amenities=data.get('amenities'),
        whatsapp_number=data.get('whatsapp_number'),
        landlord_id=user_id
    )

    db.session.add(listing)
    db.session.commit()

    return jsonify(
        message="Listing created successfully",
        listing_id=listing.id
    ), 201


# =========================================
# GET ALL LISTINGS
# =========================================
@listings_bp.route('', methods=['GET'])
def get_listings():

    county = request.args.get('county')
    area = request.args.get('area')
    min_price = request.args.get('min_price')
    max_price = request.args.get('max_price')
    room_type = request.args.get('room_type')

    query = Listing.query.filter_by(
        status='available',
        is_active=True
    )

    # 🔍 Filters
    if county:
        query = query.filter(
            Listing.county.ilike(f"%{county}%")
        )

    if area:
        query = query.filter(
            Listing.area.ilike(f"%{area}%")
        )

    if room_type:
        query = query.filter(
            Listing.room_type.ilike(f"%{room_type}%")
        )

    if min_price:
        query = query.filter(
            Listing.price >= float(min_price)
        )

    if max_price:
        query = query.filter(
            Listing.price <= float(max_price)
        )

    # 🔥 Featured first
    query = query.order_by(
        Listing.is_featured.desc(),
        Listing.created_at.desc()
    )

    listings = query.all()

    return jsonify([
        {
            'id': listing.id,
            'title': listing.title,
            'price': listing.price,
            'deposit': listing.deposit,
            'county': listing.county,
            'area': listing.area,
            'estate': listing.estate,
            'room_type': listing.room_type,
            'amenities': listing.amenities,
            'status': listing.status,
            'is_featured': listing.is_featured,
            'whatsapp_number': listing.whatsapp_number,
            'created_at': listing.created_at
        }
        for listing in listings
    ]), 200


# =========================================
# GET SINGLE LISTING
# =========================================
@listings_bp.route('/<int:listing_id>', methods=['GET'])
def get_single_listing(listing_id):

    listing = db.session.get(Listing, listing_id)

    if not listing or not listing.is_active:
        return jsonify(
            message="Listing not found"
        ), 404

    return jsonify({
        'id': listing.id,
        'title': listing.title,
        'price': listing.price,
        'deposit': listing.deposit,
        'county': listing.county,
        'area': listing.area,
        'estate': listing.estate,
        'room_type': listing.room_type,
        'amenities': listing.amenities,
        'status': listing.status,
        'is_featured': listing.is_featured,
        'whatsapp_number': listing.whatsapp_number,
        'created_at': listing.created_at
    }), 200


# =========================================
# UPDATE LISTING
# =========================================
@listings_bp.route('/<int:listing_id>', methods=['PATCH'])
@jwt_required()
def update_listing(listing_id):

    user_id =int(get_jwt_identity())

    listing = db.session.get(Listing, listing_id)

    if not listing:
        return jsonify(
            message="Listing not found"
        ), 404

    # 🔒 Only owner can update
    if listing.landlord_id != user_id:
        return jsonify(
            message="Unauthorized"
        ), 403

    data = request.get_json()

    # ✅ Allowed updates
    allowed_fields = [
        'title',
        'price',
        'deposit',
        'county',
        'area',
        'estate',
        'room_type',
        'amenities',
        'whatsapp_number'
    ]

    for field in allowed_fields:
        if field in data:
            setattr(listing, field, data[field])

    # ⚠️ Status updates
    if 'status' in data:

        if data['status'] not in [
            'available',
            'taken'
        ]:
            return jsonify(
                message="Invalid status"
            ), 400

        listing.status = data['status']

        # Keep active state in sync
        listing.is_active = (
            True if data['status'] == 'available'
            else False
        )

    db.session.commit()

    return jsonify(
        message="Listing updated successfully"
    ), 200


# =========================================
# DELETE LISTING (SOFT DELETE)
# =========================================
@listings_bp.route('/<int:listing_id>', methods=['DELETE'])
@jwt_required()
def delete_listing(listing_id):

    user_id = int(get_jwt_identity())

    listing = db.session.get(Listing, listing_id)

    if not listing:
        return jsonify(
            message="Listing not found"
        ), 404

    # 🔒 Only owner can delete
    if listing.landlord_id != user_id:
        return jsonify(
            message="Unauthorized"
        ), 403

    # ✅ Soft delete
    listing.is_active = False
    listing.status = 'taken'

    db.session.commit()

    return jsonify(
        message="Listing deleted successfully"
    ), 200

    


