import { useEffect, useState } from "react";

import Navbar from "../components/Navbar";
import BookingCard from "../components/BookingCard";

import API from "../api/axios";

function MyBookingsPage() {
  const [bookings, setBookings] = useState([]);
  const [loading, setLoading] = useState(true);

  async function fetchBookings() {
    try {
      const response = await API.get(
        "/bookings/my"
      );

      setBookings(response.data);

    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchBookings();
  }, []);

  if (loading) {
    return (
      <>
        <Navbar />
        <div className="text-center py-10">
          Loading bookings...
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar />

      <div className="max-w-6xl mx-auto p-6">

        <h1 className="text-4xl font-bold mb-8">
          My Bookings
        </h1>

        {bookings.length === 0 ? (
          <div className="bg-white p-8 rounded-xl shadow text-center">

            <h2 className="text-2xl font-semibold mb-2">
              No Bookings Yet
            </h2>

            <p className="text-gray-600">
              Start browsing listings and
              request a viewing.
            </p>

          </div>
        ) : (
          <div className="space-y-4">

            {bookings.map((booking) => (
              <BookingCard
                key={booking.id}
                booking={booking}
              />
            ))}

          </div>
        )}

      </div>
    </>
  );
}

export default MyBookingsPage;