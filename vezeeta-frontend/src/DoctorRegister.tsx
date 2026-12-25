import React, { useState } from "react";
import { api, errorMessage } from "./api";
import { LOCATIONS, SPECIALTIES } from "./constants";
import { Notice } from "./PageState";

const DoctorRegister: React.FC = () => {
  const [error, setError] = useState("");
  const [sent, setSent] = useState(false);

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const { request_message, ...doctor_data } = Object.fromEntries(
      new FormData(event.currentTarget)
    );
    setError("");
    try {
      await api("/request", "POST", { request_message, doctor_data });
      setSent(true);
    } catch (reason) {
      setError(errorMessage(reason));
    }
  };

  if (sent) {
    return (
      <section className="page narrow">
        <Notice
          kind="success"
          text="Your request was sent. An admin will review it."
        />
      </section>
    );
  }

  return (
    <section className="page narrow">
      <form className="panel form" onSubmit={handleSubmit}>
        <h1>Join as a doctor</h1>
        <label>
          Specialty
          <select name="specialty" defaultValue="" required>
            <option value="" disabled>
              Select
            </option>
            {SPECIALTIES.map((name) => (
              <option key={name}>{name}</option>
            ))}
          </select>
        </label>
        <label>
          Clinic area
          <select name="location" defaultValue="" required>
            <option value="" disabled>
              Select
            </option>
            {LOCATIONS.map((name) => (
              <option key={name}>{name}</option>
            ))}
          </select>
        </label>
        <div className="two-columns">
          <label>
            Experience (years)
            <input type="number" name="experience" min="0" max="80" required />
          </label>
          <label>
            Waiting time (minutes)
            <input type="number" name="waiting_time" min="0" required />
          </label>
        </div>
        <label>
          Visit price (EGP)
          <input type="number" name="price" min="0" required />
        </label>
        <label>
          Message to the admin
          <textarea name="request_message" rows={3} required />
        </label>
        <Notice kind="error" text={error} />
        <button type="submit" className="button">
          Send request
        </button>
      </form>
    </section>
  );
};

export default DoctorRegister;
