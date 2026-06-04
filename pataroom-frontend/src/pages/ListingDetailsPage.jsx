import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";

import Navbar from "../components/Navbar";
import API from "../api/axios";

function ListingDetailsPage() {
  const { id } = useParams();

  const [listing, setListing] = useState(null);
  const [loading, setLoading] = useState(true);

  async function fetchListing() {
    try {
      const response = await API.get(`/listings/${id}`);
      setListing(response.data);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchListing();
  }, [id]);

  if (loading) {
    return (
      <>
        <Navbar />
        <div className="text-center py-10">
          Loading...
        </div>
      </>
    );
  }

  if (!listing) {
    return (
      <>
        <Navbar />
        <div className="text-center py-10">
          Listing not found
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar />

      <div className="max-w-6xl mx-auto p-6">

        {/* Image */}
        <img
          src={
            listing.images?.length > 0
              ? listing.images[0].image_url
              : "https://via.placeholder.com/1000x500?text=PataRoom"
          }
          alt={listing.title}
          className="w-full h-[450px] object-cover rounded-xl"
        />

        {/* Content */}
        <div className="mt-8">

          <div className="flex justify-between items-center">

            <h1 className="text-4xl font-bold">
              {listing.title}
            </h1>

            {listing.is_featured && (
              <span className="bg-yellow-500 text-white px-4 py-2 rounded-full">
                Featured
              </span>
            )}

          </div>

          <p className="text-green-600 text-3xl font-bold mt-4">
            KES {listing.price.toLocaleString()}
          </p>

          <p className="mt-4 text-gray-600">
            {listing.county}, {listing.area}, {listing.estate}
          </p>

          <div className="mt-6 space-y-3">

            <p>
              <strong>Deposit:</strong> KES {listing.deposit}
            </p>

            <p>
              <strong>Room Type:</strong> {listing.room_type}
            </p>

            <p>
              <strong>Status:</strong> {listing.status}
            </p>

          </div>

          {/* Amenities */}
          <div className="mt-8">

            <h2 className="text-2xl font-bold mb-3">
              Amenities
            </h2>

            <p className="text-gray-700">
              {listing.amenities || "No amenities listed"}
            </p>

          </div>

          {/* Actions */}
          <div className="flex gap-4 mt-10">

            <a
              href={`https://wa.me/${listing.whatsapp_number}`}
              target="_blank"
              rel="noopener noreferrer"
              className="bg-green-600 text-white px-6 py-3 rounded-lg"
            >
              Contact on WhatsApp
            </a>

            <Link
              to={`/book/${listing.id}`}
              className="bg-blue-600 text-white px-6 py-3 rounded-lg"
            >
              Book Room
            </Link>

          </div>

        </div>

      </div>
    </>
  );
}

export default ListingDetailsPage;