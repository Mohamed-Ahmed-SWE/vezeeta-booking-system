import React, { useEffect, useState } from "react";
import { api, ApiError, clearToken, getToken, saveToken } from "./api";
import { User } from "./types";
import { AuthContext } from "./useAuth";

const AuthProvider: React.FC<React.PropsWithChildren> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [ready, setReady] = useState(!getToken());

  useEffect(() => {
    if (!getToken()) return;
    api<User>("/user/")
      .then(setUser)
      .catch((error) => {
        if (error instanceof ApiError && error.status === 401) clearToken();
      })
      .finally(() => setReady(true));
  }, []);

  const signIn = (account: User) => {
    saveToken(account.token);
    setUser(account);
  };

  const signOut = async () => {
    // The server blocks the token. Sign out here even if that fails.
    await api("/user/logout", "POST").catch(() => undefined);
    clearToken();
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, ready, signIn, signOut }}>
      {children}
    </AuthContext.Provider>
  );
};

export default AuthProvider;
