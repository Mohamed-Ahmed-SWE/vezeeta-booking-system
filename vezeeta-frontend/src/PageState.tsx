import React from "react";

export const Loading: React.FC = () => (
  <div className="page-state" role="status">
    <span className="spinner" aria-hidden="true" />
    Loading...
  </div>
);

export const Notice: React.FC<{ kind: "error" | "success"; text: string }> = ({
  kind,
  text,
}) =>
  text ? (
    <p className={`notice ${kind}`} role={kind === "error" ? "alert" : "status"}>
      {text}
    </p>
  ) : null;

export const Empty: React.FC<{ text: string }> = ({ text }) => (
  <div className="page-state">{text}</div>
);
