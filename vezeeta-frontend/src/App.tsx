import React from "react";
import { BrowserRouter as Router, Route, Routes } from "react-router-dom";
import About from "./About";
import AppointmentTable from "./AppointmentTable";
import AuthProvider from "./AuthProvider";
import DoctorDetails from "./DoctorDetails";
import DoctorRegister from "./DoctorRegister";
import DoctorRequests from "./DoctorRequests";
import Doctors from "./Doctors";
import FAQ from "./FAQ";
import Footer from "./Footer";
import Header from "./Header";
import Home from "./Home";
import Login from "./Login";
import NotFound from "./NotFound";
import PatientAppointments from "./PatientAppointments";
import Profile from "./Profile";
import Register from "./Register";
import RequireRole from "./RequireRole";

const App: React.FC = () => (
  <Router>
    <AuthProvider>
      <Header />
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/doctors" element={<Doctors />} />
          <Route path="/doctor/:id" element={<DoctorDetails />} />
          <Route path="/about" element={<About />} />
          <Route path="/faq" element={<FAQ />} />
          <Route
            path="/profile"
            element={
              <RequireRole roles={["patient", "doctor", "admin"]}>
                <Profile />
              </RequireRole>
            }
          />
          <Route
            path="/doctor-register"
            element={
              <RequireRole roles={["patient"]}>
                <DoctorRegister />
              </RequireRole>
            }
          />
          <Route
            path="/appointments/patient"
            element={
              <RequireRole roles={["patient"]}>
                <PatientAppointments />
              </RequireRole>
            }
          />
          <Route
            path="/appointments"
            element={
              <RequireRole roles={["doctor"]}>
                <AppointmentTable />
              </RequireRole>
            }
          />
          <Route
            path="/requests"
            element={
              <RequireRole roles={["admin"]}>
                <DoctorRequests />
              </RequireRole>
            }
          />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
      <Footer />
    </AuthProvider>
  </Router>
);

export default App;
