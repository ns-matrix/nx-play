import asyncio, json, secrets, subprocess, sys, time
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import websockets
import vgamepad as vg

exe = Path(sys.argv[1]).resolve()
if not exe.is_file() or exe.name.lower() != "crushandroll.exe":
    raise SystemExit("Provide the original CrushAndRoll.exe path")
token = secrets.token_urlsafe(18)
pads = [vg.VX360Gamepad(), vg.VX360Gamepad()]
last = [0, 0]
process = None
def reset(i):
    pads[i].reset()
    pads[i].update()
async def watchdog():
    while True:
        for i in range(2):
            if time.monotonic()-last[i] > .6: reset(i)
        await asyncio.sleep(.2)
async def handler(ws):
    global process
    if parse_qs(urlparse(ws.request.path).query).get("token") != [token]:
        await ws.close(1008); return
    try:
        async for raw in ws:
            d=json.loads(raw)
            if d.get("type")=="start":
                if process is None or process.poll() is not None:
                    process=subprocess.Popen([str(exe)],cwd=exe.parent)
            i=d.get("id")
            if type(i) is not int or not 0<=i<2: continue
            if d.get("type")=="disconnect": reset(i); continue
            if d.get("type")!="input": continue
            u=d.get("data",{})
            p=pads[i]; p.reset()
            p.left_joystick_float(x_value_float=float(bool(u.get("right")))-float(bool(u.get("left"))),y_value_float=float(bool(u.get("up")))-float(bool(u.get("down"))))
            for key,button in [("gas",vg.XUSB_BUTTON.XUSB_GAMEPAD_A),("brake",vg.XUSB_BUTTON.XUSB_GAMEPAD_X),("nitro",vg.XUSB_BUTTON.XUSB_GAMEPAD_B)]:
                if u.get(key): p.press_button(button=button)
            p.update(); last[i]=time.monotonic()
    finally:
        for i in range(2): reset(i)
async def main():
    print("Bridge token:",token,flush=True)
    async with websockets.serve(handler,"127.0.0.1",8769,origins=["https://ns-matrix.github.io","http://localhost:8000","http://127.0.0.1:8000"],max_size=4096):
        await watchdog()
asyncio.run(main())
