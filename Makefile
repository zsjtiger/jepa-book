PYTHON ?= /Users/routine/miniconda3/bin/python3
CAIRO_LIB ?= /opt/homebrew/lib
QUARTO ?= quarto

.PHONY: all figures convert html pdf clean

all:
	$(QUARTO) render

figures:
	DYLD_LIBRARY_PATH=$(CAIRO_LIB) $(PYTHON) -c "import sys; sys.path.insert(0, 'scripts'); import draw_part1, draw_part2, draw_part3, draw_part4, draw_part5; [getattr(m, n)() for m in (draw_part1, draw_part2, draw_part3, draw_part4, draw_part5) for n in sorted(dir(m)) if n.startswith('fig')]"

convert:
	python3 scripts/convert_chapters.py

html:
	$(QUARTO) render --to html

pdf:
	$(QUARTO) render --to pdf

clean:
	rm -rf _book .quarto
