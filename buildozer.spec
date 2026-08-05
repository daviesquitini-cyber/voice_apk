[app]
title = Modificador Anti-Eco
package.name = modificadorantieco
package.domain = org.voz
source.include_exts = py,png,jpg,kv,atlas,c,h
source.dir = .
version = 1.0
requirements = python3,kivy,speexdsp
orientation = portrait
fullscreen = 0
android.permissions = RECORD_AUDIO,MODIFY_AUDIO_SETTINGS
android.api = 33
android.minapi = 21
android.ndk = 25b
p4.branch = master
[buildozer]
log_level = 2
warn_on_root = 1
