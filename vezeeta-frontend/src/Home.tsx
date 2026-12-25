import React from "react";
import { Link } from "react-router-dom";
import { SPECIALTIES } from "./constants";

const STEPS = [
  ["Find a doctor", "Filter by specialty, area, price, rating and experience."],
  ["Pick a time", "Choose one of the times in the next three days."],
  ["Get confirmed", "Follow the booking until the doctor accepts it."],
];

const Home: React.FC = () => (
  <>
    <section className="hero">
      <div className="page">
        <h1>Find the right doctor and book in minutes</h1>
        <p>Compare doctors by specialty, area, price and patient ratings.</p>
        <Link to="/doctors" className="button">
          Browse doctors
        </Link>
      </div>
    </section>
    <section className="page">
      <h2>Browse by specialty</h2>
      <div className="chips">
        {SPECIALTIES.map((name) => (
          <Link key={name} to={`/doctors?specialty=${encodeURIComponent(name)}`}>
            {name}
          </Link>
        ))}
      </div>
      <h2>How it works</h2>
      <ol className="steps">
        {STEPS.map(([title, text]) => (
          <li key={title}>
            <h3>{title}</h3>
            <p>{text}</p>
          </li>
        ))}
      </ol>
    </section>
  </>
);

export default Home;
