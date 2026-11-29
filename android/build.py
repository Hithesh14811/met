"""Build the Metelegram Android app (a signed APK) from the site files in this repo.

    python android/build.py

The app is a full-screen WebView with index.html, met-telegram-calculator.html and
assets/ bundled inside, so it works with no internet. Rebuild after changing the site.

Needs (already installed on the machine this was set up on):
  * JDK 17            default %LOCALAPPDATA%\\Android\\jdk17   (or JAVA_HOME)
  * Android SDK       default %LOCALAPPDATA%\\Android\\Sdk     (or ANDROID_HOME)
                      with build-tools 35.0.1 and platforms/android-35
  * Pillow            for the launcher icons (comes with Anaconda)

Output: android/dist/Metelegram-v<VERSION_NAME>.apk, also copied to downloads/Metelegram.apk,
        which is what the "Android app" button on the website downloads (commit and push it
        to publish a new version).

Updating the app on a phone: raise VERSION_CODE (and VERSION_NAME) below, rebuild, and
install the new APK over the old one. Android only accepts an update signed with the same
key, which is created on the first build in android/signing/. Keep that folder (it is
git-ignored, so back it up yourself); if it is lost, phones must uninstall the old app first.
"""

import os
import secrets
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

VERSION_CODE = 1
VERSION_NAME = "1.0"

MIN_SDK = 24          # Android 7.0
TARGET_SDK = 35       # Android 15
BUILD_TOOLS = "35.0.1"
PLATFORM = "android-35"
KEY_ALIAS = "metelegram"
ICON_BACKGROUND = (0x16, 0x1A, 0x14)  # --ink in the site's CSS

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
BUILD = HERE / "build"
DIST = HERE / "dist"
SIGNING = HERE / "signing"
KEYSTORE = SIGNING / "metelegram-release.p12"
KEYSTORE_PASS = SIGNING / "keystore-password.txt"
LOGO = REPO / "assets" / "63-fd-regt-logo.png"

WIN = os.name == "nt"
EXE = ".exe" if WIN else ""
BAT = ".bat" if WIN else ""


def find_jdk() -> Path:
    local = Path(os.environ.get("LOCALAPPDATA", Path.home()))
    for candidate in (local / "Android" / "jdk17", os.environ.get("JAVA_HOME")):
        if candidate and (Path(candidate) / "bin" / f"javac{EXE}").exists():
            return Path(candidate)
    sys.exit("JDK 17 not found: set JAVA_HOME or unpack one to %LOCALAPPDATA%\\Android\\jdk17")


def find_sdk() -> Path:
    local = Path(os.environ.get("LOCALAPPDATA", Path.home()))
    for candidate in (os.environ.get("ANDROID_HOME"), os.environ.get("ANDROID_SDK_ROOT"),
                      local / "Android" / "Sdk"):
        if candidate and (Path(candidate) / "build-tools" / BUILD_TOOLS).exists():
            return Path(candidate)
    sys.exit(f"Android SDK with build-tools {BUILD_TOOLS} not found: set ANDROID_HOME")


JDK = find_jdk()
SDK = find_sdk()
BT = SDK / "build-tools" / BUILD_TOOLS
ANDROID_JAR = SDK / "platforms" / PLATFORM / "android.jar"
ENV = dict(os.environ, JAVA_HOME=str(JDK),
           PATH=str(JDK / "bin") + os.pathsep + os.environ.get("PATH", ""))


def run(*args, env=None):
    cmd = [str(a) for a in args]
    print("  >", Path(cmd[0]).name, *cmd[1:3], "..." if len(cmd) > 3 else "")
    subprocess.run(cmd, check=True, env=env or ENV)


# --------------------------------------------------------------------------- icons

