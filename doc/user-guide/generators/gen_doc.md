# Generating documentation

Documentation can be generated either in HTML, LaTeX, Markdown, AsciiDoc or
reStructuredText format, using the `gen-doc` command.  The format is specified
by the `--doc=FORMAT` flag and the format is either `html`, `latex`, `md`, `asciidoc` or `rest`.

```shell
cheby gen-doc --doc=md -o OUTPUT.md -i INPUT.cheby
```

The generated LaTeX file is meant to be included from a main file. An example
for such a file can be created using the `gen-latex-template` command:

```shell
cheby gen-latex-template -o main.tex
```
