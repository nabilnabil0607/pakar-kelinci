[app]
title = Pakar Kelinci
package.name = pakarkelinci
package.domain = org.pakar
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
source.exclude_dirs = __pycache__,bin,.buildozer,.github,.vscode
version = 1.0
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0
presplash.color = #0F766E
android.presplash_color = #0F766E
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
