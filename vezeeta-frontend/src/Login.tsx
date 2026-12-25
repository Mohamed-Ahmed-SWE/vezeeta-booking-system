import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { api, errorMessage } from "./api";
import { Notice } from "./PageState";
import { User } from "./types";
import { useAuth } from "./useAuth";

const Login: React.FC = () => {
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const { signIn } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const form = Object.fromEntries(new FormData(event.currentTarget));
    setBusy(true);
    setError("");
    try {
      signIn(await api<User>("/user/login", "POST", form));
      navigate("/");
    } catch (reason) {
      setError(errorMessage(reason));
      setBusy(false);
    }
  };

  return (
    <section className="page narrow">
      <form className="panel form" onSubmit={handleSubmit}>
        <h1>Log in</h1>
        <label>
          Email
          <input type="email" name="email" autoComplete="email" required />
        </label>
        <label>
          Password
          <input
            type="password"
            name="password"
            autoComplete="current-password"
            required
          />
        </label>
        <Notice kind="error" text={error} />
        <button type="submit" className="button" disabled={busy}>
          {busy ? "Logging in..." : "Log in"}
        </button>
        <p>
          No account yet? <Link to="/register">Sign up</Link>
        </p>
      </form>
    </section>
  );
};

export default Login;
