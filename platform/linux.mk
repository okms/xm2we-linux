# Blood 0.0.19's external C compiler rejects the UI host's ELF .deplibs
# directives. Stage the verified packages as workspace members and compile
# the five upstream host sources with Clang, leaving the package cache intact.
TEST_FLAGS := --engine vm
NATIVE := $(OUT)/native
UI := $(NATIVE)/pkg/ui
HOST := shell wgpu text a11y protocols
.PHONY: wgpu
wgpu:
	test "$$(uname -m)" = x86_64
	mkdir -p $(OUT)/wgpu
	curl -fL https://github.com/gfx-rs/wgpu-native/releases/download/v29.0.0.0/wgpu-linux-x86_64-release.zip -o $(OUT)/wgpu.zip
	echo "cf614af80f23c6364a13f6569e7ae4ca7367ebf6062e3d3d6e80e205264636b4  $(OUT)/wgpu.zip" | sha256sum -c -
	unzip -oq $(OUT)/wgpu.zip 'include/*' 'lib/libwgpu_native.so' -d $(OUT)/wgpu

all: prepare
	@echo "#include <webgpu/wgpu.h>" | clang -E -x c - >/dev/null || { echo "Install wgpu-native v29 or run make wgpu"; exit 1; }
	rm -rf $(NATIVE)/pkg $(NATIVE)/xm
	mkdir -p $(NATIVE)/xm $(OUT)/lib
	cp $(OUT)/*.blood $(NATIVE)/xm/
	sed -i 's/, source: .Blood.* }/ }/' $(NATIVE)/xm/package.blood
	echo 'Workspace { members: ["xm", "pkg/**"] }' > $(NATIVE)/workspace.blood
	cd $(OUT) && awk -F'"' '/hash:/ {h=substr($$2,8)} /path:/ {print h,$$2}' package.lock | \
	  (set -e; while read hash path; do mkdir -p native/$$path; cp -R .blood/pkgs/$$hash/. native/$$path/; done)
	find $(NATIVE)/pkg -name package.blood -exec sed -i '/test_deps/d' {} +
	set -e; for name in $(HOST); do clang -std=c23 -O2 -I$(UI)/linux/third_party -I$(UI)/mac -I$(UI) \
	  -I/usr/include/freetype2 -I/usr/include/harfbuzz -c $(UI)/linux/$${name}_linux.c -o $(OUT)/lib/$$name.o; done
	ar rcs $(OUT)/lib/libblood_ui.a $(addprefix $(OUT)/lib/,$(addsuffix .o,$(HOST)))
	cd $(NATIVE) && $(BLOOD) build xm.main --release --opt z -o ../xm2we
	if test -f $(OUT)/wgpu/lib/libwgpu_native.so; then patchelf --set-rpath '$$ORIGIN/wgpu/lib' $(OUT)/xm2we; fi

.PHONY: linux-archive
linux-archive: all
	test "$$(uname -m)" = x86_64
	tar czf $(OUT)/XM2we-linux-x86_64.tar.gz LICENSE licenses assets/NOTICE.md udev/70-xm2we.rules -C $(OUT) xm2we wgpu/lib/libwgpu_native.so $(SKINS)
