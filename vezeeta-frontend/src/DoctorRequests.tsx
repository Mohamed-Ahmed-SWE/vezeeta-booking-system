import React from "react";
import { api, errorMessage } from "./api";
import { Empty, Loading, Notice } from "./PageState";
import { RoleRequest } from "./types";
import { useLoad } from "./useLoad";

const DoctorRequests: React.FC = () => {
  const { data, setData, error, setError } = useLoad<RoleRequest[]>("/request");

  const answer = async (id: string, decision: "approve" | "deny") => {
    try {
      await api(`/request/${decision}/${id}`, "PUT");
      setData((items) => items!.filter((item) => item.id !== id));
    } catch (reason) {
      setError(errorMessage(reason));
    }
  };

  return (
    <section className="page">
      <h1>Doctor requests</h1>
      <Notice kind="error" text={error} />
      {!data && !error && <Loading />}
      {data?.length === 0 && <Empty text="No requests are waiting." />}
      {data && data.length > 0 && (
        <div className="panel table-wrap">
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Sent</th>
                <th>Specialty</th>
                <th>Price</th>
                <th>Experience</th>
                <th>Area</th>
                <th>Message</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {data.map((item) => (
                <tr key={item.id}>
                  <td>{item.requester_name}</td>
                  <td>{new Date(item.request_date).toLocaleDateString("en-GB")}</td>
                  <td>{item.doctor_data.specialty}</td>
                  <td>{item.doctor_data.price} EGP</td>
                  <td>{item.doctor_data.experience} years</td>
                  <td>{item.doctor_data.location}</td>
                  <td>{item.request_message}</td>
                  <td className="actions">
                    <button type="button" className="button small" onClick={() => answer(item.id, "approve")}>
                      Approve
                    </button>
                    <button type="button" className="button small danger" onClick={() => answer(item.id, "deny")}>
                      Deny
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

export default DoctorRequests;
