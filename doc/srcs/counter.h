#ifndef __CHEBY__COUNTER__H__
#define __CHEBY__COUNTER__H__

#define COUNTER_SIZE 12 /* 0xc */

/* Counter control */
#define COUNTER_CONTROL 0x0UL
#define COUNTER_CONTROL_ENABLE 0x1UL
#define COUNTER_CONTROL_ENABLE_MASK 0x1UL
#define COUNTER_CONTROL_ENABLE_SHIFT 0

/* REG value */
#define COUNTER_VALUE 0x4UL

/* REG counter */
#define COUNTER_COUNTER 0x8UL

#ifndef __ASSEMBLER__
struct counter {
  /* [0x0]: REG (rw) Counter control */
  uint32_t control;

  /* [0x4]: REG (rw) */
  uint32_t value;

  /* [0x8]: REG (ro) */
  uint32_t counter;
};
#endif /* !__ASSEMBLER__*/

#endif /* __CHEBY__COUNTER__H__ */
