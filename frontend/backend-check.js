async function checkBackend() {
  const statusElement = document.getElementById("server-status");

  if (!statusElement) {
    return;
  }

  try {
    const response = await fetch(
      "http://127.0.0.1:8000/api/health"
    );

    if (!response.ok) {
      throw new Error("Le serveur a renvoyé une erreur.");
    }

    const data = await response.json();

    if (data.status !== "ok") {
      throw new Error("Réponse inattendue du serveur.");
    }

    statusElement.textContent = "Connexion au serveur établie.";
    statusElement.style.color = "#166534";
  } catch (error) {
    statusElement.textContent =
      "Serveur inaccessible. Vérifiez que FastAPI est démarré.";

    statusElement.style.color = "#b91c1c";
  }
}

checkBackend();