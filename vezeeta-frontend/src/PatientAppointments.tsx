import React from "react";
import { Link } from "react-router-dom";
import { api, errorMessage } from "./api";
import { Loading, Notice } from "./PageState";
import { Appointment } from "./types";
import { useLoad } from "./useLoad";

const PatientAppointments: React.FC = () => {
  const { data, setData, error, setError } = useLoad<Appointment[]>(
    "/appointment/by-patient"
  );

  const cancel = async (id: string) => {
    if (!window.confirm("Cancel this appointment?")) return;
    try {
      await api(`/appointment/${id}`, "DELETE");
      setData((items) => items!.filter((item) => item.id !== id));
    } catch (reason) {
      setError(errorMessage(reason));
    }
  };

  return (
    <section className="page">
      <h1>My appointments</h1>
      <Notice kind="error" text={error} />
      {!data && !error && <Loading />}
      {data?.length === 0 && (
        <div className="page-state">
          <p>You have no appointments yet.</p>
          <Link to="/doctors" className="button">
            Browse doctors
          </Link>
        </div>
      )}
      {data && data.length > 0 && (
        <div className="panel table-wrap">
          <table>
            <thead>
              <tr>
                <th>Doctor</th>
                <th>Date</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {data.map((item) => (
                <tr key={item.id}>
                  <td>{item.doctor_name}</td>
                  <td>{item.date}</td>
                  <td>
                    <span className={`status ${item.status}`}>{item.status}</span>
                  </td>
                  <td>
                    <button type="button" className="button small danger" onClick={() => cancel(item.id)}>
                      Cancel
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

export default PatientAppointments;
