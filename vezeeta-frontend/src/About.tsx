import React from "react";

const About: React.FC = () => (
  <section className="page split">
    <img src="/images/About-Image-1.jpg" alt="Doctor in a clinic" />
    <div>
      <h1>About this project</h1>
      <p>
        This is a student project that rebuilds the main idea of a medical
        booking service: patients find doctors and book visits, doctors manage
        their appointments, and an admin approves new doctors.
      </p>
      <p>
        It is inspired by Vezeeta and is not connected to the real company. The
        doctors, prices and reviews are sample data.
      </p>
    </div>
  </section>
);

export default About;
