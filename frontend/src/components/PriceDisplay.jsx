import React from 'react';

export default function PriceDisplay({ results }) {
  if (!results || results.length === 0) return null;

  const prices = results.map((r) => r.price_usd);
  const min = Math.min(...prices);
  const max = Math.max(...prices);
  const avg = prices.reduce((a, b) => a + b, 0) / prices.length;

  return (
    <div className="price-display">
      <div className="price-stat">
        <span className="stat-label">Lowest</span>
        <span className="stat-value best">${min.toFixed(2)}</span>
      </div>
      <div className="price-stat">
        <span className="stat-label">Average</span>
        <span className="stat-value">${avg.toFixed(2)}</span>
      </div>
      <div className="price-stat">
        <span className="stat-label">Highest</span>
        <span className="stat-value">${max.toFixed(2)}</span>
      </div>
      <div className="price-stat">
        <span className="stat-label">Results</span>
        <span className="stat-value">{results.length}</span>
      </div>
    </div>
  );
}
