import React, { useState } from "react";
import { Link, useParams } from "react-router-dom";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import {
  faBriefcase,
  faClock,
  faLocationDot,
  faStar,
  faStethoscope,
} from "@fortawesome/free-solid-svg-icons";
import { api, errorMessage } from "./api";
import Avatar from "./Avatar";
import { Loading, Notice } from "./PageState";
import { Doctor } from "./types";
import { useAuth } from "./useAuth";
import { useLoad } from "./useLoad";

// The same working hours are used for every doctor.
const DAYS = [
  {
    label: "Today",
    slots: [
      { startHour: 10, time: "10:00 AM - 12:00 PM" },
      { startHour: 16, time: "04:00 PM - 06:00 PM" },
    ],
  },
  {
    label: "Tomorrow",
    slots: [
      { startHour: 11, time: "11:00 AM - 01:00 PM" },
      { startHour: 17, time: "05:00 PM - 07:00 PM" },
    ],
  },
  {
    label: "Day after tomorrow",
    slots: [
      { startHour: 12, time: "12:00 PM - 02:00 PM" },
      { startHour: 18, time: "06:00 PM - 08:00 PM" },
    ],
  },
];

const formatDate = (daysFromToday: number): string => {
  const date = new Date();
  date.setDate(date.getDate() + daysFromToday);
  return date.toLocaleDateString("en-US", {
    weekday: "long",
    day: "numeric",
    month: "long",
    year: "numeric",
  });
};

const DoctorDetails: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const { data: doctor, setData, error } = useLoad<Doctor>(`/doctor/${id}`);
  const { user } = useAuth();

  if (error) {
    return (
      <section className="page">
        <Notice kind="error" text={error} />
      </section>
    );
  }
  if (!doctor) return <Loading />;

  const info = doctor.doctor_information;
  const name = `${doctor.first_name} ${doctor.last_name}`;

  return (
    <section className="page details">
      <div className="panel">
        <div className="doctor-head">
          <Avatar name={name} url={doctor.image_url} />
          <div>
            <h1>{name}</h1>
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
        <p>
          <FontAwesomeIcon icon={faClock} /> About {info.waiting_time} minutes
          waiting time
        </p>
        <p className="price">{info.price} EGP</p>
      </div>
      {user?.role === "patient" ? (
        <>
          <Booking doctorId={doctor.id} />
          <ReviewForm
            doctorId={doctor.id}
            onPosted={() =>
              api<Doctor>(`/doctor/${doctor.id}`)
                .then(setData)
                .catch(() => undefined)
            }
          />
        </>
      ) : (
        <div className="panel">
          <h2>Book an appointment</h2>
          <p>
            <Link to="/login">Log in</Link> with a patient account to book or
            leave a review.
          </p>
        </div>
      )}
    </section>
  );
};

const Booking: React.FC<{ doctorId: string }> = ({ doctorId }) => {
  const [notice, setNotice] = useState({ error: "", success: "" });
  const [busy, setBusy] = useState(false);

  const book = async (date: string) => {
    setBusy(true);
    try {
      await api("/appointment/", "POST", { doctor_id: doctorId, date });
      setNotice({ error: "", success: `Booked for ${date}.` });
    } catch (reason) {
      setNotice({ error: errorMessage(reason), success: "" });
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel">
      <h2>Book an appointment</h2>
      <Notice kind="success" text={notice.success} />
      <Notice kind="error" text={notice.error} />
      <div className="days">
        {DAYS.map((day, index) => {
          const date = formatDate(index);
          const passed = (startHour: number) =>
            index === 0 && new Date().getHours() >= startHour;
          return (
            <div key={day.label}>
              <h3>{day.label}</h3>
              <p>{date}</p>
              {day.slots.map(({ startHour, time }) => (
                <button
                  key={time}
                  type="button"
                  className="slot"
                  disabled={busy || passed(startHour)}
                  onClick={() => book(`${date}, ${time}`)}
                >
                  {time}
                </button>
              ))}
            </div>
          );
        })}
      </div>
    </div>
  );
};

const ReviewForm: React.FC<{ doctorId: string; onPosted: () => void }> = ({
  doctorId,
  onPosted,
}) => {
  const [rating, setRating] = useState(0);
  const [comment, setComment] = useState("");
  const [notice, setNotice] = useState({ error: "", success: "" });

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    try {
      await api("/review/setReview", "POST", {
        doctor_id: doctorId,
        rating,
        comment,
        angry: rating < 3,
      });
      setNotice({ error: "", success: "Thank you for your review." });
      setRating(0);
      setComment("");
      onPosted();
    } catch (reason) {
      setNotice({ error: errorMessage(reason), success: "" });
    }
  };

  return (
    <form className="panel form" onSubmit={handleSubmit}>
      <h2>Leave a review</h2>
      <div className="stars" role="radiogroup" aria-label="Rating">
        {[1, 2, 3, 4, 5].map((star) => (
          <button
            key={star}
            type="button"
            role="radio"
            aria-checked={star === rating}
            aria-label={`${star} out of 5`}
            className={star <= rating ? "active" : ""}
            onClick={() => setRating(star)}
          >
            <FontAwesomeIcon icon={faStar} />
          </button>
        ))}
      </div>
      <label>
        Comment (optional)
        <textarea
          rows={3}
          value={comment}
          onChange={(event) => setComment(event.target.value)}
        />
      </label>
      <Notice kind="success" text={notice.success} />
      <Notice kind="error" text={notice.error} />
      <button type="submit" className="button" disabled={rating === 0}>
        Post review
      </button>
    </form>
  );
};

export default DoctorDetails;
