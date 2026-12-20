"""Патчит APK Hello Neighbor: встраивает frida-gadget + агент _agent.js.
Запуск:  python patch_game.py hello-neighbor.apk _agent.js
Результат: hello-neighbor.objection.apk  (его и ставить вместо оригинала)"""
import shutil, subprocess, sys, json, os

def need(tool, hint):
    if shutil.which(tool) is None:
        sys.exit(f"[!] Не найден '{tool}'. {hint}")

if len(sys.argv) != 3:
    sys.exit(__doc__)
apk, agent = sys.argv[1], sys.argv[2]
for f in (apk, agent):
    if not os.path.isfile(f): sys.exit(f"[!] Нет файла: {f}")

need("java", "Установи Java 17 (adoptium.net).")
need("objection", "pip install objection")
need("apktool", "Установи apktool (apktool.org) и добавь в PATH.")
need("apksigner", "Установи Android SDK build-tools (через Android Studio → SDK Manager) и добавь папку build-tools/<версия> в PATH.")
need("zipalign", "Он лежит там же, в build-tools.")

# gadget слушает скрипт и не ждёт отладчик: скрипт грузится сразу при старте игры
cfg = {"interaction": {"type": "script", "path": "libfrida-gadget.script.so",
                       "on_change": "reload"}}
json.dump(cfg, open("gadget-config.json", "w"))

cmd = ["objection", "patchapk", "--source", apk, "--architecture", "arm64-v8a",
       "--gadget-config", "gadget-config.json", "--script-source", agent,
       "--skip-resources", "--ignore-nativelibs"]
print("[*]", " ".join(cmd))
sys.exit(subprocess.call(cmd))
