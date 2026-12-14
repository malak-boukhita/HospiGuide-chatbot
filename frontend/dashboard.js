const api = "http://127.0.0.1:8000/api";
const statusEl = document.getElementById("status");

async function ouvrirTableau() {
  try {
    const reponse = await fetch(`${api}/me`, { credentials: "include" });
    if (reponse.status === 401 || reponse.status === 403) {
      window.location.replace("index.html");
      return;
    }
    if (!reponse.ok) throw new Error();

    const user = await reponse.json();
    document.getElementById("user-name").textContent = user.full_name || user.email;
    document.getElementById("user-email").textContent = user.email;
    document.getElementById("user-role").textContent = `Rôle : ${user.role}`;
    if (statusEl) statusEl.hidden = true;
    document.getElementById("dashboard").hidden = false;

    const resStats = await fetch(`${api}/stats`, { credentials: "include" });
    if (resStats.ok) {
      const stats = await resStats.json();
      let total = 0, repondu = 0, absente = 0, precision = 0, medical = 0;

      stats.forEach((s) => {
        const nb = Number(s.nombre) || 0;
        total += nb;
        if (s.resultat === "repondu") repondu += nb;
        else if (s.resultat === "information_absente") absente += nb;
        else if (s.resultat === "precision") precision += nb;
        else if (s.resultat === "hors_perimetre") medical += nb;
      });

      document.getElementById("total-questions").textContent = total;
      document.getElementById("total-reponses").textContent = repondu;
      document.getElementById("total-absentes").textContent = absente;
      document.getElementById("total-precisions").textContent = precision;
      document.getElementById("total-medical").textContent = medical;

      const tbody = document.getElementById("stats-body");
      tbody.innerHTML = stats.length
        ? stats.map((s) => `<tr><td>${s.theme}</td><td>${s.resultat}</td><td><strong>${s.nombre}</strong></td></tr>`).join("")
        : "<tr><td colspan='3'>Aucune question enregistrée pour le moment.</td></tr>";
      document.getElementById("stats-card").hidden = false;
    }
  } catch {
    if (statusEl) statusEl.textContent = "Impossible de charger le tableau de bord.";
  }
}

const logoutBtn = document.getElementById("btn-logout");
if (logoutBtn) {
  logoutBtn.addEventListener("click", async () => {
    try {
      const reponse = await fetch(`${api}/logout`, { method: "POST", credentials: "include" });
      if (!reponse.ok) throw new Error();
      window.location.replace("index.html");
    } catch {
      if (statusEl) statusEl.textContent = "Déconnexion impossible. Réessaie.";
    }
  });
}

ouvrirTableau();