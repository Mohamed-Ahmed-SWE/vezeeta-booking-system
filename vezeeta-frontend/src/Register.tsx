import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { api, errorMessage } from "./api";
import { Notice } from "./PageState";
import { User } from "./types";
import { useAuth } from "./useAuth";

const Register: React.FC = () => {
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const { signIn } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const { confirm_password, ...form } = Object.fromEntries(
      new FormData(event.currentTarget)
    );
    if (form.password !== confirm_password) {
      setError("Passwords do not match.");
      return;
    }
    setBusy(true);
    setError("");
    try {
      signIn(
        await api<User>("/user/register", "POST", {
          ...form,
          image_url: form.image_url || null,
          medical_history: form.medical_history || null,
        })
      );
      navigate("/");
    } catch (reason) {
      setError(errorMessage(reason));
      setBusy(false);
    }
  };

  return (
    <section className="page narrow">
      <form className="panel form" onSubmit={handleSubmit}>
        <h1>Create an account</h1>
        <div className="two-columns">
          <label>
            First name
            <input name="first_name" autoComplete="given-name" maxLength={50} required />
          </label>
          <label>
            Last name
            <input name="last_name" autoComplete="family-name" maxLength={50} required />
          </label>
        </div>
        <label>
          Gender
          <select name="gender" defaultValue="" required>
            <option value="" disabled>
              Select
            </option>
            <option value="male">Male</option>
            <option value="female">Female</option>
          </select>
        </label>
        <label>
          Email
          <input type="email" name="email" autoComplete="email" required />
        </label>
        <label>
          Egyptian phone number
          <input
            type="tel"
            name="phone_number"
            autoComplete="tel"
            placeholder="01012345678"
            maxLength={15}
            required
          />
        </label>
        <label>
          Picture link (optional)
          <input type="url" name="image_url" />
        </label>
        <label>
          Medical history (optional)
          <textarea name="medical_history" rows={3} />
        </label>
        <div className="two-columns">
          <label>
            Password
            <input
              type="password"
              name="password"
              autoComplete="new-password"
              minLength={8}
              maxLength={72}
              required
            />
          </label>
          <label>
            Confirm password
            <input
              type="password"
              name="confirm_password"
              autoComplete="new-password"
              required
            />
          </label>
        </div>
        <Notice kind="error" text={error} />
        <button type="submit" className="button" disabled={busy}>
          {busy ? "Creating account..." : "Sign up"}
        </button>
        <p>
          Already registered? <Link to="/login">Log in</Link>
        </p>
      </form>
    </section>
  );
};

export default Register;
