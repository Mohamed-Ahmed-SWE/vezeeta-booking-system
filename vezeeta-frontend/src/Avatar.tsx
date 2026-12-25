import React, { useState } from "react";

/** Shows the picture, or the initials when it is missing or broken. */
const Avatar: React.FC<{ name: string; url: string | null }> = ({
  name,
  url,
}) => {
  const [failed, setFailed] = useState(false);
  if (url && !failed) {
    return (
      <img
        className="avatar"
        src={url}
        alt={name}
        loading="lazy"
        onError={() => setFailed(true)}
      />
    );
  }
  const initials = name.replace("Dr. ", "").split(" ").map((part) => part[0]);
  return (
    <span className="avatar" aria-hidden="true">
      {initials.slice(0, 2).join("").toUpperCase()}
    </span>
  );
};

export default Avatar;
