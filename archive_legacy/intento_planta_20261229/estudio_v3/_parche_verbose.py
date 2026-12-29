import re, py_compile
from pathlib import Path

f = Path("research/estudio_v3/estudio_v3.py")
src = f.read_text(encoding="utf-8")

NUEVA_LLAMAR = '''def llamar(pid, sysp, userp):
    sem = _sems.get(pid)
    if sem:
        t_sem = time.time()
        sem.acquire()
        esp = time.time() - t_sem
        if esp > 2:
            print("    [" + pid + "] semaforo liberado tras " + format(esp, ".1f") + "s", flush=True)
    try:
        msgs = [{"role": "system", "content": sysp}, {"role": "user", "content": userp}]
        ctx_chars = len(sysp) + len(userp)
        print("    [" + pid + "] contexto=" + format(ctx_chars, ",") + " chars (~" +
              format(ctx_chars // 4, ",") + " tok)", flush=True)
        txt = ""
        tin = tout = 0
        prov = pid
        for parte in range(1, MAXCONT + 1):
            ok = False
            for i in range(3):
                t0 = time.time()
                print("    [" + pid + "] POST parte=" + str(parte) + " intento=" + str(i + 1) + "/3 ...", flush=True)
                try:
                    d = _post(pid, msgs)
                    dt = time.time() - t0
                    ch = d["choices"][0]
                    fr = (ch["message"].get("content") or "").strip()
                    if "</think>" in fr:
                        fr = fr.split("</think>")[-1].strip()
                    u = d.get("usage", {}) or {}
                    tin += int(u.get("prompt_tokens", 0))
                    tout += int(u.get("completion_tokens", 0))
                    if not u:
                        tin += len(json.dumps(msgs)) // 4
                        tout += len(fr) // 4
                    prov = d.get("provider", pid)
                    finish = ch.get("finish_reason", "stop")
                    print("    [" + pid + "] OK " + format(dt, ".1f") + "s | out=" +
                          format(len(fr), ",") + " chars | in=" + format(tin, ",") +
                          " out=" + format(tout, ",") + " | finish=" + str(finish), flush=True)
                    if fr:
                        txt += ("\\n\\n" if txt else "") + fr
                    exito(pid)
                    ok = True
                    if finish != "length":
                        return {"t": txt, "in": tin, "out": tout, "p": prov, "s": "OK"}
                    print("    [" + pid + "] truncado por length -> continuacion " + str(parte + 1), flush=True)
                    msgs.append({"role": "assistant", "content": fr})
                    msgs.append({"role": "user", "content":
                        "Continua EXACTAMENTE donde cortaste. Si estabas en tabla, sigue en la "
                        "siguiente fila con el mismo esquema. No repitas. No resumas."})
                    time.sleep(4)
                    break
                except urllib.error.HTTPError as e:
                    dt = time.time() - t0
                    cuerpo = ""
                    try:
                        cuerpo = e.read().decode("utf-8", errors="replace")[:200]
                    except Exception:
                        pass
                    if e.code in (429, 502, 503, 504):
                        delay = min(2.0 * (2 ** i) + random.uniform(0, 5), 60.0)
                        print("    [" + pid + "] HTTP " + str(e.code) + " (" + format(dt, ".1f") +
                              "s) intento " + str(i + 1) + "/3 -> backoff " + format(delay, ".1f") +
                              "s | " + cuerpo, flush=True)
                        time.sleep(delay)
                    else:
                        print("    [" + pid + "] HTTP " + str(e.code) + " FATAL -> abortando proveedor | " +
                              cuerpo, flush=True)
                        fallo(pid)
                        return {"t": txt, "in": tin, "out": tout, "p": pid, "s": "HTTP_" + str(e.code)}
                except Exception as ex:
                    dt = time.time() - t0
                    delay = min(2.0 * (2 ** i) + random.uniform(0, 5), 60.0)
                    print("    [" + pid + "] " + type(ex).__name__ + " (" + format(dt, ".1f") +
                          "s): " + str(ex)[:150] + " intento " + str(i + 1) + "/3 -> " +
                          format(delay, ".1f") + "s", flush=True)
                    time.sleep(delay)
            if not ok:
                print("    [" + pid + "] RED AGOTADA tras 3 intentos", flush=True)
                fallo(pid)
                return {"t": txt, "in": tin, "out": tout, "p": pid, "s": "RED_AGOTADA"}
        return {"t": txt, "in": tin, "out": tout, "p": prov, "s": "OK_CONT"}
    finally:
        if sem:
            sem.release()
        time.sleep(1.5)


'''

# 1) Reemplazar funcion llamar() completa
ini = src.find("def llamar(pid, sysp, userp):")
fin = src.find("def gate(t, tid):")
if ini == -1 or fin == -1 or fin <= ini:
    raise SystemExit("[ERROR] No se localizaron los limites de llamar() / gate()")
src = src[:ini] + NUEVA_LLAMAR + src[fin:]

# 2) Print al inicio de cada track + anuncio de proveedor
viejo = '    ins = instruccion(tid, r, ctx, prev, mem)\n'
nuevo = ('    ins = instruccion(tid, r, ctx, prev, mem)\n'
         '    print("  >> " + tid + " | fase=" + fase(r) + " | proveedor_pref=" + pref +\n'
         '          " | cadena=" + str(cad) + " | ctx=" + format(len(ins), ",") + " chars", flush=True)\n')
if viejo in src:
    src = src.replace(viejo, nuevo, 1)
else:
    print("[AVISO] No se inserto el print de inicio de track")

# 3) Print cuando un proveedor de la cadena falla y se pasa al siguiente
viejo2 = '''    for cand in cad:
        res = llamar(cand, c["system"], ins)
        if res["t"].strip():
            break
'''
nuevo2 = '''    for idx_c, cand in enumerate(cad):
        if idx_c > 0:
            print("  >> " + tid + " FALLBACK -> " + cand + " (intento " + str(idx_c + 1) + "/" + str(len(cad)) + ")", flush=True)
        res = llamar(cand, c["system"], ins)
        if res["t"].strip():
            break
        print("  >> " + cand + " devolvio 0 chars | status=" + res["s"], flush=True)
'''
if viejo2 in src:
    src = src.replace(viejo2, nuevo2, 1)
else:
    print("[AVISO] No se inserto el print de fallback")

f.write_text(src, encoding="utf-8")
py_compile.compile(str(f), doraise=True)
print("[OK] Parche aplicado y compilado. Backup en estudio_v3.py.bak")
