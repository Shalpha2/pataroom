import { Link } from "react-router-dom";

function ListingCard({
  listing,
  showActions = false,
  onDelete,
}) {
  return (
    <div className="bg-white shadow-md rounded-xl p-4">

      {/* Image */}
      <img
        src={
          listing.images?.[0]?.image_url ||
          "https://via.placeholder.com/400x250"
        }
        alt={listing.title}
        className="w-full h-48 object-cover rounded-lg"
      />

      {/* Title */}
      <h2 className="text-xl font-bold mt-3">
        {listing.title}
      </h2>

      {/* Location */}
      <p className="text-gray-600">
        {listing.area}, {listing.county}
      </p>

      {/* Price */}
      <p className="text-green-600 font-bold mt-2">
        KES {listing.price}
      </p>

      {/* Room type */}
      <p className="text-sm text-gray-500">
        {listing.room_type}
      </p>

      {/* WhatsApp */}
      {listing.whatsapp_number && (
        <a
          href={`https://wa.me/${listing.whatsapp_number}`}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-block mt-3 text-green-600 font-medium"
        >
          Contact WhatsApp
        </a>
      )}

      {/* Actions (Landlord only) */}
      {showActions && (
        <div className="flex gap-2 mt-4">

          <Link
            to={`/edit-listing/${listing.id}`}
            className="flex-1 bg-yellow-500 text-white text-center py-2 rounded-lg"
          >
            Edit
          </Link>

          <button
            onClick={() => onDelete(listing.id)}
            className="flex-1 bg-red-600 text-white py-2 rounded-lg"
          >
            Delete
          </button>

        </div>
      )}

    </div>
  );
}

export default ListingCard;