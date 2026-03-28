import React from 'react';

export default function ItineraryBuilder({ selectedFlights, onRemove, onSave }) {
  const total = selectedFlights.reduce((sum, f) => sum + f.price_usd, 0);

  if (selectedFlights.length === 0) {
    return (
      <div className="itinerary-builder empty">
        <p>Select flights to build your itinerary</p>
      </div>
    );
  }

  return (
    <div className="itinerary-builder">
      <h3>Your Itinerary ({selectedFlights.length} leg{selectedFlights.length > 1 ? 's' : ''})</h3>
      {selectedFlights.map((flight, i) => (
        <div key={flight.flight_id} className="itinerary-leg">
          <span className="leg-num">Leg {i + 1}</span>
          <span>{flight.origin} &rarr; {flight.destination}</span>
          <span>{flight.carrier} {flight.flight_number}</span>
          <span>${flight.price_usd.toFixed(2)}</span>
          <button className="remove-btn" onClick={() => onRemove(flight.flight_id)}>&times;</button>
        </div>
      ))}
      <div className="itinerary-total">
        <strong>Total: ${total.toFixed(2)}</strong>
        <button className="save-btn" onClick={onSave}>Save Itinerary</button>
      </div>
    </div>
  );
}
