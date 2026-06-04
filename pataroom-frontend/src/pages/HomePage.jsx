import { useEffect, useState } from "react";

import Navbar from "../components/Navbar";
import SearchBar from "../components/SearchBar";
import FilterBar from "../components/FilterBar";
import ListingCard from "../components/ListingCard";

import API from "../api/axios";

function HomePage() {

  const [listings, setListings] = useState([]);
  const [loading, setLoading] = useState(true);

  async function fetchListings(params = {}) {
    try {

      const response = await API.get(
        "/listings",
        {
          params
        }
      );

      setListings(response.data);

    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchListings();
  }, []);

  function handleSearch(filters) {
    fetchListings(filters);
  }

  function handleFilter(filters) {
    fetchListings(filters);
  }

  return (
    <>
      <Navbar />

      {/* Hero */}
      <section className="bg-blue-600 text-white py-16 text-center">

        <h1 className="text-5xl font-bold mb-4">
          Find Your Next Room
        </h1>

        <p className="text-xl">
          Browse rooms and apartments across Kenya
        </p>

      </section>

      <div className="max-w-7xl mx-auto p-6">

        <SearchBar
          onSearch={handleSearch}
        />

        <FilterBar
          onFilter={handleFilter}
        />

        {/* Listings */}
        {loading ? (

          <div className="text-center py-10">
            Loading...
          </div>

        ) : (

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">

            {listings.map((listing) => (
              <ListingCard
                key={listing.id}
                listing={listing}
              />
            ))}

          </div>

        )}

      </div>
    </>
  );
}

export default HomePage;