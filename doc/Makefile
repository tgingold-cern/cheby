NAME=cheby-ug
CHEBY=../proto/cheby-local.py

PREREQ = $(NAME).txt \
         cheby-extensions.adoc \
         srcs/counter.cheby \
         srcs/counter_entity.vhdl \
         srcs/counter.h \
         srcs/counter-reindent.adoc \
         ../proto/cheby/__init__.py

all: $(NAME).pdf $(NAME).html

srcs/counter.vhdl: srcs/counter.cheby
	$(CHEBY) gen-hdl -o $@ -i $<

srcs/counter_entity.vhdl: srcs/counter.vhdl
	sed -n -e '/^entity/,/^end/p' < $< > $@

srcs/counter.h: srcs/counter.cheby
	$(CHEBY) gen-c -o $@ -i $<

srcs/counter.adoc: srcs/counter.cheby
	$(CHEBY) gen-doc --doc=asciidoc -o $@ -i $<

srcs/counter-reindent.adoc: srcs/counter.adoc
	sed -e '/^=/s/^=/==/' < $< > $@

$(NAME).pdf: $(PREREQ)
	asciidoctor-pdf -v -d book -a version=$$(python3 -m setuptools_scm) -a revdate="$$(git log -1 --format=%cd --date=short)" -o $@ $<

$(NAME).html: $(PREREQ)
	asciidoctor -v -d book -a version=$$(python3 -m setuptools_scm) -a revdate="$$(git log -1 --format=%cd --date=short)" -o $@ $<

clean:
	$(RM) $(NAME).pdf $(NAME).html
	$(RM) srcs/counter.vhdl srcs/counter_entity.vhdl srcs/counter.h
	$(RM) srcs/counter.adoc srcs/counter-reindent.adoc
