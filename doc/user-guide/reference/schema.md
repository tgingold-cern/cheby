# Cheby File Format Schema

This is a semi-formal description of the Cheby file format.  It is not
formal because most of the semantic is described in English.

The purpose of the Cheby format is to describe the memory map of a device,
down to the bit.  From this file, it is possible to derive source files like
a C header file representing this memory map, a VHDL file decoding the
memory map, etc.  Some tools may require additional information that aren't
described in this core document; but the file format supports extensions.

The structure of the file is compatible with both YAML and XML: it is
a tree, each node is a set of name-value tuple.  The name is a string
(letters, digits, `-` and `_`), the value can be a number, a string, a
node, or a list of nodes.  In the Cheby format, the type of the value
for a tuple is fixed.

It is possible to add extensions to the description, using a node name
that starts with `x-`.  The extension to support Cheburashka
particularities is `x-gena` (`x_gena` is also accepted for compatibility).

## Some definitions

A **bit** is the smallest unit of data and is either 0 or 1.
A **byte** is a group of bits that constitutes the storage unit; the processor
reads and writes data per byte or group of bits.
A **word** is the common group of bytes that could be efficiently handled by
the processor.
An **address** is a number that identifies a particular byte in the memory.

The physical data representation is defined by the following parameters.  Not
all combinations need to be supported.

* `byte_size`: number of bits per byte (always 8).  Addresses unit is the byte.
* `bit_endianness`: how bits are numbered in a byte/word (always LE)
* `word_size`: number of bytes per word (default is 4; {1, 2, 4, 8} might be
  supported)
* `byte_endianness`: the order of bytes in a word (BE by default)
* `word_endianness`: the order of word in long/very long words (same as
  `byte_endianness` is only supported).

## Lexical definitions

A number is represented either in decimal or in hexadecimal with the
`0x` prefix:

```text
number ::= [0-9]+ | 0x[0-9a-fA-F]+
```

An address is either a number or the string `next`.  `next` means the
following aligned address:

```text
address ::= number | "next"
```

A boolean is either the string true or false (the first letter can be in upper
case):

```text
boolean ::= True | true | False | false
```

The type of a tuple is one of the above basic type, a list, or a node:

```text
type ::= number | address | boolean | list | node
```

A list is represented by choices separated by `|` within curly braces (non
meta-character are within single quotes):

```text
list ::= '{' type { '|' type } '}'
```

## Root node

The root node starts the description of the memory map.  The name of the root
node is `memory-map`, there is only one root node, and it has these attributes:

`bus`: *string*
:   Define the physical interface for the memory map as well as the physical
    representation of data.  Must be one of:

    * `apb-32`: APB bus using 32 bit words.
    * `avalon-lite-32`: Avalon bus using 32 bit words.
    * `axi4-lite-32`: AXI4 lite bus using 32 bit words.
    * `cern-be-vme-SZ`, `cern-be-vme-split-SZ`, `cern-be-vme-err-SZ`,
      `cern-be-vme-err-split-SZ`: CERN-BE specific VME-like interface, using
      `SZ` (8, 16 or 32) bit words stored in big-endian.
    * `simple-32`: simple strobe/ack bus using 32 bit words.
    * `wb-32-be`, `wb-16-be`, `wb-32-le`, `wb-16-le`, `wb-32`, `wb-16`:
      Wishbone bus using 32 or 16 bit words, stored in big-endian (`-be`, the
      default) or little-endian (`-le`).

    See [the bus attribute](../file-format.md#header) for details.

`word-endian`
:   Define the endianness of register longer than one word.
    The default value is defined by the bus (big-endian for `cern-be-vme` and
    `wb-*-be`, little-endian for `wb-*-le`, `apb-32`, `avalon-lite-32`,
    `axi4-lite-32` and `simple-32`), but can be
    overridden by this attribute.  The value can be: `little`, `big` or
    `none`.  `none` means that no register can be longer than a word.

`name`: *string*
:   Identifier that names the memory map.  Names must be unique at the same level.

`comment`: *string*
:   Short string (should fit on one line) that describes the map.  This is
    inserted in generated code as a comment.

`description`: *string*
:   Longer text that explains the purpose of the map.

`note`: *string*
:   Additional text note.  Deprecated: use `description`.

`size`: *number*
:   Optional number of bytes of the memory map.

`children`: `{ reg | block | submap | memory | repeat | array }` or `{ address-space }`
:   Content of a memory map.  Either all the children are `address-space`
    nodes, or none of them is.

!!! info "Compatibility"
    `name` corresponds to wbgen prefix.

!!! todo "TODO"
    * constants
    * configuration values for FESA.

## reg

A register either regroup several fields or is defined
directly. Contrary to fields, a register is addressable.

`name`: *string*<br>`comment`: *string*<br>`description`: *string*<br>`note`: *string*
:   Like for the root node but applied on a register.

`width`: *number*
:   Number of bits for this register (required).  One of 8, 16, 32, 64
    or 128.

`type`: *string*
:   The content of a register is either defined by its fields, or by its type.
    They are exclusive.
    One of: `unsigned` (default), `signed`, or `float`.
    Together with `width`, this specifies how to interpret the bits pattern in
    the absence of fields.

`access`: *string*
:   Access mode from the SW point of view (required).  One of:

    * `rw`: register can be written or read.
    * `ro`: register can only be read. Values read can be different (e.g. a
      status)
    * `wo`: register can only be written.

    Rationale: If we try to express the semantic of a register more
    closely (like rw1c), it becomes difficult to express all the
    possibilities.  So better to stay with this minimal set.  Semantics can
    be refined by an hdl attribute.  A constant register is described with
    the `constant` attribute or with the `const` type of `x-hdl`.

`preset`: *number*
:   Value of the register after reset, for a register without fields.

`constant`: *string*
:   The register is constant and its value comes from the root: one of
    `ident`, `memmap-version` (from `x-map-info`), `map-version` (from
    `x-gena`) or `version` (deprecated root `version`).  Cannot be used
    together with `preset`.

    Rationale: In wbgen access is defined per field.  However, as only
    registers are addressable from a software point of view only registers
    have access mode.

`address`: *address*
:   Register addresses must not overlap, except if one register is `ro`
    and the other is `wo`.  This is needed to describe existing devices
    (like wb i2c master), but this practice is deprecated.  HDL generators
    don't need to support overlap.

`children`: `{ field }`
:   Fields of the register.

!!! info "Compatibility"
    In wbgen, a register is always composed of fields.  But when a register is
    a single data this simply adds an extra layer of name.

!!! todo "TODO"
    'register type' to be instantiated ?

!!! note
    Array of fields have been excluded as useless and difficult to be
    represented in C.

## field

A field represent the smallest described data. It is a sequence of bits.

`name`: *string*<br>`description`: *string*<br>`comment`: *string*<br>`note`: *string*
:   Like for the root node but applied on a field.

`range`: *string*
:   Bits used by the field in the register.  Either a number for a 1 bit field,
    or a range `HI-LO` (`HI` and `LO` being numbers) for a multi-bit field.

`preset`: *number*
:   Default value at reset

`type`: *string*
:   `unsigned` or `signed`; the default is the type of the register.

Overlapping fields in a register are not allowed.
By default, sub-word write accesses are not supported: all fields of a word
are read or written at the same time (see `x-hdl/wmask` for byte writes).

!!! todo "TODO"
    enum: give a name to some or all the values [FIXME: how to share enum
    between fields; create a enum node ? reference enums ? describe enums.
    TODO: to be refined, keep Cheburashka codefields for now]

!!! info "Compatibility"
    Fields correspond to subreg in Cheburashka.

## block

A block regroups declarations.

`name`: *string*<br>`description`: *string*<br>`comment`: *string*<br>`note`: *string*
:   If several blocks have the same name, they are considered as the same
    logical block; and only the first one can have a description and a comment
    [TO BE REFINED]

`address`: *address*
:   Address of the block.

`align`: *boolean*
:   If set to false, then doesn't enforce any restriction on size and
    alignment. The default value is true.

`size`: *number*
:   Number of bytes for that block. Must be large enough to contain all
    the children.

`children`: `{ reg | block | submap | memory | repeat | array }`
:   Content of the block.

## submap

A submap allows to import a memory map from an external file.
A generic submap doesn't have any external file and just specifies a range of
address that are decoded and handled externally through a bus.

`name`: *string*<br>`description`: *string*<br>`comment`: *string*<br>`note`: *string*
:   Like for the root node but applied on a submap.

`address`: *address*
:   Address of the submap.

`align`: *boolean*
:   If set to false, then doesn't enforce any restriction on size and
    alignment. The default value is true.  Only allowed for an included
    submap.

`filename`: *string*
:   Relative cheby filename to be imported.
    If not specified, the submap is a generic submap, and both size and
    interface have to be specified.

`include`: *boolean*
:   Only with `filename`.  If true, the submap is directly included in the
    map; otherwise a bus interface is generated.

`interface`: *string*
:   For a generic submap, this specifies the bus (same values as in the
    header, plus `sram`).  It cannot be set when `filename` is given (the
    deprecated value `include` is still accepted and means `include: true`).

`size`: *number*
:   Number of bytes for that submap.  Required for a generic submap, and not
    allowed when `filename` is given (the size is then the size of the
    imported map).

!!! info "Compatibility"
    There are two features in Cheburashka:

    * area: group of registers
        * size must be a power of 2 (to simplify the decoding)
        * address is aligned to a multiple of its size
        * can be empty (just create an interface)
        * can be reserved (in that case the slave doesn't respond to any
          access to that area).
    * submap: special case of area, but content is described in a separate
      file

    Blocks could be used to implement fifo from wbgen:

    * add specific attributes for hdl generation
    * no support for 'optional' and 'reset'.

## array

!!! warning "Deprecated"
    Use [memory](#memory) or [repeat](#repeat).

An array is a repetition of a structure.  They are considered to be important
enough to deserve a specific name (and not an attribute of a block).

`name`: *string*<br>`description`: *string*<br>`comment`: *string*<br>`note`: *string*
:   Like for the root node but applied on an array.

`address`: *address*
:   Address of the array.

`align`: *boolean*
:   If set to false, then doesn't enforce any restriction on size and
    alignment. The default value is true.

`repeat`: *number*
:   Number of element in the array.  Expected to be a power of 2 for a memory.

`size`: *number*
:   Number of bytes for the array. Must be large enough to contain all
    the children.

`children`: `{ reg | block | array }`
:   Content of each element of the array.

!!! note
    Memories are represented as arrays that must be aligned.

!!! info "Compatibility"
    Compared to wbgen, the following features of memories are not supported:

    * `wrap_bits`
    * `byte_select`
    * `width /= 32`

## memory

Describe a RAM or a ROM.

`name`: *string*<br>`description`: *string*<br>`comment`: *string*<br>`note`: *string*
:   Like for the root node but applied on a memory.

`address`: *address*
:   Address of the memory.

`memsize`: *number*
:   Number of bytes.  Expected to be a power of 2 for a memory.

`memdepth`: *number*
:   Number of elements, as an alternative to `memsize`.

`interface`: *string*
:   If present, the memory is not instantiated but accessed through a bus
    of that type (same values as for a submap).

`children`: `reg`
:   The register describing one element of the memory.

## repeat

Repetition of a structure.  They are considered to be important
enough to deserve a specific name (and not an attribute of a block).

`name`: *string*<br>`description`: *string*<br>`comment`: *string*<br>`note`: *string*
:   Like for the root node but applied on a repeat.

`address`: *address*
:   Address of the repeat.

`count`: *number*
:   Number of repetitions.

`align`: *boolean*
:   If set to false, then doesn't enforce any restriction on size and
    alignment. The default value is true.

`size`: *number*
:   Optional number of bytes for the repetition. Must be large enough to
    contain all the children.

`children`: `{ reg | block | submap | memory | repeat | array }`
:   Content of each repetition.

## address-space

An address space describes one of several independent address ranges of a
device (for example the PCI BARs).  Address spaces can only be children of
the root, and then all the children of the root must be address spaces.

`name`: *string*<br>`description`: *string*<br>`comment`: *string*
:   Like for the root node but applied on an address space.

`size`: *number*
:   Optional number of bytes of the address space.

`children`: `{ reg | block | submap | memory | repeat | array }`
:   Content of the address space.

## Annex: references

* Cheburashka: <https://wikis.cern.ch/display/BERF/Cheburashka+Documentation>
* Gena: <https://wikis.cern.ch/display/BERF/Gena>
* wbgen: <https://www.ohwr.org/projects/wishbone-gen/wiki/wbgen2-documentation>
