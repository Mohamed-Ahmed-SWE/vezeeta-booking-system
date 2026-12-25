export interface User {
  id: string;
  token: string;
  email: string;
  role: "patient" | "doctor" | "admin";
  first_name: string;
  last_name: string;
  phone_number: string;
  image_url: string | null;
}

export interface DoctorInfo {
  specialty: string;
  experience: number;
  price: number;
  rating: number;
  location: string;
  waiting_time: number;
}

export interface Doctor {
  id: string;
  first_name: string;
  last_name: string;
  gender: string;
  image_url: string | null;
  doctor_information: DoctorInfo;
}

export interface Appointment {
  id: string;
  patient_name: string;
  doctor_name?: string;
  date: string;
  status: "pending" | "accepted";
}

export interface RoleRequest {
  id: string;
  requester_name: string;
  request_date: string;
  request_message: string;
  doctor_data: Omit<DoctorInfo, "rating">;
}
