"""Documentation generation: gen-doc, gen-latex-template."""
from cheby.plugin import Command, open_output
from . import (print_html, print_markdown, print_asciidoc, print_rest,
               print_latex)


class GenDoc(Command):
    name = 'gen-doc'
    help = 'generate documentation'

    def add_arguments(self, parser):
        parser.add_argument('--doc',
                            choices=['html', 'md', 'asciidoc', 'rest', 'latex'],
                            default='html',
                            help='select language for doc generation')
        parser.add_argument('--doc-hide-comments', action='store_true',
                            help='exclude comment field from the documentation')
        parser.add_argument('--doc-no-reg-drawing', action='store_true',
                            help='disable generation of register drawings '
                                 '(not for html)')
        parser.add_argument('--doc-include-js-dep', action='store_true',
                            help='include external JavaScript dependencies '
                                 '(html only)')
        parser.add_argument('--rest-headers', default='#=-',
                            help='ordered set of characters to be used for '
                                 'ReST heading levels (rest only)')

    def run(self, args, root):
        hide = args.doc_hide_comments
        drawing = not args.doc_no_reg_drawing
        with open_output(args.output) as f:
            if args.doc == "html":
                print_html.print_html(f, root, hide, args.doc_include_js_dep)
            elif args.doc == "md":
                print_markdown.print_markdown(f, root, hide, drawing)
            elif args.doc == "asciidoc":
                print_asciidoc.print_asciidoc(f, root, hide, drawing)
            elif args.doc == "rest":
                print_rest.print_rest(f, root, args.rest_headers, hide, drawing)
            elif args.doc == "latex":
                print_latex.print_latex(f, root, hide, drawing)
            else:
                raise AssertionError('unknown doc format {}'.format(args.doc))


class GenLatexTemplate(Command):
    name = 'gen-latex-template'
    help = 'write a template LaTeX main file that includes gen-doc --doc=latex output'
    needs_input = False

    def run(self, args, root):
        with open_output(args.output) as f:
            print_latex.copy_template(f)


COMMANDS = [GenDoc, GenLatexTemplate]
