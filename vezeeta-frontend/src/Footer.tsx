import React from "react";
import { Link } from "react-router-dom";

const Footer: React.FC = () => (
  <footer className="site-footer">
    <div className="page">
      <p>
        A student project inspired by Vezeeta. It is not connected to the real
        company.
      </p>
      <nav aria-label="Footer">
        <Link to="/about">About</Link>
        <Link to="/faq">FAQ</Link>
      </nav>
    </div>
  </footer>
);

export default Footer;
