# Generating constants file

In order to write testbench, you can generate an include file that
defines the address of the registers, the offset and a mask for each fields.

```shell
cheby gen-consts --consts-style=STYLE -i INPUT.cheby
```

The `STYLE` can be either `h`, `matlab`, `matlab-struct`, `python`, `sv`,
`tcl`, `verilog` (the default), `vhdl`, `vhdl-ohwr`, or `vhdl-orig`. For vhdl the addresses and the offsets are
integers, and the mask is not generated (as it would often overflow the integer
range).

For the vhdl styles, a `Natural` value cannot exceed 2<sup>31</sup>-1, which is the upper
bound guaranteed for the VHDL integer type. A constant that is too large for a
`Natural` (for example the address of a register in a map based at address
`0x80000000`) is generated as a `std_logic_vector` instead, and an `_SLV`
suffix is added to its name, so that a name always denotes the same type. Such
constants match the byte-address width of the memory map, so that they can be
directly assigned to an address signal. Constants that fit in a `Natural` are
unchanged.

The limit above is the 32-bit one, which is what most tools implement. For a
tool that implements the vhdl-2019 64-bit integer, use:

```shell
cheby gen-consts --consts-style=vhdl --consts-integer-width=64 -i INPUT.cheby
```

A 64-bit `Natural` can hold any address of a memory map, so no `_SLV` constant
is generated in that case.

The `matlab-struct` style groups the constants in a hierarchical structure
instead of generating individual constants.

The generated file starts with a comment header; use `--header` or
`--no-header` to control it (see
[Generated file header](../command-line.md#generated-file-header)).

Constants available in generated files are:

* For modules:
    * `<HNAME>_SIZE`: Size
    * `ADDR_<HNAME>`: Address
    * `ADDR_MASK_<HNAME>`: Relative address mask (bits of the address relevant to that specific module)
    * `ADDR_FMASK_<HNAME>`: Final address mask
* For registers:
    * `ADDR_<HNAME>`: Address
    * `<HNAME>_PRESET`: Preset value where applicable
* For bitfields:
    * `ADDR_<HNAME>`: Address (same as parent register address)
    * `<HNAME>_WIDTH`: Width (in bits)
    * `<HNAME>_OFFSET`: Offset (in bits)
    * `<HNAME>`: Bitmask
    * `<HNAME>_PRESET`: Preset value where applicable
