import { useEffect, useState } from "react";
import { api, errorMessage } from "./api";

/** Loads data when the page opens and keeps its loading and error states. */
export const useLoad = <T,>(path: string) => {
  const [data, setData] = useState<T | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    setData(null);
    setError("");
    api<T>(path)
      .then((result) => active && setData(result))
      .catch((reason) => active && setError(errorMessage(reason)));
    return () => {
      active = false;
    };
  }, [path]);

  return { data, setData, error, setError };
};
