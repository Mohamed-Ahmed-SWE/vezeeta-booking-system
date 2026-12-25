import React from "react";

const QUESTIONS = [
  [
    "How do I book an appointment?",
    "Log in as a patient, open a doctor's page and choose one of the free times.",
  ],
  [
    "Can I cancel an appointment?",
    "Yes. Open My appointments and press Cancel. The time becomes free again.",
  ],
  [
    "How do I know the doctor accepted?",
    "The status in My appointments changes from pending to accepted.",
  ],
  [
    "Can I review a doctor?",
    "Yes. Each patient can leave one review for each doctor.",
  ],
  [
    "How do I join as a doctor?",
    "Create an account, open Are you a doctor? and send your details. An admin reviews the request.",
  ],
];

const FAQ: React.FC = () => (
  <section className="page narrow">
    <h1>Frequently asked questions</h1>
    {QUESTIONS.map(([question, answer]) => (
      <details key={question} className="panel">
        <summary>{question}</summary>
        <p>{answer}</p>
      </details>
    ))}
  </section>
);

export default FAQ;
