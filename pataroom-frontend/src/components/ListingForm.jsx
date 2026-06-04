import { useState, useEffect } from "react";

function ListingForm({
  onSubmit,
  initialData = null,
  buttonText = "Submit"
}) {
  const [formData, setFormData] = useState({
    title: "",
    price: "",
    deposit: "",
    county: "",
    area: "",
    estate: "",
    room_type: "bedsitter",
    amenities: "",
    whatsapp_number: "",
  });

  useEffect(() => {
    if (initialData) {
      setFormData(initialData);
    }
  }, [initialData]);

  function handleChange(e) {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  }

  function handleSubmit(e) {
    e.preventDefault();
    onSubmit(formData);
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="bg-white shadow-md p-6 rounded-xl"
    >

      <div className="grid md:grid-cols-2 gap-4">

        <input
          name="title"
          placeholder="Title"
          value={formData.title}
          onChange={handleChange}
          className="border p-3 rounded"
        />

        <input
          name="price"
          type="number"
          placeholder="Price"
          value={formData.price}
          onChange={handleChange}
          className="border p-3 rounded"
        />

        <input
          name="deposit"
          type="number"
          placeholder="Deposit"
          value={formData.deposit}
          onChange={handleChange}
          className="border p-3 rounded"
        />

        <input
          name="county"
          placeholder="County"
          value={formData.county}
          onChange={handleChange}
          className="border p-3 rounded"
        />

        <input
          name="area"
          placeholder="Area"
          value={formData.area}
          onChange={handleChange}
          className="border p-3 rounded"
        />

        <input
          name="estate"
          placeholder="Estate"
          value={formData.estate}
          onChange={handleChange}
          className="border p-3 rounded"
        />

        <select
          name="room_type"
          value={formData.room_type}
          onChange={handleChange}
          className="border p-3 rounded"
        >
          <option value="bedsitter">Bedsitter</option>
          <option value="single">Single Room</option>
          <option value="1 bedroom">1 Bedroom</option>
          <option value="2 bedroom">2 Bedroom</option>
        </select>

        <input
          name="whatsapp_number"
          placeholder="WhatsApp Number"
          value={formData.whatsapp_number}
          onChange={handleChange}
          className="border p-3 rounded"
        />

      </div>

      <textarea
        name="amenities"
        placeholder="Amenities"
        value={formData.amenities}
        onChange={handleChange}
        className="border p-3 rounded w-full mt-4"
      />

      <button
        type="submit"
        className="mt-6 bg-blue-600 text-white px-6 py-3 rounded-lg w-full"
      >
        {buttonText}
      </button>

    </form>
  );
}

export default ListingForm;