import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Search from './pages/Search';
import Itinerary from './pages/Itinerary';

export default function App() {
  return (
    <BrowserRouter>
      <div className="app">
        <nav className="navbar">
          <a href="/" className="nav-logo">TravelPulse</a>
          <div className="nav-links">
            <a href="/search">Search Flights</a>
            <a href="/itinerary">My Itineraries</a>
          </div>
        </nav>
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/search" element={<Search />} />
            <Route path="/itinerary" element={<Itinerary />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}
