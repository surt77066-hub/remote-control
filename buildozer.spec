[app]
title = New Year Soundboard
package.name = nysoundboard
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,mp3,wav,ogg
version = 0.1
requirements = python3,kivy,plyer,pyjnius,android,charset-normalizer==3.3.2
orientation = portrait
fullscreen = 0
android.permissions = READ_EXTERNAL_STORAGE,READ_MEDIA_AUDIO
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
