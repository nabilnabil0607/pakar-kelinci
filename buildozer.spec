[app]
title = Pakar Kelinci
package.name = pakarkelinci
package.domain = org.pakar
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
version = 1.0
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0
android.presplash_color = #0F766E

[buildozer]
log_level = 2
warn_on_root = 1

[android]
api = 33
minapi = 21
archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
