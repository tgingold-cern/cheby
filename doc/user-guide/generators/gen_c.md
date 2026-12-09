# Generating C header

The definition of a C structure representing the layout of the design is
generated using the `gen-c` command.

```shell
cheby gen-c -i INPUT.cheby
```

Through the submap feature of Cheby, a design can reference another
design stored in a different file. In the header file generated, the
structure for the referenced design is not redefined, but imported
through an `include` directive, using the `DESIGN.h` name (without any
directory).  So it is expected that either all the headers are stored
in the same directory or that the include paths are specified to the
C compiler (using `-I` for example).

The generated header files use the standard integer types defined in
`<stdint.h>`, but without including `<stdint.h>`.  This is done on purpose so
that the file can still be used on systems that don't have `stdint.h`.  So
you need to include `stdint.h` before including the generated header files,
or to include an equivalent header file.

With the option `--c-style=arm`, the header generated follows more closely
the CMSIS style.

Inner blocks (like `block` or `repeat`) are represented by C `struct`.
If the option `prefix-struct` in extension `x-c-header` at the root is
set, the structure tag will be prefixed by the name of the root.
It avoids compiler errors if the name of the block is used in different
designs.  It is strongly recommended to set this attribute.

On a `block`, `x-c-header/name-prefix: false` omits that block's wrapper
`struct` and places its children directly in the parent structure.  This is
independent from `x-hdl/name-prefix`, which only affects HDL and documentation
names.

The `--bit-struct` option of `gen-c` adds C `struct`s also for bit fields within
registers. Note that bit-field structures depend on implementation-defined (i.e.
compiler and ABI-dependent) behavior. The order of bit fields may not be
respected. For more information, refer to C Spec C99 6.7.2.1-11.

It is also possible to generate a C program that checks the layout is the same
as the layout seen by Cheby.  This can be used as a consistency check.

```shell
cheby gen-c-check-layout -i INPUT.cheby
```
