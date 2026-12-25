import React from "react";
import Avatar from "./Avatar";
import { useAuth } from "./useAuth";

const Profile: React.FC = () => {
  const { user } = useAuth();
  if (!user) return null;
  const name = `${user.first_name} ${user.last_name}`;

  return (
    <section className="page narrow">
      <div className="panel profile">
        <Avatar name={name} url={user.image_url} />
        <h1>{name}</h1>
        <span className="status">{user.role}</span>
        <dl>
          <dt>Email</dt>
          <dd>{user.email}</dd>
          <dt>Phone</dt>
          <dd>{user.phone_number}</dd>
        </dl>
      </div>
    </section>
  );
};

export default Profile;
