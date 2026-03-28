import React, { useEffect, useState } from 'react';
import { getItineraries, deleteItinerary } from '../services/api';

export default function Itinerary() {
  const [itineraries, setItineraries] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const load = async () => {
    try {
      const data = await getItineraries();
      setItineraries(data);
    } catch {
      setError('Login required to view itineraries.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(); }, []);

  const handleDelete = async (id) => {
    if (!window.confirm('Delete this itinerary?')) return;
    await deleteItinerary(id);
    setItineraries((prev) => prev.filter((i) => i.id !== id));
  };

  if (loading) return <div className="loading">Loading...</div>;
  if (error) return <div className="error">{error}</div>;
  if (itineraries.length === 0) return <div className="empty">No itineraries yet. Search for flights to get started.</div>;

  return (
    <div className="itinerary-page">
      <h2>My Itineraries</h2>
      {itineraries.map((it) => (
        <div key={it.id} className="itinerary-card">
          <div className="itinerary-header">
            <h3>{it.title}</h3>
            <div>
              <span className={`status status-${it.status}`}>{it.status}</span>
              <button className="delete-btn" onClick={() => handleDelete(it.id)}>Delete</button>
            </div>
          </div>
          <p>{it.legs.length} leg{it.legs.length !== 1 ? 's' : ''} &middot; Total: ${parseFloat(it.total_price || 0).toFixed(2)}</p>
          {it.legs.map((leg) => (
            <div key={leg.id} className="leg-row">
              <span>Leg {leg.sequence}: {leg.origin} &rarr; {leg.destination}</span>
              <span>{leg.carrier} {leg.flight_number}</span>
              <span>${parseFloat(leg.price || 0).toFixed(2)}</span>
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}
