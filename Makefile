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
endif

.PHONY: all prepare test check
all: prepare
	cd $(OUT) && $(BLOOD) build xm.main --release --opt z -o xm2we

prepare:
	mkdir -p $(OUT)
	cp src/*.blood $(OUT)/
	cp platform/$(MENU).blood $(OUT)/menu_host.blood

test: prepare
	cd $(OUT) && $(BLOOD) test

check: prepare
	cd $(OUT) && $(BLOOD) check && $(BLOOD) lint *.blood

.PHONY: hidapi-static
hidapi-static:
	mkdir -p $(OUT)/lib
	clang -mmacosx-version-min=15.0 -O2 -I"$(HIDAPI_SRC)/hidapi" -c "$(HIDAPI_SRC)/mac/hid.c" -o $(OUT)/lib/hid.o
	ar rcs $(OUT)/lib/libhidapi.a $(OUT)/lib/hid.o
