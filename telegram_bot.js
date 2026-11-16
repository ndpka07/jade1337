// 3012 On-Device 24/7 Telegram Bot (Runs locally on your iPhone/iPad — No VPS required)
// Enable "Keep Terminal & Bot Alive 24/7" so it keeps running even when the screen is off.

const token = process.env.TELEGRAM_BOT_TOKEN || '';
const bot = new TelegramBot(token);

bot.onCommand('start', async (msg) => {
  const name = (msg.from && msg.from.first_name) ? msg.from.first_name : 'Developer';
  await bot.sendMessage(
    msg.chat.id,
    `Xin chao ${name}! Bot nay dang chay 24/7 truc tiep tren iPhone/iPad bang 3012 IDE.`
  );
});

bot.onCommand('ping', async (msg) => {
  const st = process.deviceStatus();
  await bot.sendMessage(
    msg.chat.id,
    `Pong! Pin: ${st.battery}% | Mang: ${st.networkOnline ? 'Online' : 'Offline'} | Uptime: ${st.uptimeSeconds}s`
  );
});

bot.onCommand('status', async (msg) => {
  const st = process.deviceStatus();
  await bot.sendMessage(
    msg.chat.id,
    `[3012 On-Device Daemon]\n- Platform: ${st.platform}\n- Pin: ${st.battery}% (${st.charging ? 'Dang sac' : 'Pin'})\n- Keep-Alive: ${st.keepAliveActive ? 'ON' : 'OFF'}\n- Uptime: ${st.uptimeSeconds}s`
  );
});

bot.onCommand('id', async (msg) => {
  await bot.sendMessage(msg.chat.id, `Chat ID: ${msg.chat.id}`);
});

bot.onCommand('echo', async (msg) => {
  const arg = (msg.text || '').replace(/^\/echo\s*/i, '').trim();
  await bot.sendMessage(msg.chat.id, arg || 'Hay nhap noi dung sau /echo');
});

bot.onMessage(async (msg) => {
  if (msg.text) {
    console.log(`[MSG] ${msg.chat.id}: ${msg.text}`);
  }
});

bot.startPolling(1200);
console.log('Bot polling loop active on device. Safe to lock screen when Keep-Alive is ON.');