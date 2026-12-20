#!/usr/bin/env python3
"""
CertForge Suite Android 15 Build, JUnit Test, Zero-Internet Audit, D8 DEX & V2/V3 APK Signer.
Invoked directly by each app's ./gradlew (assembleDebug, test, check, clean).
"""
from __future__ import annotations

import math
import shutil
import struct
import subprocess
import sys
import zipfile
import zlib
from pathlib import Path
from xml.sax.saxutils import escape

TOOLS_DIR = Path(__file__).resolve().parent
SUITE_ROOT = TOOLS_DIR.parent
WORKSPACE = SUITE_ROOT.parent
TOOLCHAIN = WORKSPACE / ".android_toolchain"
TC_KOTLIN = TOOLCHAIN / "kotlin"
TC_DEPS = TOOLCHAIN / "omni_deps"
SUITE_DEPS = SUITE_ROOT / ".deps"
AAPT2_BIN = "/data/data/com.vscodroid/pc/usr/bin/aapt2"


def ensure_deps() -> list[Path]:
    if not SUITE_DEPS.exists() or not list(SUITE_DEPS.glob("*.jar")):
        SUITE_DEPS.mkdir(parents=True, exist_ok=True)
        src_extra = WORKSPACE / "bidesh-nepal/.extra_deps"
        if src_extra.exists():
            for j in src_extra.glob("*.jar"):
                shutil.copy2(j, SUITE_DEPS / j.name)
    required_dep_names = [
        "activity-compose.jar",
        "androidx-activity.jar",
        "androidx-core.jar",
        "androidx-fragment.jar",
        "annotation.jar",
        "compose-animation-core.jar",
        "compose-animation.jar",
        "compose-foundation-layout.jar",
        "compose-foundation.jar",
        "compose-material3.jar",
        "compose-runtime-saveable.jar",
        "compose-runtime.jar",
        "compose-ui-geometry.jar",
        "compose-ui-graphics.jar",
        "compose-ui-text.jar",
        "compose-ui-unit.jar",
        "compose-ui.jar",
        "lifecycle-common.jar",
        "lifecycle-runtime.jar",
        "lifecycle-viewmodel.jar",
        "listenablefuture.jar",
        "savedstate.jar",
        "sqlite.jar",
    ]
    omni_jars = [TC_DEPS / n for n in required_dep_names if (TC_DEPS / n).exists()]
    extra_jars = sorted(SUITE_DEPS.glob("*.jar"))
    return omni_jars + extra_jars


