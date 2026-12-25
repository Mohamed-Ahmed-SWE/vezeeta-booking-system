const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";
const TOKEN_KEY = "token";

export const getToken = () => localStorage.getItem(TOKEN_KEY);
export const saveToken = (token: string) =>
  localStorage.setItem(TOKEN_KEY, token);
export const clearToken = () => localStorage.removeItem(TOKEN_KEY);

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number
  ) {
    super(message);
  }
}

/** FastAPI sends a text for normal errors and a list for invalid fields. */
const readError = async (response: Response): Promise<string> => {
  const data = await response.json().catch(() => null);
  if (typeof data?.detail === "string") return data.detail;
  if (Array.isArray(data?.detail)) {
    return data.detail
      .map((item: { loc: string[]; msg: string }) => {
        const field = String(item.loc[item.loc.length - 1]).replace(/_/g, " ");
        return `${field}: ${item.msg.replace("Value error, ", "")}`;
      })
      .join(". ");
  }
  return "Something went wrong. Please try again.";
};

export const api = async <T>(
  path: string,
  method = "GET",
  body?: unknown
): Promise<T> => {
  const token = getToken();
  let response: Response;
  try {
    response = await fetch(`${API_URL}${path}`, {
      method,
      headers: {
        ...(body !== undefined && { "Content-Type": "application/json" }),
        ...(token && { Authorization: `Bearer ${token}` }),
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new ApiError("Cannot reach the server. Please try again later.", 0);
  }
  if (!response.ok) throw new ApiError(await readError(response), response.status);
  return response.json();
};

export const errorMessage = (error: unknown) =>
  error instanceof Error ? error.message : "Something went wrong.";
