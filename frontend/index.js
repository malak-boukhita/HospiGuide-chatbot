const password = document.getElementById("password");
const toggle = document.getElementById("toggle-password");
const eyeIcon = document.getElementById("eye-icon");

if (toggle && password && eyeIcon) {
  toggle.addEventListener("click", () => {
    const visible = password.type === "text";
    password.type = visible ? "password" : "text";
    eyeIcon.classList.toggle("fa-eye", visible);
    eyeIcon.classList.toggle("fa-eye-slash", !visible);
    toggle.setAttribute("aria-pressed", String(!visible));
    toggle.setAttribute("aria-label", visible ? "Afficher le mot de passe" : "Masquer le mot de passe");
  });
}