def make_icons(res: Path) -> None:
    from PIL import Image, ImageDraw

    logo = Image.open(LOGO).convert("RGBA")
    alpha = logo.getchannel("A").point(lambda a: 255 if a > 24 else 0)
    logo = logo.crop(alpha.getbbox())

    # Distance from the logo's centre to its farthest visible pixel, so the artwork can be
    # sized to sit inside the circular safe zone of an adaptive icon whatever its shape.
    step = max(1, max(logo.size) // 300)
    small = logo.getchannel("A").resize((logo.width // step, logo.height // step))
    cx, cy = small.width / 2, small.height / 2
    reach = max(((x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2) ** 0.5
                for y in range(small.height) for x in range(small.width)
                if small.getpixel((x, y)) > 24) * step

    def placed(canvas_px: int, radius_px: float, mono: bool = False) -> Image.Image:
        scale = radius_px / reach
        art = logo.resize((max(1, round(logo.width * scale)), max(1, round(logo.height * scale))),
                          Image.LANCZOS)
        if mono:
            white = Image.new("RGBA", art.size, (255, 255, 255, 255))
            white.putalpha(art.getchannel("A"))
            art = white
        out = Image.new("RGBA", (canvas_px, canvas_px), (0, 0, 0, 0))
        out.alpha_composite(art, ((canvas_px - art.width) // 2, (canvas_px - art.height) // 2))
        return out

    def legacy(size: int, round_icon: bool) -> Image.Image:
        ss = 4  # draw big, then shrink, for smooth edges
        big = size * ss
        bg = Image.new("RGBA", (big, big), (0, 0, 0, 0))
        draw = ImageDraw.Draw(bg)
        inset = big * 2 // 48
        box = (inset, inset, big - inset - 1, big - inset - 1)
        if round_icon:
            draw.ellipse(box, fill=ICON_BACKGROUND + (255,))
        else:
            draw.rounded_rectangle(box, radius=big * 9 // 48, fill=ICON_BACKGROUND + (255,))
        bg = bg.resize((size, size), Image.LANCZOS)
        bg.alpha_composite(placed(size, size * (0.36 if round_icon else 0.40)))
        return bg

    for folder, density in (("mdpi", 1), ("hdpi", 1.5), ("xhdpi", 2), ("xxhdpi", 3), ("xxxhdpi", 4)):
        out = res / f"mipmap-{folder}"
        out.mkdir(parents=True, exist_ok=True)
        fg = round(108 * density)   # adaptive icon canvas: 108dp, safe circle 66dp across
        placed(fg, 31 * density).save(out / "ic_launcher_foreground.png")
        placed(fg, 31 * density, mono=True).save(out / "ic_launcher_monochrome.png")
        legacy(round(48 * density), False).save(out / "ic_launcher.png")
        legacy(round(48 * density), True).save(out / "ic_launcher_round.png")


# --------------------------------------------------------------------------- signing

def keystore_password() -> str:
    if KEYSTORE.exists():
        if not KEYSTORE_PASS.exists():
            sys.exit(f"{KEYSTORE} exists but {KEYSTORE_PASS.name} is missing; restore it from backup.")
        return KEYSTORE_PASS.read_text(encoding="utf-8").strip()

    print("Creating the app signing key (first build only) in", SIGNING)
    SIGNING.mkdir(parents=True, exist_ok=True)
    password = secrets.token_urlsafe(24)
    KEYSTORE_PASS.write_text(password + "\n", encoding="utf-8")
    run(JDK / "bin" / f"keytool{EXE}", "-genkeypair", "-keystore", KEYSTORE, "-storetype", "PKCS12",
        "-alias", KEY_ALIAS, "-keyalg", "RSA", "-keysize", "3072", "-validity", "36500",
        "-dname", "CN=Metelegram", "-storepass:env", "KS_PASS", "-keypass:env", "KS_PASS",
        env=dict(ENV, KS_PASS=password))
    return password


# --------------------------------------------------------------------------- build

def main() -> None:
    for tool in (ANDROID_JAR, BT / f"aapt2{EXE}", BT / f"d8{BAT}", BT / f"zipalign{EXE}",
                 BT / f"apksigner{BAT}", LOGO, REPO / "index.html"):
        if not tool.exists():
            sys.exit(f"Missing: {tool}")

    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir(parents=True)
    DIST.mkdir(exist_ok=True)

    print("Copying site files")
    site = BUILD / "assets" / "site"
    site.mkdir(parents=True)
    pages = sorted(REPO.glob("*.html"))
    for page in pages:
        shutil.copy2(page, site / page.name)
    if (REPO / "assets").is_dir():
        shutil.copytree(REPO / "assets", site / "assets")
    print("   ", ", ".join(p.name for p in pages))

    print("Making launcher icons")
    res = BUILD / "res"
    shutil.copytree(HERE / "res", res)
    make_icons(res)

    print("Compiling resources")
    aapt2 = BT / f"aapt2{EXE}"
    run(aapt2, "compile", "--dir", res, "-o", BUILD / "res.zip")
    unsigned = BUILD / "unsigned.apk"
    run(aapt2, "link", "-o", unsigned, "-I", ANDROID_JAR,
        "--manifest", HERE / "AndroidManifest.xml", "-A", BUILD / "assets",
        "--java", BUILD / "gen",
        "--min-sdk-version", MIN_SDK, "--target-sdk-version", TARGET_SDK,
        "--version-code", VERSION_CODE, "--version-name", VERSION_NAME,
        BUILD / "res.zip")

    print("Compiling Java")
    classes = BUILD / "classes"
    sources = sorted((HERE / "src").rglob("*.java")) + sorted((BUILD / "gen").rglob("*.java"))
    run(JDK / "bin" / f"javac{EXE}", "-source", "8", "-target", "8", "-encoding", "UTF-8",
        "-Xlint:-options", "-bootclasspath", ANDROID_JAR, "-classpath", ANDROID_JAR,
        "-d", classes, *sources)

    print("Converting to Android bytecode")
    run(BT / f"d8{BAT}", "--release", "--min-api", MIN_SDK, "--lib", ANDROID_JAR,
        "--output", BUILD, *sorted(classes.rglob("*.class")))
    # Append the dex without touching what aapt2 wrote (resources.arsc must stay uncompressed).
    with zipfile.ZipFile(unsigned, "a", compression=zipfile.ZIP_DEFLATED) as apk:
        apk.write(BUILD / "classes.dex", "classes.dex")

    print("Aligning and signing")
    aligned = BUILD / "aligned.apk"
    run(BT / f"zipalign{EXE}", "-f", "-p", "4", unsigned, aligned)
    password = keystore_password()
    out = DIST / f"Metelegram-v{VERSION_NAME}.apk"
    run(BT / f"apksigner{BAT}", "sign", "--ks", KEYSTORE, "--ks-key-alias", KEY_ALIAS,
        "--ks-pass", "env:KS_PASS", "--key-pass", "env:KS_PASS",
        "--v4-signing-enabled", "false", "--out", out, aligned,
        env=dict(ENV, KS_PASS=password))
    run(BT / f"apksigner{BAT}", "verify", out)

    published = REPO / "downloads" / "Metelegram.apk"
    published.parent.mkdir(exist_ok=True)
    shutil.copy2(out, published)

    print(f"\nDone: {out}  ({out.stat().st_size / 1024:.0f} KB, version {VERSION_NAME} / code {VERSION_CODE})")
    print(f"Website download updated: {published}  (commit and push to publish)")


if __name__ == "__main__":
    main()
