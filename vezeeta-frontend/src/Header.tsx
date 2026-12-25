import React, { useState } from "react";
import { Link, NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "./useAuth";

const ROLE_LINKS = {
  patient: [
    ["/appointments/patient", "My appointments"],
    ["/doctor-register", "Are you a doctor?"],
  ],
  doctor: [["/appointments", "Appointments"]],
  admin: [["/requests", "Doctor requests"]],
};

const Header: React.FC = () => {
  const { user, ready, signOut } = useAuth();
  const [open, setOpen] = useState(false);
  const navigate = useNavigate();

  const handleSignOut = async () => {
    await signOut();
    navigate("/login");
  };

  const links = [
    ["/doctors", "Doctors"],
    ...(user ? ROLE_LINKS[user.role] : []),
  ];

  return (
    <header className="site-header">
      <div className="page">
        <Link to="/" className="brand">
          Vezeeta<span>Booking</span>
        </Link>
        <button
          type="button"
          className="menu-button"
          aria-expanded={open}
          aria-controls="site-menu"
          onClick={() => setOpen(!open)}
        >
          Menu
        </button>
        <nav
          id="site-menu"
          aria-label="Main"
          className={open ? "open" : ""}
          onClick={() => setOpen(false)}
        >
          {links.map(([to, label]) => (
            <NavLink key={to} to={to} end>
              {label}
            </NavLink>
          ))}
          {ready && !user && (
            <>
              <NavLink to="/login">Log in</NavLink>
              <Link to="/register" className="button small">
                Sign up
              </Link>
            </>
          )}
          {user && (
            <>
              <NavLink to="/profile">{user.first_name}</NavLink>
              <button
                type="button"
                className="button small light"
                onClick={handleSignOut}
              >
                Log out
              </button>
            </>
          )}
        </nav>
      </div>
    </header>
  );
};

export default Header;
