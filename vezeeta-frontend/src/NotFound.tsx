import React from "react";
import { Link } from "react-router-dom";

const NotFound: React.FC = () => (
  <div className="page-state">
    <h1>Page not found</h1>
    <Link to="/" className="button">
      Back to home
    </Link>
  </div>
);

export default NotFound;
