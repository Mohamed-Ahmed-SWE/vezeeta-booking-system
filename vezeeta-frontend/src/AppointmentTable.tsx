import React from "react";
import { api, errorMessage } from "./api";
import { Empty, Loading, Notice } from "./PageState";
import { Appointment } from "./types";
import { useLoad } from "./useLoad";

const AppointmentTable: React.FC = () => {
  const { data, setData, error, setError } =
    useLoad<Appointment[]>("/appointment/");

  const accept = async (id: string) => {
    try {
      await api(`/appointment/${id}`, "PUT", { status: "accepted" });
      setData((items) =>
        items!.map((item) =>
          item.id === id ? { ...item, status: "accepted" } : item
        )
      );
    } catch (reason) {
      setError(errorMessage(reason));
    }
  };

  const remove = async (id: string) => {
    if (!window.confirm("Delete this appointment?")) return;
    try {
      await api(`/appointment/${id}`, "DELETE");
      setData((items) => items!.filter((item) => item.id !== id));
    } catch (reason) {
      setError(errorMessage(reason));
    }
  };

  return (
    <section className="page">
      <h1>Appointments</h1>
      <Notice kind="error" text={error} />
      {!data && !error && <Loading />}
      {data?.length === 0 && <Empty text="No appointments yet." />}
      {data && data.length > 0 && (
        <div className="panel table-wrap">
          <table>
            <thead>
              <tr>
                <th>Patient</th>
                <th>Date</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {data.map((item) => (
                <tr key={item.id}>
                  <td>{item.patient_name}</td>
                  <td>{item.date}</td>
                  <td>
                    <span className={`status ${item.status}`}>{item.status}</span>
                  </td>
                  <td className="actions">
                    {item.status === "pending" && (
                      <button type="button" className="button small" onClick={() => accept(item.id)}>
                        Accept
                      </button>
                    )}
                    <button type="button" className="button small danger" onClick={() => remove(item.id)}>
                      Delete
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
};

export default AppointmentTable;
