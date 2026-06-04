import { useState } from "react";

function SearchBar({ onSearch }) {
  const [filters, setFilters] = useState({
    county: "",
    area: "",
    room_type: "",
  });

  function handleChange(e) {
    setFilters({
      ...filters,
      [e.target.name]: e.target.value,
    });
  }

  function handleSubmit(e) {
    e.preventDefault();

    if (onSearch) {
      onSearch(filters);
    }
  }

  function handleReset() {
    const resetFilters = {
      county: "",
      area: "",
      room_type: "",
    };

    setFilters(resetFilters);

    if (onSearch) {
      onSearch(resetFilters);
    }
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="bg-white shadow-md rounded-xl p-4 mb-6"
    >
      <div className="grid md:grid-cols-4 gap-4">

        {/* County */}
        <input
          type="text"
          name="county"
          placeholder="County"
          value={filters.county}
          onChange={handleChange}
          className="border rounded-lg p-3"
        />

        {/* Area */}
        <input
          type="text"
          name="area"
          placeholder="Area"
          value={filters.area}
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

        {/* Buttons */}
        <div className="flex gap-2">

          <button
            type="submit"
            className="flex-1 bg-blue-600 text-white rounded-lg"
          >
            Search
          </button>

          <button
            type="button"
            onClick={handleReset}
            className="flex-1 bg-gray-200 rounded-lg"
          >
            Reset
          </button>

        </div>

      </div>
    </form>
  );
}

export default SearchBar;