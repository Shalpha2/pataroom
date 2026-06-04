import { useState } from "react";

function FilterBar({ onFilter }) {
  const [filters, setFilters] = useState({
    min_price: "",
    max_price: "",
    room_type: "",
    featured_only: false,
    available_only: false,
    sort_by: ""
  });

  function handleChange(e) {
    const { name, value, type, checked } = e.target;

    setFilters((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value
    }));
  }

  function handleApply() {
    if (onFilter) {
      onFilter(filters);
    }
  }

  function handleReset() {
    const resetFilters = {
      min_price: "",
      max_price: "",
      room_type: "",
      featured_only: false,
      available_only: false,
      sort_by: ""
    };

    setFilters(resetFilters);

    if (onFilter) {
      onFilter(resetFilters);
    }
  }

  return (
    <div className="bg-white shadow-md rounded-xl p-4 mb-6">

      <h3 className="font-semibold text-lg mb-4">
        Filters
      </h3>

      <div className="grid md:grid-cols-3 gap-4">

        {/* Min Price */}
        <input
          type="number"
          name="min_price"
          placeholder="Min Price"
          value={filters.min_price}
          onChange={handleChange}
          className="border rounded-lg p-3"
        />

        {/* Max Price */}
        <input
          type="number"
          name="max_price"
          placeholder="Max Price"
          value={filters.max_price}
          onChange={handleChange}
          className="border rounded-lg p-3"
        />

        {/* Room Type */}
        <select
          name="room_type"
          value={filters.room_type}
          onChange={handleChange}
          className="border rounded-lg p-3"
        >
          <option value="">
            All Room Types
          </option>

          <option value="single">
            Single Room
          </option>

          <option value="bedsitter">
            Bedsitter
          </option>

          <option value="1 bedroom">
            1 Bedroom
          </option>

          <option value="2 bedroom">
            2 Bedroom
          </option>

          <option value="3 bedroom">
            3 Bedroom
          </option>
        </select>

      </div>

      {/* Checkboxes */}
      <div className="flex flex-wrap gap-6 mt-4">

        <label className="flex items-center gap-2">
          <input
            type="checkbox"
            name="featured_only"
            checked={filters.featured_only}
            onChange={handleChange}
          />
          Featured Only
        </label>

        <label className="flex items-center gap-2">
          <input
            type="checkbox"
            name="available_only"
            checked={filters.available_only}
            onChange={handleChange}
          />
          Available Only
        </label>

      </div>

      {/* Sort */}
      <div className="mt-4">

        <select
          name="sort_by"
          value={filters.sort_by}
          onChange={handleChange}
          className="border rounded-lg p-3 w-full"
        >
          <option value="">
            Sort By
          </option>

          <option value="price_asc">
            Price: Low to High
          </option>

          <option value="price_desc">
            Price: High to Low
          </option>

          <option value="newest">
            Newest Listings
          </option>

        </select>

      </div>

      {/* Buttons */}
      <div className="flex gap-3 mt-6">

        <button
          onClick={handleApply}
          className="bg-blue-600 text-white px-5 py-2 rounded-lg"
        >
          Apply Filters
        </button>

        <button
          onClick={handleReset}
          className="bg-gray-300 px-5 py-2 rounded-lg"
        >
          Reset
        </button>

      </div>

    </div>
  );
}

export default FilterBar;