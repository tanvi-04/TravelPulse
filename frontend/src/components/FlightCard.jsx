import React from 'react';

function formatDuration(minutes) {
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  return `${h}h ${m}m`;
}

function formatTime(dtStr) {
  return new Date(dtStr).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

export default function FlightCard({ flight, onSelect }) {
  return (
    <div className="flight-card">
      <div className="flight-route">
        <div className="flight-time">
          <span className="time">{formatTime(flight.departure_dt)}</span>
          <span className="iata">{flight.origin}</span>
        </div>
        <div className="flight-middle">
          <span className="carrier">{flight.carrier} {flight.flight_number}</span>
          <div className="flight-line">
            <div className="line" />
            <span className="stops">{flight.stops === 0 ? 'Nonstop' : `${flight.stops} stop${flight.stops > 1 ? 's' : ''}`}</span>
          </div>
          <span className="duration">{formatDuration(flight.duration_minutes)}</span>
        </div>
        <div className="flight-time">
          <span className="time">{formatTime(flight.arrival_dt)}</span>
          <span className="iata">{flight.destination}</span>
        </div>
      </div>
      <div className="flight-price">
        <span className="price">${flight.price_usd.toFixed(2)}</span>
        <span className="cabin">{flight.cabin_class}</span>
        <button className="select-btn" onClick={() => onSelect(flight)}>Select</button>
      </div>
    </div>
  );
}
