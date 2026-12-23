.DEFAULT_GOAL := all
OUT := build
BLOOD ?= blood
PLATFORM := $(shell uname -s)
ifeq ($(PLATFORM),Darwin)
MENU := macos
export LIBRARY_PATH := $(abspath $(OUT)/lib):/opt/homebrew/lib:$(LIBRARY_PATH)
ifdef HIDAPI_SRC
prepare: hidapi-static
endif
else
MENU := linux
export CPATH := $(abspath $(OUT)/wgpu/include):$(CPATH)
export LIBRARY_PATH := $(abspath $(OUT)/lib):$(abspath $(OUT)/wgpu/lib):$(LIBRARY_PATH)
export LD_LIBRARY_PATH := $(abspath $(OUT)/wgpu/lib):$(LD_LIBRARY_PATH)
endif

.PHONY: all prepare test check
ifeq ($(MENU),linux)
include platform/linux.mk
else
all: prepare
	cd $(OUT) && $(BLOOD) build xm.main --release --opt z -o xm2we
endif

prepare: skins
	mkdir -p $(OUT)
	cp src/*.blood src/package.lock $(OUT)/
	cp platform/$(MENU).blood $(OUT)/menu_host.blood
	cd $(OUT) && $(BLOOD) pkg fetch

test: prepare
	cd $(OUT) && $(BLOOD) test $(TEST_FLAGS)

check: prepare
	cd $(OUT) && $(BLOOD) check && $(BLOOD) lint *.blood

.PHONY: app mac-check
APP := build/XM2we.app/Contents
RES := $(APP)/Resources
SKINS := $(patsubst assets/%,%,$(wildcard assets/skins/*.png assets/skins/*/*.png))

.PHONY: skins
skins:
	mkdir -p $(OUT)/skins
	cp -R assets/skins/. $(OUT)/skins/
	test -f $(OUT)/skins/app.png && test -f $(OUT)/skins/3501/mouse_nr.png

app: all
	test "$(PLATFORM)" = Darwin
	rm -rf $(APP)
	mkdir -p build/XM2we.app/Contents/MacOS
	cp build/xm2we build/XM2we.app/Contents/MacOS/
	cp platform/Info.plist build/XM2we.app/Contents/
ifdef HIDAPI_SRC
	mkdir -p build/XM2we.app/Contents/Resources
	cp "$(HIDAPI_SRC)/LICENSE-orig.txt" build/XM2we.app/Contents/Resources/HIDAPI-LICENSE.txt
endif
	mkdir -p $(RES)/skins $(OUT)/XM2we.iconset
	cp -R assets/skins/. $(RES)/skins/
	cp LICENSE assets/NOTICE.md licenses/BLOOD.txt $(RES)/
	strip -x $(APP)/MacOS/xm2we
	for n in 16 32 128 256 512; do sips -z $$n $$n build/skins/app.png --out $(OUT)/XM2we.iconset/icon_$${n}x$${n}.png >/dev/null; done
	iconutil -c icns $(OUT)/XM2we.iconset -o $(RES)/XM2we.icns
	codesign --force --sign - build/XM2we.app

mac-check:
	$(MAKE) MENU=macos OUT=build-apple check
	cd build-apple && $(BLOOD) build xm.main --target arm64-apple-macosx --emit ir -o apple.ll

.PHONY: hidapi-static
hidapi-static:
	mkdir -p $(OUT)/lib
	clang -mmacosx-version-min=15.0 -O2 -I"$(HIDAPI_SRC)/hidapi" -c "$(HIDAPI_SRC)/mac/hid.c" -o $(OUT)/lib/hid.o
	ar rcs $(OUT)/lib/libhidapi.a $(OUT)/lib/hid.o
