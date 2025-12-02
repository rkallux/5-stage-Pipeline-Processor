#=========================================================================
# slli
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
    csrr x1, mngr2proc < 0x80008000
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    slli x3, x1, 0x03
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw proc2mngr, x3 > 0x00040000
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
  """

def gen_dest_dep_test():
  return [
    gen_rimm_dest_dep_test( 5, "slli", 1, 1, 2 ),
    gen_rimm_dest_dep_test( 4, "slli", 2, 1, 4 ),
    gen_rimm_dest_dep_test( 3, "slli", 7, 3, 56 ),
    gen_rimm_dest_dep_test( 2, "slli", -5, 2, -20 ),
    gen_rimm_dest_dep_test( 1, "slli", 2, 7, 256 ),
    gen_rimm_dest_dep_test( 0, "slli", -3, 4, -48 ),
  ]

#-------------------------------------------------------------------------
# gen_src_dep_test
#-------------------------------------------------------------------------

def gen_src_dep_test():
  return [
    gen_rimm_dest_dep_test( 5, "slli", 10, 2, 40 ),
    gen_rimm_dest_dep_test( 4, "slli", 3, 4, 48),
    gen_rimm_dest_dep_test( 3, "slli",  -1, 2, -4 ),
    gen_rimm_dest_dep_test( 2, "slli", 5, 2, 20 ),
    gen_rimm_dest_dep_test( 1, "slli", -3, 1, -6 ),
    gen_rimm_dest_dep_test( 0, "slli", 20, 3, 160 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rimm_src_eq_dest_test( "slli", 15, 1, 30 ),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [
      # --- shift sign bit (neg -> pos) ---
      gen_rimm_value_test("slli", 0x80000000, 1, 0x00000000),  # MSB shifted out -> 0
      gen_rimm_value_test("slli", 0xffffffff, 1, 0xfffffffe),  # -1 << 1 -> 0xfffffffe

      # --- zero input ---
      gen_rimm_value_test("slli", 0x00000000, 0, 0x00000000),  # 0 << 0
      gen_rimm_value_test("slli", 0x00000000, 5, 0x00000000),  # 0 << 5

      # --- clear top bits ---
      gen_rimm_value_test("slli", 0x0000ffff, 16, 0xffff0000),  # lower half moves up
      gen_rimm_value_test("slli", 0x0fffffff, 4, 0xfffffff0),  # top bits cleared

      # --- small positives ---
      gen_rimm_value_test("slli", 0x00000001, 1, 0x00000002),  # 1 << 1 = 2
      gen_rimm_value_test("slli", 0x00000003, 1, 0x00000006),  # 3 << 1 = 6
      gen_rimm_value_test("slli", 0x0000000f, 2, 0x0000003c),  # 15 << 2 = 60
    ]


#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src  = b32( random.randint(0,0xffffffff) )
    imm  = b12( random.randint(0,0x1f) )
    dest = b32((src.uint() << imm.uint()) & 0xffffffff)
    asm_code.append( gen_rimm_value_test( "slli", src.uint(), imm.uint(), dest.uint() ) )
  return asm_code
