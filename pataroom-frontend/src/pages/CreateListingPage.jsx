import { useState } from "react";
import { useNavigate } from "react-router-dom";

import Navbar from "../components/Navbar";
import ListingForm from "../components/ListingForm";
import API from "../api/axios";

function CreateListingPage() {
  const navigate = useNavigate();

  const [loading, setLoading] = useState(false);

  async function handleCreate(formData) {
    try {
      setLoading(true);

      await API.post("/listings", formData);

      alert("Listing created successfully");

      navigate("/dashboard");

    } catch (error) {
      console.error(error);

      alert(
        error.response?.data?.message ||
        "Failed to create listing"
      );

    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <Navbar />

      <div className="max-w-4xl mx-auto p-6">

        <h1 className="text-3xl font-bold mb-6">
          Create New Listing
        </h1>

        <ListingForm
          onSubmit={handleCreate}
          buttonText={
            loading
              ? "Creating..."
              : "Create Listing"
          }
        />

      </div>
    </>
  );
}

export default CreateListingPage;