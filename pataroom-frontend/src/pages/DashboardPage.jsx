import { useEffect, useState } from "react";

import Navbar from "../components/Navbar";
import ListingCard from "../components/ListingCard";
import BookingCard from "../components/BookingCard";

import API from "../api/axios";

function DashboardPage() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  async function fetchDashboard() {
    try {
      const response = await API.get("/dashboard/landlord");
      setDashboard(response.data);
    } catch (error) {
      console.error("Dashboard error:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchDashboard();
  }, []);

  // DELETE LISTING
  async function handleDelete(listingId) {
    const confirmed = window.confirm(
      "Are you sure you want to delete this listing?"
    );

    if (!confirmed) return;

    try {
      await API.delete(`/listings/${listingId}`);

      setDashboard((prev) => ({
        ...prev,
        listings: prev.listings.filter(
          (listing) => listing.id !== listingId
        ),
      }));
    } catch (error) {
      console.error("Delete failed:", error);
    }
  }

  // UPDATE BOOKING STATUS (optional UI update)
  function handleStatusChange(bookingId, newStatus) {
    setDashboard((prev) => ({
      ...prev,
      listings: prev.listings.map((listing) => ({
        ...listing,
        bookings: listing.bookings.map((booking) =>
          booking.id === bookingId
            ? { ...booking, status: newStatus }
            : booking
        ),
      })),
    }));
  }

  if (loading) {
    return (
      <>
        <Navbar />
        <div className="text-center py-10">
          Loading dashboard...
        </div>
      </>
    );
  }

  if (!dashboard) {
    return (
      <>
        <Navbar />
        <div className="text-center py-10">
          No dashboard data found
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar />

      <div className="max-w-7xl mx-auto p-6">

        {/* HEADER */}
        <h1 className="text-4xl font-bold mb-8">
          Landlord Dashboard
        </h1>

        {/* STATS */}
        <div className="grid md:grid-cols-3 gap-6 mb-10">

          <div className="bg-white p-6 rounded-xl shadow">
            <p className="text-gray-500">Total Listings</p>
            <p className="text-3xl font-bold">
              {dashboard.total_listings}
            </p>
          </div>

          <div className="bg-white p-6 rounded-xl shadow">
            <p className="text-gray-500">Available Listings</p>
            <p className="text-3xl font-bold">
              {dashboard.available_listings}
            </p>
          </div>

          <div className="bg-white p-6 rounded-xl shadow">
            <p className="text-gray-500">Booking Requests</p>
            <p className="text-3xl font-bold">
              {dashboard.total_bookings}
            </p>
          </div>

        </div>

        {/* LISTINGS */}
        <h2 className="text-2xl font-bold mb-4">
          My Listings
        </h2>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">

          {dashboard.listings.map((listing) => (
            <ListingCard
              key={listing.id}
              listing={listing}
              showActions={true}
              onDelete={handleDelete}
            />
          ))}

        </div>

        {/* BOOKINGS */}
        <h2 className="text-2xl font-bold mt-12 mb-4">
          Booking Requests
        </h2>

        <div className="space-y-4">

          {dashboard.listings.flatMap((listing) =>
            listing.bookings.map((booking) => (
              <BookingCard
                key={booking.id}
                booking={booking}
                showActions={true}
                onStatusChange={handleStatusChange}
              />
            ))
          )}

        </div>

      </div>
    </>
  );
}

export default DashboardPage;