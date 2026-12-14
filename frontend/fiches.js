const API_BASE = "http://127.0.0.1:8000/api";
let cacheFiches = [];

function afficherMessage(texte, erreur = false) {
  const box = document.getElementById("message-statut");
  if (!box) return;
  box.textContent = texte;
  box.style.color = erreur ? "#b91c1c" : "#15803d";
}

function afficherFichesFiltrees() {
  const liste = document.getElementById("liste-fiches");
  if (!liste) return;

  const terme = (document.getElementById("recherche")?.value || "").trim().toLowerCase();
  const statutFiltre = document.getElementById("filtre-statut")?.value || "";

  const filtrees = cacheFiches.filter((f) => {
    const matchStatut = !statutFiltre || f.statut === statutFiltre;
    const texte = `${f.titre} ${f.service_concerne} ${f.contenu} ${f.service_source}`.toLowerCase();
    const matchTexte = !terme || texte.includes(terme);
    return matchStatut && matchTexte;
  });

  liste.innerHTML = "";
  if (!filtrees.length) {
    liste.innerHTML = "<p class='source'>Aucune fiche ne correspond à votre recherche.</p>";
    return;
  }

  filtrees.forEach((f) => {
    const div = document.createElement("div");
    div.className = "card";

    const btnPublier = f.statut !== "publie" ? `<button type="button" class="success" onclick="publierFiche(${f.id})">Publier</button>` : "";
    const btnArchiver = f.statut !== "archive" ? `<button type="button" class="warn" onclick="archiverFiche(${f.id})">Archiver</button>` : "";
    const btnDupliquer = f.statut === "publie" ? `<button type="button" class="secondary" onclick="preparerRemplacement(${f.id})">Remplacer (nouveau brouillon)</button>` : "";

    div.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
        <div>
          <strong>${f.titre}</strong> — <span>${f.service_concerne}</span>
          <span class="badge ${f.statut}">${f.statut}</span>
        </div>
        <div class="actions" style="margin-top:0;">${btnPublier}${btnDupliquer}${btnArchiver}</div>
      </div>
      <p class="contenu-fiche">${f.contenu}</p>
      <p class="source">Catégorie : ${f.categorie} | Source : ${f.service_source}${f.date_validation ? ` | Validé le : ${f.date_validation}` : ""}</p>
    `;
    liste.appendChild(div);
  });
}

async function chargerFiches() {
  const res = await fetch(`${API_BASE}/fiches`, { credentials: "include" });
  if (res.status === 401 || res.status === 403) {
    window.location.replace("index.html");
    return;
  }
  if (!res.ok) {
    afficherMessage("Erreur lors du chargement des fiches.", true);
    return;
  }

  cacheFiches = await res.json();
  const espace = document.getElementById("espace-fiches");
  if (espace) espace.hidden = false;
  afficherFichesFiltrees();
}

function reinitialiserFormulaire() {
  document.getElementById("form-fiche").reset();
  document.getElementById("fiche-id").value = "";
  document.getElementById("form-titre").textContent = "Nouvelle fiche";
}

function preparerRemplacement(id) {
  const f = cacheFiches.find((item) => item.id === id);
  if (!f) return;
  document.getElementById("fiche-id").value = f.id;
  document.getElementById("categorie").value = f.categorie;
  document.getElementById("titre").value = f.titre;
  document.getElementById("service_concerne").value = f.service_concerne;
  document.getElementById("service_source").value = f.service_source;
  document.getElementById("contenu").value = f.contenu;
  document.getElementById("form-titre").textContent = `Nouveau brouillon pour remplacer la fiche #${f.id}`;
  document.getElementById("form-fiche").scrollIntoView({ behavior: "smooth" });
}

async function enregistrerBrouillon(event) {
  event.preventDefault();
  const btn = document.getElementById("btn-enregistrer");
  btn.disabled = true;

  const payload = {
    categorie: document.getElementById("categorie").value,
    titre: document.getElementById("titre").value.trim(),
    service_concerne: document.getElementById("service_concerne").value.trim(),
    service_source: document.getElementById("service_source").value.trim(),
    contenu: document.getElementById("contenu").value.trim(),
  };

  try {
    const res = await fetch(`${API_BASE}/fiches`, {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (res.ok) {
      afficherMessage("Brouillon enregistré avec succès.");
      reinitialiserFormulaire();
      await chargerFiches();
    } else {
      const err = await res.json().catch(() => ({}));
      afficherMessage(err.detail || "Erreur lors de l'enregistrement du brouillon.", true);
    }
  } catch {
    afficherMessage("Serveur inaccessible.", true);
  } finally {
    btn.disabled = false;
  }
}

async function publierFiche(id) {
  const res = await fetch(`${API_BASE}/fiches/${id}/publier`, { method: "POST", credentials: "include" });
  if (res.ok) {
    afficherMessage("Fiche publiée avec succès.");
    await chargerFiches();
  } else {
    const err = await res.json().catch(() => ({}));
    afficherMessage(err.detail || "Impossible de publier cette fiche.", true);
  }
}

async function archiverFiche(id) {
  const res = await fetch(`${API_BASE}/fiches/${id}/archiver`, { method: "POST", credentials: "include" });
  if (res.ok) {
    afficherMessage("Fiche archivée.");
    await chargerFiches();
  } else {
    const err = await res.json().catch(() => ({}));
    afficherMessage(err.detail || "Erreur lors de l'archivage.", true);
  }
}

document.addEventListener("DOMContentLoaded", async () => {
  const resMe = await fetch(`${API_BASE}/me`, { credentials: "include" }).catch(() => null);
  if (!resMe || !resMe.ok) {
    window.location.replace("index.html");
    return;
  }

  afficherMessage("Session active.");
  document.getElementById("btn-annuler").addEventListener("click", reinitialiserFormulaire);
  document.getElementById("form-fiche").addEventListener("submit", enregistrerBrouillon);
  document.getElementById("recherche").addEventListener("input", afficherFichesFiltrees);
  document.getElementById("filtre-statut").addEventListener("change", afficherFichesFiltrees);
  await chargerFiches();
});