# Generating text files

It is possible to general a compact text file describing the layout of
a cheby file with the `print-memmap` command (add `--verbose` for more
details).  This could be useful to have
a quick look on alignment effects.

```shell
cheby print-memmap -i INPUT.cheby
```

To display the fields, use `print-simple`:

```shell
cheby print-simple -i INPUT.cheby
```

When a part of the design is replicated (using the `repeat` attribute) you
can view the effect of it with the `--expanded` option.

```shell
cheby print-simple --expanded -i INPUT.cheby
```

Finally to regenerated the initial file (properly indented but without the
comments), you can use `print-pretty` (optionally with `--expanded`).
