#! /usr/bin/env python
import sys
import os.path
import argparse
import cheby.converters.wbgen.parser
import cheby.converters.wbgen.ltree2tree
import cheby.converters.wbgen.field_layout
import cheby.converters.wbgen.layout
import cheby.converters.wbgen.expand_reg
import cheby.converters.wbgen.gen_cheby
import cheby.print_pretty


def convert(stream, filename):
    lt = cheby.converters.wbgen.parser.parse(filename, open(filename).readline)

    t = cheby.converters.wbgen.ltree2tree.convert(lt)
    cheby.converters.wbgen.expand_reg.expand_version_reg(t)
    cheby.converters.wbgen.field_layout.field_layout(t)

    cheby.converters.wbgen.expand_reg.expand(t)
    cheby.converters.wbgen.layout.layout(t)
    r = cheby.converters.wbgen.gen_cheby.gen_root(t)
    cheby.print_pretty.pprint_cheby(stream, r)


def main():
    aparser = argparse.ArgumentParser(description='wbgen to cheby converter')
    aparser.add_argument('FILE')
    args = aparser.parse_args()

    filename = args.FILE
    (_, ext) = os.path.splitext(filename)
    if ext != '.wb':
        sys.stderr.write("unhandled file format '{}'\n".format(ext))
        sys.exit(1)
    convert(sys.stdout, filename)
    sys.exit(0)


if __name__ == "__main__":
    main()
