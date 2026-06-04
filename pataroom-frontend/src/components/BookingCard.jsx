import { useState } from "react";
import API from "../api/axios";

function BookingCard({
  booking,
  showActions = false,
  onStatusChange,
}) {
  const [loading, setLoading] = useState(false);

  async function updateStatus(status) {
    try {
      setLoading(true);

      await API.patch(
        `/bookings/${booking.id}/status`,
        { status }
      );

      if (onStatusChange) {
        onStatusChange(booking.id, status);
      }

    } catch (error) {
      console.error(error);
      alert("Failed to update booking");
    } finally {
      setLoading(false);
    }
  }

  const statusStyles = {
    pending: "bg-yellow-100 text-yellow-800",
    accepted: "bg-green-100 text-green-800",
    rejected: "bg-red-100 text-red-800",
  };

  return (
    <div className="border rounded-xl p-4 bg-white shadow-sm">

      {/* Booking Message */}
      <div className="mb-3">
        <h4 className="font-semibold">
          Tenant Message
        </h4>

        <p className="text-gray-600 mt-1">
          {booking.message || "No message provided"}
        </p>
      </div>

      {/* Move-in Date */}
      <div className="mb-3">
        <span className="font-medium">
          Move-in Date:
        </span>{" "}
        {booking.moving_in_date}
      </div>

      {/* Status */}
      <div className="mb-4">
        <span
          className={`px-3 py-1 rounded-full text-sm font-medium ${
            statusStyles[booking.status]
          }`}
        >
          {booking.status}
        </span>
      </div>

      {/* Actions */}
      {showActions &&
        booking.status === "pending" && (
          <div className="flex gap-3">

            <button
              disabled={loading}
              onClick={() =>
                updateStatus("accepted")
              }
              className="bg-green-600 text-white px-4 py-2 rounded-lg"
            >
              Accept
            </button>

            <button
              disabled={loading}
              onClick={() =>
                updateStatus("rejected")
              }
              className="bg-red-600 text-white px-4 py-2 rounded-lg"
            >
              Reject
            </button>

          </div>
        )}

    </div>
  );
}

export default BookingCard;