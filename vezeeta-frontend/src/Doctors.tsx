import React, { useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import {
  faBriefcase,
  faLocationDot,
  faStar,
  faStethoscope,
} from "@fortawesome/free-solid-svg-icons";
import Avatar from "./Avatar";
import { LOCATIONS, SPECIALTIES } from "./constants";
import { Empty, Loading, Notice } from "./PageState";
import { Doctor } from "./types";
import { useLoad } from "./useLoad";

const NO_FILTERS = {
  specialty: "",
  location: "",
  gender: "",
  maxPrice: "",
  minRating: "",
  minExperience: "",
  sort: "rating",
};

const SORTERS: Record<string, (a: Doctor, b: Doctor) => number> = {
  rating: (a, b) => b.doctor_information.rating - a.doctor_information.rating,
  price: (a, b) => a.doctor_information.price - b.doctor_information.price,
  experience: (a, b) =>
    b.doctor_information.experience - a.doctor_information.experience,
};

const Doctors: React.FC = () => {
  const [params] = useSearchParams();
  const { data: doctors, error } = useLoad<Doctor[]>("/doctor/");
  const [filters, setFilters] = useState({
    ...NO_FILTERS,
    specialty: params.get("specialty") ?? "",
  });

  const handleChange = (
    event: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => setFilters({ ...filters, [event.target.name]: event.target.value });

  const visible = (doctors ?? [])
    .filter(({ gender, doctor_information: info }) => {
      const matches = (filter: string, value: string) =>
        !filter || filter === value;
      return (
        matches(filters.specialty, info.specialty) &&
        matches(filters.location, info.location) &&
        matches(filters.gender, gender) &&
        (!filters.maxPrice || info.price <= Number(filters.maxPrice)) &&
        info.rating >= Number(filters.minRating) &&
        info.experience >= Number(filters.minExperience)
      );
    })
    .sort(SORTERS[filters.sort]);

  return (
    <section className="page">
      <h1>Doctors</h1>
      <div className="panel filters">
        <label>
          Specialty
          <select name="specialty" value={filters.specialty} onChange={handleChange}>
            <option value="">All</option>
            {SPECIALTIES.map((name) => (
              <option key={name}>{name}</option>
            ))}
          </select>
        </label>
        <label>
          Area
          <select name="location" value={filters.location} onChange={handleChange}>
            <option value="">All</option>
            {LOCATIONS.map((name) => (
              <option key={name}>{name}</option>
            ))}
          </select>
        </label>
        <label>
          Gender
          <select name="gender" value={filters.gender} onChange={handleChange}>
            <option value="">All</option>
            <option value="male">Male</option>
            <option value="female">Female</option>
          </select>
        </label>
        <label>
          Max price (EGP)
          <input type="number" name="maxPrice" min="0" value={filters.maxPrice} onChange={handleChange} />
        </label>
        <label>
          Min rating
          <input type="number" name="minRating" min="0" max="5" value={filters.minRating} onChange={handleChange} />
        </label>
        <label>
          Min experience
          <input type="number" name="minExperience" min="0" value={filters.minExperience} onChange={handleChange} />
        </label>
        <label>
          Sort by
          <select name="sort" value={filters.sort} onChange={handleChange}>
            <option value="rating">Highest rating</option>
            <option value="price">Lowest price</option>
            <option value="experience">Most experience</option>
          </select>
        </label>
        <button type="button" className="button light" onClick={() => setFilters(NO_FILTERS)}>
          Clear
        </button>
      </div>

      <Notice kind="error" text={error} />
      {!doctors && !error && <Loading />}
      {doctors && visible.length === 0 && (
        <Empty text="No doctors match these filters." />
      )}
      <div className="doctor-grid">
        {visible.map((doctor) => (
          <DoctorCard key={doctor.id} doctor={doctor} />
        ))}
      </div>
    </section>
  );
};

const DoctorCard: React.FC<{ doctor: Doctor }> = ({ doctor }) => {
  const info = doctor.doctor_information;
  const name = `${doctor.first_name} ${doctor.last_name}`;
  return (
    <article className="panel doctor-card">
      <div className="doctor-head">
        <Avatar name={name} url={doctor.image_url} />
        <div>
          <h2>{name}</h2>
          <p>
            <FontAwesomeIcon icon={faStethoscope} /> {info.specialty}
          </p>
          <p className="rating">
            <FontAwesomeIcon icon={faStar} />{" "}
            {info.rating ? info.rating.toFixed(1) : "No reviews yet"}
          </p>
        </div>
      </div>
      <p>
        <FontAwesomeIcon icon={faLocationDot} /> {info.location}
      </p>
      <p>
        <FontAwesomeIcon icon={faBriefcase} /> {info.experience} years of
        experience
      </p>
      <div className="doctor-foot">
        <strong>{info.price} EGP</strong>
        <Link to={`/doctor/${doctor.id}`} className="button small">
          Book
        </Link>
      </div>
    </article>
  );
};

export default Doctors;
