import { createContext, useContext } from "react";
import { User } from "./types";

interface Auth {
  user: User | null;
  ready: boolean;
  signIn: (user: User) => void;
  signOut: () => Promise<void>;
}

export const AuthContext = createContext<Auth | null>(null);

export const useAuth = () => {
  const auth = useContext(AuthContext);
  if (!auth) throw new Error("useAuth must be used inside AuthProvider");
  return auth;
};
