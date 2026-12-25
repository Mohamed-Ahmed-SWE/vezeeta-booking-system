import React from "react";
import { Navigate } from "react-router-dom";
import { Loading } from "./PageState";
import { User } from "./types";
import { useAuth } from "./useAuth";

interface Props {
  roles: User["role"][];
}

/** Hides a page from other roles. The server checks the role again. */
const RequireRole: React.FC<React.PropsWithChildren<Props>> = ({
  roles,
  children,
}) => {
  const { user, ready } = useAuth();
  if (!ready) return <Loading />;
  if (!user) return <Navigate to="/login" replace />;
  if (!roles.includes(user.role)) return <Navigate to="/" replace />;
  return children;
};

export default RequireRole;
