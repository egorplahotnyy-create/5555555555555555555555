# Патч игры (на ноутбуке с Windows/Linux)

Нужно: Python, Java 17, `pip install objection`, apktool, Android build-tools (apksigner, zipalign).
Игра должна быть ОДНИМ apk (не split/xapk/aab). Телефон: arm64.

1. Собери `_agent.js` (GitHub Actions → артефакт frida-agent) и положи рядом.
2. Скопируй с телефона / скачай apk игры, назови `hello-neighbor.apk`.
3. `python patch_game.py hello-neighbor.apk _agent.js`
4. Удали оригинальную игру (сохранения оффлайн-игры могут пропасть — сделай копию),
   поставь `hello-neighbor.objection.apk`:  `adb install hello-neighbor.objection.apk`
5. Открой приложение-меню → «Хряк» → игра запустится с меню.

Если в логе frida «Unable to find class» — поправь `CONFIG` в agent.ts (см. TUTORIAL.md, п.4).
