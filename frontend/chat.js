const API_CHAT_URL = "http://127.0.0.1:8000/api/chat";
const conversation = document.getElementById("conversation");
const chatForm = document.getElementById("chat-form");
const questionInput = document.getElementById("question-input");
const sendBtn = document.getElementById("send-btn");

function ajouterBulle(texte, type) {
  const bulle = document.createElement("div");
  bulle.className = `message ${type}`;
  const paragraphe = document.createElement("div");
  paragraphe.textContent = texte;
  bulle.appendChild(paragraphe);
  conversation.appendChild(bulle);
  conversation.scrollTop = conversation.scrollHeight;
  return bulle;
}

chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = questionInput.value.trim();
  if (!question) return;

  ajouterBulle(question, "visiteur");
  questionInput.value = "";
  questionInput.disabled = true;
  sendBtn.disabled = true;

  const bulleChargement = ajouterBulle("Recherche en cours…", "assistant");

  try {
    const reponseHttp = await fetch(API_CHAT_URL, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question }) });
    const data = await reponseHttp.json().catch(() => ({}));
    bulleChargement.remove();

    if (!reponseHttp.ok) {
      ajouterBulle(data.detail || "Le service rencontre une erreur temporaire. Vous pouvez reformuler ou réessayer.", "erreur");
      return;
    }

    ajouterBulle(data.reponse, "assistant");
  } catch {
    bulleChargement.remove();
    ajouterBulle("Impossible de joindre le serveur HospiGuide. Vérifiez votre connexion puis réessayez.", "erreur");
  } finally {
    questionInput.disabled = false;
    sendBtn.disabled = false;
    questionInput.focus();
  }
});