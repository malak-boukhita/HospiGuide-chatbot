const API_LOGIN_URL = "http://127.0.0.1:8000/api/login";

document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("form");
  const messageBox = document.getElementById("login-message") || document.getElementById("message") || document.querySelector(".error-message");
  if (!form) return;

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const emailInput = document.getElementById("email") || form.querySelector('input[type="email"]');
    const passwordInput = document.getElementById("password") || form.querySelector('input[type="password"]');
    const email = emailInput ? emailInput.value.trim() : "";
    const password = passwordInput ? passwordInput.value : "";

    try {
      const response = await fetch(API_LOGIN_URL, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json().catch(() => ({}));

      if (response.ok) {
        window.location.href = "dashboard.html";
      } else if (messageBox) {
        messageBox.textContent = data.detail || "Email ou mot de passe incorrect.";
        messageBox.style.color = "#b91c1c";
      }
    } catch {
      if (messageBox) {
        messageBox.textContent = "Serveur inaccessible. Vérifiez que FastAPI est démarré.";
        messageBox.style.color = "#b91c1c";
      }
    }
  });
});