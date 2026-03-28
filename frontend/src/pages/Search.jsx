import React, { useState } from 'react';
import SearchBar from '../components/SearchBar';
import FlightCard from '../components/FlightCard';
import PriceDisplay from '../components/PriceDisplay';
import ItineraryBuilder from '../components/ItineraryBuilder';
import { searchFlights, createItinerary } from '../services/api';

export default function Search() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [meta, setMeta] = useState(null);
  const [selected, setSelected] = useState([]);

  const handleSearch = async (params) => {
    setLoading(true);
    setError('');
    try {
      const data = await searchFlights(params);
      setResults(data.results);
      setMeta({ cached: data.cached, time: data.search_time_ms, count: data.result_count });
    } catch (e) {
      setError('Search failed — is the API server running?');
    } finally {
      setLoading(false);
    }
  };

  // prevent duplicate legs if user clicks select twice
  const handleSelect = (flight) => {
    setSelected((prev) => prev.find((f) => f.flight_id === flight.flight_id) ? prev : [...prev, flight]);
  };

  const handleRemove = (id) => {
    setSelected((prev) => prev.filter((f) => f.flight_id !== id));
  };

  // TODO: let user name the itinerary before saving
  const handleSave = async () => {
    try {
      await createItinerary({
        title: `Trip ${new Date().toLocaleDateString()}`,
        legs: selected.map((f, i) => ({
          sequence: i + 1,
          origin: f.origin,
          destination: f.destination,
          departure_dt: f.departure_dt,
          arrival_dt: f.arrival_dt,
          carrier: f.carrier,
          flight_number: f.flight_number,
          cabin_class: f.cabin_class,
          price: f.price_usd,
        })),
      });
      alert('Itinerary saved!');
      setSelected([]);
    } catch {
      alert('Login required to save itineraries.');
    }
  };

  return (
    <div className="search-page">
      <h2>Search Flights</h2>
      <SearchBar onSearch={handleSearch} loading={loading} />
      {meta && (
        <p className="search-meta">
          {meta.count} results · {meta.time}ms · {meta.cached ? 'cached' : 'live'}
        </p>
      )}
      {error && <p className="error">{error}</p>}
      <PriceDisplay results={results} />
      <ItineraryBuilder selectedFlights={selected} onRemove={handleRemove} onSave={handleSave} />
      <div className="results">
        {results.map((f) => (
          <FlightCard key={f.flight_id} flight={f} onSelect={handleSelect} />
        ))}
      </div>
    </div>
  );
}
