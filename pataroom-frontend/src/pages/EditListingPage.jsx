import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import Navbar from "../components/Navbar";
import ListingForm from "../components/ListingForm";
import API from "../api/axios";

function EditListingPage() {
  const { id } = useParams();

  const navigate = useNavigate();

  const [listing, setListing] = useState(null);
  const [loading, setLoading] = useState(true);

  async function fetchListing() {
    try {

      const response =
        await API.get(`/listings/${id}`);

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

  async function handleUpdate(
    formData
  ) {
    try {

      await API.patch(
        `/listings/${id}`,
        formData
      );

      alert(
        "Listing updated successfully"
      );

      navigate("/dashboard");

    } catch (error) {
      console.error(error);
    }
  }

  if (loading) {
    return (
      <>
        <Navbar />
        <div className="p-10">
          Loading...
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar />

      <div className="max-w-4xl mx-auto p-6">

        <h1 className="text-3xl font-bold mb-6">
          Edit Listing
        </h1>

        <ListingForm
          initialData={listing}
          onSubmit={handleUpdate}
          buttonText="Update Listing"
        />

      </div>
    </>
  );
}

export default EditListingPage;