#=========================================================================
# sw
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
    csrr x1, mngr2proc < 0x00002000
    csrr x2, mngr2proc < 0xdeadbeef
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    sw   x2, 0(x1)
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    lw   x3, 0(x1)
    csrw proc2mngr, x3 > 0xdeadbeef

    .data
    .word 0x01020304
  """

def gen_src0_dep_test():
  return [
  gen_sw_src_dep_test(0, 0, 0, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(4, 0, 4, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(3, 0, 8, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(2, 0, -4, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(1, 0, -12, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(0, 0, 16, 0x00002000, 0xdeadbeef)
  ]

def gen_src1_dep_test():
  return [
  gen_sw_src_dep_test(0, 5, 0, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(0, 4, 4, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(0, 3, 8, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(0, 2, -4, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(0, 1, -12, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(0, 0, 16, 0x00002000, 0xdeadbeef)
  ]

def gen_srcs_dep_test():
  return [
  gen_sw_src_dep_test(5, 0, 0, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(4, 1, 4, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(3, 2, 8, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(2, 3, -4, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(1, 4, -12, 0x00002000, 0xdeadbeef),
  gen_sw_src_dep_test(5, 0, 16, 0x00002000, 0xdeadbeef)
  ]

def gen_srcs_eq_dep_test():
  return [
  gen_sw_srcs_eq_dep_test(5, 0, 0x00002000),
  gen_sw_srcs_eq_dep_test(4, 0, 0x00002000),
  gen_sw_srcs_eq_dep_test(3, 0, 0x00002000),
  gen_sw_srcs_eq_dep_test(2, 0, 0x00002000),
  gen_sw_srcs_eq_dep_test(1, 0, 0x00002000),
  gen_sw_srcs_eq_dep_test(1, 0, 0x00002000)
  ]

def gen_addr_test():
  return [
    # Small offsets
    gen_sw_value_test(0, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(4, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(-8, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(12, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(-16, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(20, 0x00002000, 0xdeadbeef),

    # Large offsets
    gen_sw_value_test(1000, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(-2048, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(2047, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(-300, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(700, 0x00002000, 0xdeadbeef),
    gen_sw_value_test(80, 0x00002000, 0xdeadbeef) 
  ]


def gen_random_test():

  asm_code = []
  for i in range(100):

    a = random.randint(0,127)
    b = random.randint(0,127)

    base   = 0x2000 + (4*b)
    offset = 4*(a - b)
    result = random.randint(0,0xffffffff)

    asm_code.append( gen_sw_value_test(offset, base, result ) )

  return asm_code
