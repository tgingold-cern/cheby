# Generating documentation

Documentation can be generated either in HTML, LaTeX, Markdown, AsciiDoc or
reStructuredText format, using the `gen-doc` command.  The format is specified
by the `--doc=FORMAT` flag and the format is either `html`, `latex`, `md`, `asciidoc` or `rest`.

```shell
cheby gen-doc --doc=md -o OUTPUT.md -i INPUT.cheby
```

The following options control the content of the generated documentation:

`--doc-hide-comments`
:   Exclude the `comment` attribute of the nodes from the documentation.

`--doc-no-reg-drawing`
:   Do not draw the layout of the registers.  Not available for HTML.

`--doc-include-js-dep`
:   Add `<script>` tags that load the external JavaScript dependencies (MathJax,
    from a CDN, to render formulas).  Only for HTML.

`--rest-headers=CHARS`
:   The characters used to underline the heading levels, from the top level
    down.  Only for reStructuredText.  The default is `#=-`.

The generated LaTeX file is meant to be included from a main file. An example
for such a file can be created using the `gen-latex-template` command:

```shell
cheby gen-latex-template -o main.tex
```
