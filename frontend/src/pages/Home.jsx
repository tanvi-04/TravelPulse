import React from 'react';
import { useNavigate } from 'react-router-dom';

export default function Home() {
  const navigate = useNavigate();
  return (
    <div className="home">
      <div className="hero">
        <h1>Find Your Next Adventure</h1>
        <p>Search thousands of flights with real-time pricing and build multi-leg itineraries in seconds.</p>
        <button className="cta-btn" onClick={() => navigate('/search')}>Search Flights</button>
      </div>
      <div className="features">
        <div className="feature">
          <h3>Lightning Fast</h3>
          <p>Redis-backed caching delivers results in under 300ms &mdash; even at 10K concurrent searches.</p>
        </div>
        <div className="feature">
          <h3>Multi-Leg Itineraries</h3>
          <p>Combine flights across carriers into a single itinerary with 2x faster search flows.</p>
        </div>
        <div className="feature">
          <h3>Live Pricing</h3>
          <p>Pricing data from DynamoDB ensures freshness without sacrificing speed.</p>
        </div>
      </div>
    </div>
  );
}
