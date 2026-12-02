const TASKS = "المهام 📋";
const WALLET = "المحفظة 💰";
const WITHDRAW = "السحب 💸";
const REFERRAL = "الإحالة 🔗";
const PENDING = "الحسابات المعلقة ⏳";
const SHOW_ID = "عرض الأيدي 🆔";
const LANGUAGE = "Change Language 🌍";

// Regular (reply) keyboard. Each inner array is one row, listed left to right.
const KEYBOARD = {
  keyboard: [
    [{ text: TASKS }],
    [{ text: WALLET }, { text: WITHDRAW }],
    [{ text: REFERRAL }, { text: PENDING }],
    [{ text: SHOW_ID }, { text: LANGUAGE }],
  ],
  resize_keyboard: true,
};

const SECTIONS = [TASKS, WALLET, WITHDRAW, REFERRAL, PENDING, LANGUAGE];

function buildReply(msg) {
  const text = (msg.text || "").trim();
  if (text === SHOW_ID) return `الأيدي الخاص بك: ${msg.from.id}`;
  if (SECTIONS.includes(text)) return `قسم ${text} قريباً 🔜`;
  // To build a section later: add a branch above that returns its real reply.
  return "أهلاً بك! اختر من القائمة 👇";
}

async function sendMessage(env, chatId, text) {
  await fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/sendMessage`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ chat_id: chatId, text, reply_markup: KEYBOARD }),
  });
}

export default {
  async fetch(request, env) {
    if (request.method !== "POST") return new Response("OK");
    const update = await request.json();
    const msg = update.message;
    if (msg && msg.from) {
      await sendMessage(env, msg.chat.id, buildReply(msg));
    }
    return new Response("OK");
  },
};