def _png_chunk(ctype: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(ctype + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + ctype + payload + struct.pack(">I", crc)


def generate_app_icon(app_name: str, out_path: Path, size: int = 192) -> None:
    """Render a distinct, high-contrast vector-style launcher icon for each CertForge app."""
    palettes = {
        "Core5GForge": ((11, 18, 32), (0, 229, 255), (255, 179, 0)),
        "CismCommand": ((18, 22, 34), (212, 175, 55), (30, 58, 95)),
        "AgenticArchitectLab": ((11, 30, 61), (0, 191, 165), (56, 189, 248)),
        "CcnpNexus": ((13, 17, 23), (2, 132, 199), (16, 185, 129)),
    }
    bg, fg1, fg2 = palettes.get(app_name, ((15, 23, 42), (56, 189, 248), (245, 158, 11)))

    rows = bytearray()
    cx = cy = (size - 1) / 2.0
    r_corner = size * 0.22
    pad = size * 0.04
    inner_half = size / 2.0 - pad

    for y in range(size):
        rows.append(0)
        dy = y - cy
        for x in range(size):
            dx = x - cx
            qx = abs(dx) - (inner_half - r_corner)
            qy = abs(dy) - (inner_half - r_corner)
            dist = math.hypot(max(qx, 0.0), max(qy, 0.0)) + min(max(qx, qy), 0.0) - r_corner
            if dist > 1.2:
                rows.extend((0, 0, 0, 0))
                continue
            alpha = 255 if dist <= 0 else int(max(0.0, min(1.0, 1.2 - dist)) * 255)
            r, g, b = bg
            dc = math.hypot(dx, dy)

            if app_name == "Core5GForge":
                # Concentric RF signal arcs + amber core node
                if dc < size * 0.10:
                    r, g, b = fg2
                elif abs(dc - size * 0.21) < size * 0.028 or abs(dc - size * 0.34) < size * 0.025:
                    if dy < size * 0.18:
                        r, g, b = fg1
                elif abs(dx) < size * 0.022 and dy > size * 0.08 and dy < size * 0.34:
                    r, g, b = fg2
            elif app_name == "CismCommand":
                # Executive heraldic shield + gold chevron
                sx = abs(dx) / (size * 0.32)
                sy = (dy + size * 0.04) / (size * 0.34)
                in_shield = sx <= (1.0 - max(0.0, sy) * 0.55) and -0.85 <= sy <= 1.0
                if in_shield:
                    r, g, b = fg2
                    if abs(sx - (1.0 - max(0.0, sy) * 0.55)) < 0.11 or abs(sy + 0.85) < 0.09:
                        r, g, b = fg1
                    elif abs(dy - abs(dx) * 0.55 + size * 0.04) < size * 0.032 and abs(dx) < size * 0.18:
                        r, g, b = fg1
            elif app_name == "AgenticArchitectLab":
                # 3-node multi-agent mesh graph + connecting edges
                nodes = [(0.0, -size * 0.22), (-size * 0.22, size * 0.16), (size * 0.22, size * 0.16)]
                drawn = False
                for nx, ny in nodes:
                    if math.hypot(dx - nx, dy - ny) < size * 0.085:
                        r, g, b = fg1 if ny < 0 else fg2
                        drawn = True
                        break
                if not drawn:
                    for i in range(3):
                        x1, y1 = nodes[i]
                        x2, y2 = nodes[(i + 1) % 3]
                        vx, vy = x2 - x1, y2 - y1
                        t = max(0.0, min(1.0, ((dx - x1) * vx + (dy - y1) * vy) / (vx * vx + vy * vy)))
                        if math.hypot(dx - (x1 + t * vx), dy - (y1 + t * vy)) < size * 0.018:
                            r, g, b = fg1
                            break
            else:
                # CcnpNexus: Cisco router circle + emerald bidirectional cross arrows
                if abs(dc - size * 0.32) < size * 0.035:
                    r, g, b = fg1
                elif dc < size * 0.29 and (abs(dx) < size * 0.025 or abs(dy) < size * 0.025):
                    r, g, b = fg2
                elif dc < size * 0.09:
                    r, g, b = fg1

            rows.extend((r, g, b, alpha))

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(rows), 9)
    png = b"\x89PNG\r\n\x1a\n" + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", idat) + _png_chunk(b"IEND", b"")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(png)


def _parse_cp_r_fields(data: bytes) -> list[tuple[str, str]]:
    if len(data) < 10 or data[:4] != b"\xca\xfe\xba\xbe":
        return []
    cp_count = struct.unpack(">H", data[8:10])[0]
    pos = 10
    cp: list[tuple | None] = [None] * cp_count
    i = 1
    while i < cp_count:
        tag = data[pos]
        pos += 1
        if tag == 1:
            ln = struct.unpack(">H", data[pos:pos + 2])[0]
            pos += 2
            cp[i] = ("Utf8", data[pos:pos + ln].decode("utf-8", "replace"))
            pos += ln
        elif tag in (3, 4):
            pos += 4
        elif tag in (5, 6):
            pos += 8
            i += 1
        elif tag in (7, 8, 16, 19, 20):
            idx = struct.unpack(">H", data[pos:pos + 2])[0]
            pos += 2
            cp[i] = (tag, idx)
        elif tag in (9, 10, 11, 12, 17, 18):
            a, b = struct.unpack(">HH", data[pos:pos + 4])
            pos += 4
            cp[i] = (tag, a, b)
        elif tag == 15:
            pos += 3
        else:
            break
        i += 1
    out: list[tuple[str, str]] = []
    for item in cp:
        if item and item[0] == 9:
            cls_e = cp[item[1]]
            nat_e = cp[item[2]]
            if cls_e and nat_e and cls_e[0] == 7 and nat_e[0] == 12:
                cls_utf = cp[cls_e[1]]
                fld_utf = cp[nat_e[1]]
                if cls_utf and fld_utf and "/R$" in cls_utf[1]:
                    out.append((cls_utf[1], fld_utf[1]))
    return out


def collect_androidx_r_refs(jars: list[Path]) -> dict[str, dict[str, set[str]]]:
    by_pkg: dict[str, dict[str, set[str]]] = {}
    for j in jars:
        if not j.exists():
            continue
        with zipfile.ZipFile(j) as z:
            for n in z.namelist():
                if not n.endswith(".class"):
                    continue
                for cls, fld in _parse_cp_r_fields(z.read(n)):
                    pkg_path, r_inner = cls.split("/R$", 1)
                    pkg = pkg_path.replace("/", ".")
                    by_pkg.setdefault(pkg, {}).setdefault(r_inner, set()).add(fld)
    return by_pkg


def emit_androidx_xml_resources(by_pkg: dict[str, dict[str, set[str]]], res_values_dir: Path) -> None:
    buckets: dict[str, set[str]] = {k: set() for k in ("string", "id", "bool", "integer", "dimen", "color", "style")}
    for kinds in by_pkg.values():
        for k in buckets:
            buckets[k].update(kinds.get(k, ()))

    lines = ['<?xml version="1.0" encoding="utf-8"?>', "<resources>"]
    for s in sorted(buckets["string"]):
        label = s.replace("m3c_", "").replace("_", " ")
        lines.append(f'    <string name="{escape(s)}" formatted="false">{escape(label)}</string>')
    for i in sorted(buckets["id"]):
        lines.append(f'    <item type="id" name="{escape(i)}" />')
    for b in sorted(buckets["bool"]):
        lines.append(f'    <bool name="{escape(b)}">false</bool>')
    for it in sorted(buckets["integer"]):
        lines.append(f'    <integer name="{escape(it)}">0</integer>')
    for d in sorted(buckets["dimen"]):
        lines.append(f'    <dimen name="{escape(d)}">0dp</dimen>')
    for c in sorted(buckets["color"]):
        lines.append(f'    <color name="{escape(c)}">#FF111827</color>')
    for st in sorted(buckets["style"]):
        lines.append(f'    <style name="{escape(st)}" />')
    lines.append("</resources>")
    res_values_dir.mkdir(parents=True, exist_ok=True)
    (res_values_dir / "androidx_deps.xml").write_text("\n".join(lines), encoding="utf-8")


def fill_missing_r_java_stubs(by_pkg: dict[str, dict[str, set[str]]], gen_dir: Path) -> None:
    for pkg, kinds in by_pkg.items():
        r_java = gen_dir / pkg.replace(".", "/") / "R.java"
        if not r_java.exists():
            continue
        existing = r_java.read_text(encoding="utf-8")
        extra_blocks: list[str] = []
        for kind, fields in sorted(kinds.items()):
            if f"class {kind}" in existing:
                continue
            block = [f"    public static final class {kind} {{"]
            for fld in sorted(fields):
                if kind == "styleable" and "_" not in fld and fld[0].isupper():
                    block.append(f"        public static final int[] {fld} = new int[] {{ 0x01010000 }};")
                else:
                    block.append(f"        public static final int {fld} = 0;")
            block.append("    }")
            extra_blocks.extend(block)
        if extra_blocks:
            idx = existing.rfind("}")
            r_java.write_text(existing[:idx] + "\n" + "\n".join(extra_blocks) + "\n}\n", encoding="utf-8")


def run_aapt2(args: list[str]) -> str:
    res = subprocess.run(["pc-run", AAPT2_BIN, "--", *args], capture_output=True, text=True)
    if res.returncode != 0 or ('"exitCode": 0' not in res.stdout and '"exitCode":0' not in res.stdout):
        raise RuntimeError(f"aapt2 failed:\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")
    return res.stdout


def audit_zero_internet(manifest_path: Path) -> None:
    text = manifest_path.read_text(encoding="utf-8")
    if "android.permission.INTERNET" in text:
        raise RuntimeError(f"SECURITY GATE FAILED: {manifest_path} contains android.permission.INTERNET!")


def run_unit_tests(app_root: Path) -> None:
    test_root = app_root / "app/src/test/kotlin"
    test_files = [str(p) for p in test_root.rglob("*.kt")] if test_root.exists() else []
    if not test_files:
        print("[Test] No unit tests found; skipping.", flush=True)
        return

    print(f"[Test] Compiling & executing {len(test_files)} JUnit test file(s)...", flush=True)
    test_out = app_root / "app/build/test_out"
    if test_out.exists():
        shutil.rmtree(test_out)
    test_out.mkdir(parents=True)

    domain_files = [str(p) for p in (app_root / "app/src/main/kotlin").rglob("*.kt") if "/engine/" in str(p) or "/model/" in str(p)]
    compiler_cp = ":".join(
        str(TC_KOTLIN / j)
        for j in ("kotlin-compiler-embeddable.jar", "kotlin-stdlib.jar", "kotlin-reflect.jar", "kotlinx-coroutines-core.jar", "annotations.jar")
    )
    test_jar = test_out / "unit-tests.jar"
    cp = f"{TOOLCHAIN / 'android-35.jar'}:{TOOLCHAIN / 'org-json-test.jar'}:{TC_KOTLIN / 'kotlin-stdlib.jar'}:{TC_KOTLIN / 'junit-console.jar'}"
    subprocess.run(
        [
            "java", "-Xmx1024m", "-cp", compiler_cp,
            "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
            "-no-stdlib", "-no-reflect", "-jvm-target", "17",
            "-classpath", cp,
            "-d", str(test_jar),
            *domain_files,
            *test_files,
        ],
        check=True,
    )
    subprocess.run(
        [
            "java", "-jar", str(TC_KOTLIN / "junit-console.jar"),
            "execute",
            "--class-path", f"{test_jar}:{TOOLCHAIN / 'org-json-test.jar'}:{TC_KOTLIN / 'kotlin-stdlib.jar'}",
            "--scan-class-path", str(test_jar),
        ],
        check=True,
    )


def assemble_debug(app_root: Path) -> Path:
    app_name = app_root.name
    manifest = app_root / "app/src/main/AndroidManifest.xml"
    audit_zero_internet(manifest)

    deps = ensure_deps()
    by_pkg = collect_androidx_r_refs(deps)

    build_dir = app_root / "app/build/intermediates/certforge_build"
    if build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir(parents=True)

    print(f"[{app_name}] [1/5] Compiling & linking Android resources (aapt2, {len(by_pkg)} AndroidX R pkgs)...", flush=True)
    res_stage = build_dir / "res_stage"
    shutil.copytree(app_root / "app/src/main/res", res_stage)
    generate_app_icon(app_name, res_stage / "mipmap-xxxhdpi/ic_launcher.png", 192)
    generate_app_icon(app_name, res_stage / "mipmap-xhdpi/ic_launcher.png", 96)
    emit_androidx_xml_resources(by_pkg, res_stage / "values")

    res_flat = build_dir / "res.zip"
    gen_java = build_dir / "gen_java"
    gen_java.mkdir()
    res_ap = build_dir / "resources.ap_"
    run_aapt2(["compile", "--dir", str(res_stage), "-o", str(res_flat)])

    extra_pkgs_arg = ":".join(sorted(by_pkg.keys()))
    run_aapt2([
        "link",
        "-I", str(TOOLCHAIN / "android-35.jar"),
        "--manifest", str(manifest),
        "-A", str(app_root / "app/src/main/assets"),
        "--java", str(gen_java),
        "--extra-packages", extra_pkgs_arg,
        "--min-sdk-version", "26",
        "--target-sdk-version", "35",
        "--version-code", "1",
        "--version-name", "1.0.0",
        "-o", str(res_ap),
        str(res_flat),
    ])
    fill_missing_r_java_stubs(by_pkg, gen_java)

    print(f"[{app_name}] [2/5] Compiling R.java + Kotlin/Compose sources (JVM 17)...", flush=True)
    r_classes = build_dir / "r_classes"
    r_classes.mkdir()
    r_java_files = [str(p) for p in gen_java.rglob("*.java")]
    subprocess.run(["javac", "--release", "17", "-d", str(r_classes), *r_java_files], check=True)
    r_jar = build_dir / "r_classes.jar"
    subprocess.run(["jar", "cf", str(r_jar), "-C", str(r_classes), "."], check=True)

    app_jar = build_dir / f"{app_name.lower()}-app.jar"
    compiler_cp = ":".join(
        str(TC_KOTLIN / j)
        for j in ("kotlin-compiler-embeddable.jar", "kotlin-stdlib.jar", "kotlin-reflect.jar", "kotlinx-coroutines-core.jar", "annotations.jar")
    )
    app_cp = ":".join([
        str(TOOLCHAIN / "android-35.jar"),
        str(r_jar),
        str(TC_KOTLIN / "kotlin-stdlib.jar"),
        str(TC_KOTLIN / "kotlinx-coroutines-core.jar"),
        str(TC_KOTLIN / "annotations.jar"),
        *[str(j) for j in deps],
    ])
    kt_files = sorted(str(p) for p in (app_root / "app/src/main/kotlin").rglob("*.kt"))
    subprocess.run(
        [
            "java", "-Xmx1536m", "-cp", compiler_cp,
            "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
            "-no-stdlib", "-no-reflect", "-jvm-target", "17",
            f"-Xplugin={TC_KOTLIN / 'kotlin-compose-plugin.jar'}",
            "-classpath", app_cp,
            "-d", str(app_jar),
            *kt_files,
        ],
        check=True,
    )

    print(f"[{app_name}] [3/5] Dexing bytecode with Google D8 (--min-api 26, cached AndroidX deps)...", flush=True)
    deps_dex_cache = SUITE_ROOT / ".deps_dex_cache"
    dep_inputs = [
        str(TC_KOTLIN / "kotlin-stdlib.jar"),
        str(TC_KOTLIN / "kotlinx-coroutines-core.jar"),
        *[str(j) for j in deps],
    ]
    if not deps_dex_cache.exists() or not list(deps_dex_cache.glob("*.dex")):
        deps_dex_cache.mkdir(parents=True, exist_ok=True)
        print("      [Cache] Pre-dexing shared AndroidX/Compose deps once...", flush=True)
        subprocess.run(
            [
                "java", "-Xmx1536m", "-cp", str(TOOLCHAIN / "r8.jar"),
                "com.android.tools.r8.D8",
                "--release", "--intermediate", "--min-api", "26",
                "--lib", str(TOOLCHAIN / "android-35.jar"),
                "--output", str(deps_dex_cache),
                *dep_inputs,
            ],
            check=True,
        )

    app_dex_tmp = build_dir / "app_dex_tmp"
    app_dex_tmp.mkdir()
    cp_flags: list[str] = []
    for di in dep_inputs:
        cp_flags.extend(["--classpath", di])
    subprocess.run(
        [
            "java", "-Xmx1024m", "-cp", str(TOOLCHAIN / "r8.jar"),
            "com.android.tools.r8.D8",
            "--release", "--intermediate", "--min-api", "26",
            "--lib", str(TOOLCHAIN / "android-35.jar"),
            *cp_flags,
            "--output", str(app_dex_tmp),
            str(app_jar),
            str(r_jar),
        ],
        check=True,
    )

    dex_out = build_dir / "dex"
    dex_out.mkdir()
    merge_inputs = [str(p) for p in sorted(app_dex_tmp.glob("*.dex"))] + [str(p) for p in sorted(deps_dex_cache.glob("*.dex"))]
    subprocess.run(
        [
            "java", "-Xmx1536m", "-cp", str(TOOLCHAIN / "r8.jar"),
            "com.android.tools.r8.D8",
            "--release", "--min-api", "26",
            "--lib", str(TOOLCHAIN / "android-35.jar"),
            "--output", str(dex_out),
            *merge_inputs,
        ],
        check=True,
    )
    dex_files = sorted(dex_out.glob("classes*.dex"))
    assert dex_files, "D8 produced no DEX files"

    print(f"[{app_name}] [4/5] Packaging 4-byte aligned APK ({len(dex_files)} DEX)...", flush=True)
    unsigned_apk = build_dir / f"{app_name}-unsigned.apk"
    entries: list[tuple[str, bytes, bool]] = []
    seen_names: set[str] = set()
    with zipfile.ZipFile(res_ap, "r") as zin:
        for info in zin.infolist():
            data = zin.read(info.filename)
            store = info.filename == "resources.arsc" or info.filename.endswith(".png") or info.filename.endswith(".db")
            entries.append((info.filename, data, store))
            seen_names.add(info.filename)
    for df in dex_files:
        entries.append((df.name, df.read_bytes(), False))
        seen_names.add(df.name)
    for ej in sorted(SUITE_DEPS.glob("*.jar")):
        with zipfile.ZipFile(ej, "r") as zj:
            for name in zj.namelist():
                if name.startswith("META-INF/services/") and not name.endswith("/") and name not in seen_names:
                    entries.append((name, zj.read(name), False))
                    seen_names.add(name)

    buf = bytearray()
    central = bytearray()
    for name, data, store in entries:
        name_b = name.encode("utf-8")
        crc = zlib.crc32(data) & 0xFFFFFFFF
        if store:
            method, comp = 0, data
            pad_len = (-(len(buf) + 30 + len(name_b))) % 4
            extra = b"\x00" * pad_len
        else:
            method = 8
            co = zlib.compressobj(9, zlib.DEFLATED, -15)
            comp = co.compress(data) + co.flush()
            extra = b""
        local_off = len(buf)
        buf += struct.pack("<IHHHHHIIIHH", 0x04034B50, 20, 0, method, 0, 0, crc, len(comp), len(data), len(name_b), len(extra))
        buf += name_b + extra + comp
        central += struct.pack("<IHHHHHHIIIHHHHHII", 0x02014B50, 20, 20, 0, method, 0, 0, crc, len(comp), len(data), len(name_b), 0, 0, 0, 0, 0, local_off)
        central += name_b
    cd_off = len(buf)
    buf += central
    buf += struct.pack("<IHHHHIIH", 0x06054B50, 0, 0, len(entries), len(entries), len(central), cd_off, 0)
    unsigned_apk.write_bytes(bytes(buf))

    print(f"[{app_name}] [5/5] Signing (V2+V3) & running post-build permission verification...", flush=True)
    keystore = SUITE_ROOT / ".certforge-debug.keystore"
    if not keystore.exists():
        subprocess.run(
            [
                "keytool", "-genkeypair", "-v",
                "-keystore", str(keystore),
                "-alias", "certforge",
                "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000",
                "-storepass", "certforge2026", "-keypass", "certforge2026",
                "-dname", "CN=CertForge Suite, OU=Offline Certification, O=CertForge, L=Local, C=US",
            ],
            check=True,
            capture_output=True,
        )

    signer_dir = build_dir / "signer"
    signer_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["javac", "-cp", str(TOOLCHAIN / "apksig.jar"), "-d", str(signer_dir), str(WORKSPACE / "tools/ApkSignAndVerify.java")],
        check=True,
    )

    out_apk = app_root / "app/build/outputs/apk/debug" / f"{app_name}-debug.apk"
    out_apk.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(
        [
            "java", "-cp", f"{signer_dir}:{TOOLCHAIN / 'apksig.jar'}",
            "ApkSignAndVerify",
            str(unsigned_apk), str(out_apk), str(keystore), "certforge2026", "certforge",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    print(f"      SIGN: {res.stdout.strip()}", flush=True)

    # Verify zero INTERNET permission inside compiled binary APK manifest
    perm_dump = run_aapt2(["dump", "permissions", str(out_apk)])
    if "android.permission.INTERNET" in perm_dump:
        raise RuntimeError(f"POST-BUILD AUDIT FAILED: {out_apk} declares android.permission.INTERNET!")

    dist_dir = SUITE_ROOT / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(out_apk, dist_dir / out_apk.name)

    print(f"BUILD SUCCESSFUL: {out_apk} ({out_apk.stat().st_size // 1024} KB, 0 INTERNET permissions)", flush=True)
    return out_apk


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: certforge_android_build.py <app_root> [tasks...]")
        sys.exit(1)
    app_root = Path(sys.argv[1]).resolve()
    tasks = sys.argv[2:] or ["assembleDebug"]

    if "clean" in tasks:
        b = app_root / "app/build"
        if b.exists():
            shutil.rmtree(b)
        print(f"Cleaned {b}")
    if any(t in tasks for t in ("test", "testDebugUnitTest", "check")):
        run_unit_tests(app_root)
    if any(t in tasks for t in ("assembleDebug", "build", "check")):
        if not any(t in tasks for t in ("test", "testDebugUnitTest")):
            run_unit_tests(app_root)
        assemble_debug(app_root)


if __name__ == "__main__":
    main()
