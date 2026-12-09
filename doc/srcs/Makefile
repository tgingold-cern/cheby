CHEBY=../../proto/cheby-local.py

OUTPUTS=counter_entity.vhdl \
        counter.h \
        counter-doc.md

all: $(OUTPUTS)

counter_entity.vhdl: counter.cheby
	$(CHEBY) gen-hdl -i $< | sed -n -e '/^entity/,/^end/p' > $@

counter.h: counter.cheby
	$(CHEBY) gen-c -o $@ -i $<

counter-doc.md: counter.cheby
	$(CHEBY) gen-doc --doc=md -i $< | sed -e 's/^#/##/' > $@

clean:
	$(RM) $(OUTPUTS)
