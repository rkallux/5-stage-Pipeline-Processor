#=========================================================================
# jal
#=========================================================================

import random
from pymtl3 import *
from lab2_proc.test.inst_utils import *

# Fix the random seed so results are reproducible
random.seed(0xdeadbeef)

#-------------------------------------------------------------------------
# gen_basic_test
#-------------------------------------------------------------------------

def gen_basic_test():
  return """

    # Use r3 to track the control flow pattern
    addi  x3, x0, 0     # 0x0200
                        #
    nop                 # 0x0204
    nop                 # 0x0208
    nop                 # 0x020c
    nop                 # 0x0210
    nop                 # 0x0214
    nop                 # 0x0218
    nop                 # 0x021c
    nop                 # 0x0220
                        #
    jal   x1, label_a   # 0x0224
    addi  x3, x3, 0b01  # 0x0228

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
    csrw  proc2mngr, x1 > 0x0228

    # Only the second bit should be set if jump was taken
    csrw  proc2mngr, x3 > 0b10

  """

def gen_dep_test():
  return [
    gen_jal_dep_test(5),
    gen_jal_dep_test(4),
    gen_jal_dep_test(3),
    gen_jal_dep_test(2),
    gen_jal_dep_test(1),
    gen_jal_dep_test(0)
  ]

def gen_directed_test():

  return [

  # Small offsets
   gen_jal_value_test(0),
   gen_jal_value_test(3),
   gen_jal_value_test(4),
   gen_jal_value_test(8),
   gen_jal_value_test(16),


  # Large offsets
   gen_jal_value_test(1000),
   gen_jal_value_test(10000),
   gen_jal_value_test(250000),
  ]

def gen_random_test():

  asm_code = []
  for i in range(25):
    a = random.randint(0, 15000)
    asm_code.append(gen_jal_value_test(a))

  return asm_code


