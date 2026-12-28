# NOVA - PS5-inspired Home Dashboard for PS4
TITLE := NOVA - PS5 DASHBOARD 5.00
VERSION := 5.00
TITLE_ID := NOVA00001
CONTENT_ID := IV0000-NOVA00001_00-NOVAPS5EXP000001
LIBS := -lc -lkernel -lSceUserService -lSceVideoOut -lScePad -lSceSystemService -lSceSysmodule -lSceFreeType
TOOLCHAIN := $(OO_PS4_TOOLCHAIN)
INTDIR := build
CFILES := $(wildcard src/*.c)
OBJS := $(patsubst src/%.c,$(INTDIR)/%.o,$(CFILES))
CFLAGS := --target=x86_64-pc-freebsd12-elf -fPIC -funwind-tables -c -isysroot $(TOOLCHAIN) -isystem $(TOOLCHAIN)/include -Isrc -O2 -Wall -Wextra -MMD -MP
LDFLAGS := -m elf_x86_64 -pie --script $(TOOLCHAIN)/link.x --eh-frame-hdr -L$(TOOLCHAIN)/lib $(LIBS) $(TOOLCHAIN)/lib/crt1.o
UNAME_S := $(shell uname -s)
ifeq ($(UNAME_S),Linux)
  CC := clang
  LD := ld.lld
  CDIR := linux
else ifeq ($(UNAME_S),Darwin)
  CC := /usr/local/opt/llvm/bin/clang
  LD := /usr/local/opt/llvm/bin/ld.lld
  CDIR := macos
else
  $(error Unsupported host OS: $(UNAME_S). Use the official OpenOrbis Docker image.)
endif
SDK_BINDIR := $(TOOLCHAIN)/bin/$(CDIR)
HELPER_BINDIR ?= $(SDK_BINDIR)
.PHONY: all pkg clean check-toolchain
.DELETE_ON_ERROR:
.DEFAULT_GOAL := all
-include $(OBJS:.o=.d)

all: check-toolchain $(CONTENT_ID).pkg
pkg: all

check-toolchain:
	@test -n "$(TOOLCHAIN)" || (echo "ERROR: OO_PS4_TOOLCHAIN is not set."; exit 1)
	@test -x "$(HELPER_BINDIR)/create-fself" || (echo "ERROR: create-fself not found."; exit 1)
	@test -x "$(HELPER_BINDIR)/create-gp4" || (echo "ERROR: create-gp4 not found."; exit 1)
	@test -x "$(SDK_BINDIR)/PkgTool.Core" || (echo "ERROR: PkgTool.Core not found."; exit 1)
	@test -f sce_sys/about/right.sprx || (echo "ERROR: sce_sys/about/right.sprx missing."; exit 1)
	@test -f sce_module/libc.prx || (echo "ERROR: sce_module/libc.prx missing."; exit 1)
	@test -f sce_module/libSceFios2.prx || (echo "ERROR: sce_module/libSceFios2.prx missing."; exit 1)
	@test -s assets/fonts/InterVariable.ttf || (echo "ERROR: InterVariable.ttf missing."; exit 1)
	@test -s assets/fonts/OFL.txt || (echo "ERROR: font license missing."; exit 1)
	@test -s src/stb_image.h || (echo "ERROR: stb_image.h missing."; exit 1)

$(INTDIR):
	mkdir -p $@

$(INTDIR)/%.o: src/%.c Makefile src/stb_image.h | $(INTDIR)
	$(CC) $(CFLAGS) -o $@ $<

eboot.bin: $(OBJS)
	$(LD) $(INTDIR)/*.o -o $(INTDIR)/nova.elf $(LDFLAGS)
	$(HELPER_BINDIR)/create-fself -in=$(INTDIR)/nova.elf -out=$(INTDIR)/nova.oelf --eboot "$@" --paid 0x3800000000000011

sce_sys/param.sfo: Makefile
	mkdir -p sce_sys
	$(SDK_BINDIR)/PkgTool.Core sfo_new $@
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ APP_TYPE --type Integer --maxsize 4 --value 1
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ APP_VER --type Utf8 --maxsize 8 --value '$(VERSION)'
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ ATTRIBUTE --type Integer --maxsize 4 --value 0
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ CATEGORY --type Utf8 --maxsize 4 --value 'gd'
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ CONTENT_ID --type Utf8 --maxsize 48 --value '$(CONTENT_ID)'
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ DOWNLOAD_DATA_SIZE --type Integer --maxsize 4 --value 0
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ SYSTEM_VER --type Integer --maxsize 4 --value 0
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ TITLE --type Utf8 --maxsize 128 --value '$(TITLE)'
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ TITLE_ID --type Utf8 --maxsize 12 --value '$(TITLE_ID)'
	$(SDK_BINDIR)/PkgTool.Core sfo_setentry $@ VERSION --type Utf8 --maxsize 8 --value '$(VERSION)'

sce_sys/icon0.png: package-assets/icon0.png
	mkdir -p sce_sys
	cp $< $@

pkg.gp4: eboot.bin sce_sys/about/right.sprx sce_sys/param.sfo sce_sys/icon0.png sce_module/libc.prx sce_module/libSceFios2.prx assets/fonts/InterVariable.ttf assets/fonts/OFL.txt
	$(HELPER_BINDIR)/create-gp4 -out $@ --content-id=$(CONTENT_ID) --files "$^"

$(CONTENT_ID).pkg: pkg.gp4
	$(SDK_BINDIR)/PkgTool.Core pkg_build $< .
	$(SDK_BINDIR)/PkgTool.Core pkg_validate --verbose $@

clean:
	rm -rf $(INTDIR) eboot.bin pkg.gp4 sce_sys/param.sfo sce_sys/icon0.png $(CONTENT_ID).pkg
