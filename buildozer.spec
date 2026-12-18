[app]

title = Shop Manager
package.name = shopmanager
package.domain = org.yousef
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,db,ttf,otf
version = 1.0.0

# Python/Kivy versions retained; Arabic shaping and BiDi support added.
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,kivymd==1.2.0,pillow,pyjnius,arabic-reshaper,python-bidi

android.permissions = INTERNET,CAMERA,CALL_PHONE,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

android.api = 33
android.minapi = 21
android.buildtools = 33.0.2
android.ndk = 25b
android.ndk_api = 21

p4a.branch = v2024.01.21

android.archs = arm64-v8a,armeabi-v7a
android.wakelock = False
android.copy_libs = 1
android.accept_sdk_license = True
android.debug_artifact = apk

[buildozer]

log_level = 2
warn_on_root = 0
