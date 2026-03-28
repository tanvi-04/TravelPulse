import React, { useState } from 'react';

export default function SearchBar({ onSearch, loading }) {
  const today = new Date().toISOString().split('T')[0];
  const [form, setForm] = useState({
    origin: '',
    destination: '',
    departure_date: today,
    passengers: 1,
    cabin_class: 'economy',
    max_stops: 2,
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSearch({ ...form, passengers: parseInt(form.passengers, 10), max_stops: parseInt(form.max_stops, 10) });
  };

  return (
    <form className="search-bar" onSubmit={handleSubmit}>
      <div className="search-row">
        <div className="input-group">
          <label>From</label>
          <input name="origin" value={form.origin} onChange={handleChange} placeholder="JFK" maxLength={3} required />
        </div>
        <div className="input-group">
          <label>To</label>
          <input name="destination" value={form.destination} onChange={handleChange} placeholder="LAX" maxLength={3} required />
        </div>
        <div className="input-group">
          <label>Departure</label>
          <input type="date" name="departure_date" value={form.departure_date} onChange={handleChange} min={today} required />
        </div>
        <div className="input-group">
          <label>Passengers</label>
          <select name="passengers" value={form.passengers} onChange={handleChange}>
            {[1,2,3,4,5,6].map(n => <option key={n} value={n}>{n}</option>)}
          </select>
        </div>
        <div className="input-group">
          <label>Cabin</label>
          <select name="cabin_class" value={form.cabin_class} onChange={handleChange}>
            <option value="economy">Economy</option>
            <option value="premium_economy">Premium Economy</option>
            <option value="business">Business</option>
            <option value="first">First</option>
          </select>
        </div>
        <button type="submit" className="search-btn" disabled={loading}>
          {loading ? 'Searching...' : 'Search'}
        </button>
      </div>
    </form>
  );
}
