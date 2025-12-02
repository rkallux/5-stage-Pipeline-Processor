#=========================================================================
# jalr
#=========================================================================

import random

# Fix the random seed so results are reproducible
random.seed(0xdeadbeef)

from pymtl3 import *
from lab2_proc.test.inst_utils import *

#-------------------------------------------------------------------------
# gen_basic_test
#-------------------------------------------------------------------------

def gen_basic_test():
  return """

    # Use r3 to track the control flow pattern
    addi  x3, x0, 0           # 0x0200
                              #
    lui x1,      %hi[label_a] # 0x0204
    addi x1, x1, %lo[label_a] # 0x0208
                              #
    nop                       # 0x020c
    nop                       # 0x0210
    nop                       # 0x0214
    nop                       # 0x0218
    nop                       # 0x021c
    nop                       # 0x0220
    nop                       # 0x0224
    nop                       # 0x0228
                              #
    jalr  x31, x1, 0          # 0x022c
    addi  x3, x3, 0b01        # 0x0230

    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop

  label_a:
    addi  x3, x3, 0b10

    # Check the link address
    csrw  proc2mngr, x31 > 0x0230

    # Only the second bit should be set if jump was taken
    csrw  proc2mngr, x3  > 0b10

  """

def gen_src_dep_test():
  return [
    gen_jalr_dep_test(5, 0),
    gen_jalr_dep_test(4, 0),
    gen_jalr_dep_test(3, 0),
    gen_jalr_dep_test(2, 0),
    gen_jalr_dep_test(1, 0),
    gen_jalr_dep_test(0, 0)

  ]

def gen_dest_dep_test():
  return [
    gen_jalr_dep_test(0, 5),
    gen_jalr_dep_test(0, 4),
    gen_jalr_dep_test(0, 3),
    gen_jalr_dep_test(0, 2),
    gen_jalr_dep_test(0, 1)

  ]

def gen_directed_test():

  return [

  # Small offsets
   gen_jalr_value_test(0),
   gen_jalr_value_test(3),
   gen_jalr_value_test(4),
   gen_jalr_value_test(8),
   gen_jalr_value_test(16),


  # Large offsets
   gen_jalr_value_test(1000),
   gen_jalr_value_test(10000),
   gen_jalr_value_test(250000),
  ]

def gen_random_test():

  asm_code = []
  for i in range(10):
    a = random.randint(0, 10)
    asm_code.append(gen_jalr_value_test(a))

  return asm_code

 
