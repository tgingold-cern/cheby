# Gena to Cheby Conversion

This page documents how gena/cheburashka files are translated to Cheby
(see [Gena Compatibility](../compatibility/gena.md)).

In the tables below, *ignored* means the attribute is dropped during the
conversion.

## memory-map (root node)

Converted to `memory-map`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `mem-map-access-mode`       | allows `A24/D8`, `A24/D16`, `A32/D32`          |
| `area-depth`                | `size`                                         |
| `map-version`               | `x-cern-info.map-version`                      |
| `ident-code`                | `x-cern-info.ident_code`                       |
| `gen.library`               | `x_gena.gen.vhdl-library`                      |
| `gen.no-creg-mux-dff`       | *ignored*                                      |
| `gen.no-reg-mux-dff`        | *ignored*                                      |
| `gen.no-mem-mux-dff`        | *ignored*                                      |
| `gen.dsp`                   | *ignored*                                      |
| `gen.split-address`         | modifies the bus name                          |
| `gen.error=on`              | modifies the bus name                          |
| `gen.include`               | *ignored*                                      |
| `driver-name`               | `x-driver-edge.driver_name`                    |
| `equipment-code`            | `x-driver-edge.equipment-code`                 |
| `note`                      | `note`                                         |
| `module-type`               | `x-driver-edge.module-type`                    |
| `semantic-mem-map-version`  | `x-cern-info.semantic-mem-map-version`         |
| `vme-base-addr`             | `x-driver-edge.vme-base-addr`                  |
| `vme-base-address`          | *ignored*                                      |

## memory-map.constant-value

*Ignored.*

## memory-map.fesa-class-properties

*Ignored.*

## memory-map.register-data

Converted to `reg`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `access-mode`               | `access` (`ro`, `rw` or `wo`); `rmw` → `x_gena.type=rmw` |
| `address`                   | `address`                                      |
| `element-width`             | `width`                                        |
| `bit-encoding`              | `type` (`unsigned`, `signed` or `float`)       |
| `note`                      | `note`                                         |
| `auto-clear`                | `x_gena.auto-clear`                            |
| `preset`                    | `x_gena.preset`                                |
| `gen.write-strobe`          | `x_gena.gen.write-strobe`                      |
| `gen.srff`                  | `x_gena.gen.srff`                              |
| `gen.bus-out`               | `x_gena.gen.bus-out`                           |
| `gen.no-split`              | `x_gena.gen.no-split`                          |
| `gen.ext-creg`              | `x_gena.gen.ext-creg`                          |
| `gen.ext-acm`               | `x_gena.gen.ext-acm`                           |
| `gen.ignore`                | `x_gena.gen.ignore`                            |
| `gen.read-strobe`           | `x_gena.gen.read-strobe`                       |
| `gen.resize`                | `x_gena.gen.resize`                            |
| `gen.mux`                   | `x_gena.gen.mux`                               |
| `code-generation-rule`      | `Fesa` → `x-fesa.generate=True`, `HW` → `x-driver.generate=True` (the default being `True`) |
| `persistence`               | `x-fesa.persistence`                           |
| `max-val`                   | *ignored*                                      |
| `min-val`                   | *ignored*                                      |
| `unit`                      | *ignored*                                      |
| `read-conversion-factor`    | `x-conversions.read`                           |
| `write-conversion-factor`   | `x-conversions.write`                          |

## code-field

The following are converted to `x_gena.code-field`:

* `memory-map.register-data.code-field`
* `memory-map.register-data.sub-reg.code-field`
* `memory-map.register-data.bit-field.code-field`

| Gena    | Cheby  |
| ------- | ------ |
| `name`  | `name` |
| `code`  | `code` |

## memory-map.register-data.bit-field-data

Converted to `field`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `bit-preset`                | `preset`                                       |
| `bit`                       | `range`                                        |
| `autoclear`                 | `x_gena.auto-clear`                            |
| `gen.ext-codes`             | `x_gena.gen.ext-codes`                         |
| `alarm-level`               | `x-fesa.alarm-level`                           |

## memory-map.register-data.sub-reg

Converted to `field`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `range`                     | `range`                                        |
| `sub-reg-preset-mask`       | `preset`                                       |
| `auto-clear-mask`           | `x_gena.auto-clear`                            |
| `gen.ext-codes`             | `x_gena.gen.ext-codes`                         |
| `gen.ignore`                | `x_gena.gen.ignore`                            |
| `unit`                      | *ignored*                                      |
| `read-conversion-factor`    | *ignored*                                      |
| `write-conversion-factor`   | *ignored*                                      |
| `constant-value`            | *ignored*                                      |

## memory-map.memory-data

Converted to `array`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`, `reg.name`                             |
| `access-mode`               | `reg.access`                                   |
| `address`                   | `address`                                      |
| `element-width`             | `repeat` (/ `reg.width`)                       |
| `element-depth`             | `reg.width`                                    |
| `persistence`               | *ignored*                                      |
| `note`                      | `note`                                         |

### memory-map.memory-data.memory-channel

Converted to `x_gena.memory-channel`, with the attributes:

* `name`
* `description`
* `acq-base-freq`
* `acq-width`
* `buffer-alignment`
* `channel-select-code`
* `ors-definition`
* `note`
* `comment`
* `comment-encoding`

### memory-map.memory-data.memory-channel.memory-buffer

Converted to `memory-buffer`, with the attributes:

* `name`
* `description`
* `buffer-type`
* `buffer-select-code`
* `read-conversion-factor`
* `write-conversion-factor`
* `unit`
* `bit-encoding`
* `note`
* `comment`
* `comment-encoding`

### memory-map.memory-data.memory-channel.memory-buffer.bit-field-data

Converted to `bit-field-data`, with the attributes:

* `name`
* `bit`
* `description`
* `comment`
* `comment-encoding`

## memory-map.area

Converted to `block`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `address`                   | `address`                                      |
| `element-depth`             | `size`                                         |
| `is-reserved`               | `x_gena.reserved`                              |
| `note`                      | `note`                                         |
| `gen.ext-area`              | `x_gena.gen.ext-area`                          |
| `gen.no-creg-mux-dff`       | *ignored*                                      |
| `gen.no-reg-mux-dff`        | *ignored*                                      |
| `gen.no-mem-mux-dff`        | *ignored*                                      |
| `gen.ext-creg`              | *ignored*                                      |
| `persistence`               | *ignored*                                      |

## memory-map.submap

Converted to `submap`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `address`                   | `address`                                      |
| `filename`                  | `filename` (replacing the extension with `.cheby`) |
| `gen.include`               | `x_gena.gen.include=include`                   |
| `gen.include=ext`           | `x_gena.gen.include=external`                  |
| `gen.include=int`           | `x_gena.gen.include=internal`                  |
| `gen.include=generate`      | `x_gena.gen.include=internal`                  |
| `gen.no-creg-mux-dff`       | *ignored*                                      |
| `gen.no-reg-mux-dff`        | *ignored*                                      |
| `gen.no-mem-mux-dff`        | *ignored*                                      |
| `gen.generate`              | `generate`                                     |
| `ro2wo`                     | *ignored*                                      |
| `access-mode-flip`          | *ignored*                                      |
