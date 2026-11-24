const form = document.getElementById("login-form");
const password = document.getElementById("password");
const toggle = document.getElementById("toggle-password");
const eyeIcon = document.getElementById("eye-icon");
const message = document.getElementById("message");

toggle.addEventListener("click", () => {
  const visible = password.type === "text";
  password.type = visible ? "password" : "text";

  eyeIcon.classList.toggle("fa-eye", visible);
  eyeIcon.classList.toggle("fa-eye-slash", !visible);

  toggle.setAttribute("aria-pressed", String(!visible));
  toggle.setAttribute(
    "aria-label",
    visible ? "Afficher le mot de passe" : "Masquer le mot de passe"
  );
});

form.addEventListener("submit", (event) => {
  event.preventDefault();

  message.textContent =
    "L’interface est prête. La connexion au serveur sera ajoutée à l’étape suivante.";
});