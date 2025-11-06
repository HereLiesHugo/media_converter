# media_converter.spec
# PyInstaller specification file for packaging the video/audio converter app

# --- Imports ---
from PyInstaller.utils.hooks import collect_all
from PyInstaller.utils.hooks import collect_submodules
from PyInstaller.utils.hooks import copy_metadata
from PyInstaller.building.build_main import Analysis, PYZ, EXE, COLLECT
import os

# --- App name and main script ---
app_name = 'media_converter'
main_script = 'main.py'   # Change this if your script file has a different name

# --- Collect data and hidden imports from moviepy and dependencies ---
datas, binaries, hiddenimports = [], [], []

# MoviePy resources (includes imageio plugins and ffmpeg)
for pkg in ['moviepy', 'imageio', 'imageio_ffmpeg', 'proglog', 'decorator', 'numpy']:
    try:
        collected = collect_all(pkg)
        datas += collected[0]
        binaries += collected[1]
        hiddenimports += collected[2]
    except Exception:
        pass

# --- Metadata collection (for proper licensing/version info) ---
datas += copy_metadata('moviepy')
datas += copy_metadata('imageio')
datas += copy_metadata('imageio-ffmpeg')

# --- Build process ---
a = Analysis(
    [main_script],
    pathex=[os.getcwd()],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=None)

# --- Executable ---
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=app_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # GUI mode by default. Set to True for CLI-only build.
    icon=None,      # You can specify an .ico file here if desired
)

# --- Final app bundle ---
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    name=app_name
)
