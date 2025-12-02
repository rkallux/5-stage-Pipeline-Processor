#=========================================================================
# mul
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
    csrr x1, mngr2proc < 5
    csrr x2, mngr2proc < 4
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    mul x3, x1, x2
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw proc2mngr, x3 > 20
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
  """

#-------------------------------------------------------------------------
# gen_dest_dep_test
#-------------------------------------------------------------------------

def gen_dest_dep_test():
  return [
    gen_rr_dest_dep_test( 5, "mul", 1, 2, 2 ),
    gen_rr_dest_dep_test( 4, "mul", 2, 3, 6 ),
    gen_rr_dest_dep_test( 3, "mul", 3, 4, 12 ),
    gen_rr_dest_dep_test( 2, "mul", -4, -5, 20),
    gen_rr_dest_dep_test( 1, "mul", 5, -6, -30 ),
    gen_rr_dest_dep_test( 0, "mul", -6, 7, -42),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_test
#-------------------------------------------------------------------------

def gen_src0_dep_test():
  return [
    gen_rr_src0_dep_test( 5, "mul",  7, 2,  14 ),
    gen_rr_src0_dep_test( 4, "mul",  8, 2,  16),
    gen_rr_src0_dep_test( 3, "mul",  9, 2, 18 ),
    gen_rr_src0_dep_test( 2, "mul", -10, -2, 20 ),
    gen_rr_src0_dep_test( 1, "mul", 11, -2, -22 ),
    gen_rr_src0_dep_test( 0, "mul", -12, 2, -24 ),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_test
#-------------------------------------------------------------------------

def gen_src1_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "mul", 1, 13, 13 ),
    gen_rr_src1_dep_test( 4, "mul", 2, 14, 28 ),
    gen_rr_src1_dep_test( 3, "mul", 3, 15, 45 ),
    gen_rr_src1_dep_test( 2, "mul", -4, -16, 64 ),
    gen_rr_src1_dep_test( 1, "mul", 5, -17, -85 ),
    gen_rr_src1_dep_test( 0, "mul", -6, 18, -108 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_test
#-------------------------------------------------------------------------

def gen_srcs_dep_test():
  return [
    gen_rr_srcs_dep_test( 5, "mul", 12, 2, 24 ),
    gen_rr_srcs_dep_test( 4, "mul", 13, 3, 39 ),
    gen_rr_srcs_dep_test( 3, "mul", 14, 4, 56 ),
    gen_rr_srcs_dep_test( 2, "mul", -15, -5, 75 ),
    gen_rr_srcs_dep_test( 1, "mul", 16, -6, -96 ),
    gen_rr_srcs_dep_test( 0, "mul", -17, 7, -119 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rr_src0_eq_dest_test("mul",   3,     4,    12),
    gen_rr_src1_eq_dest_test("mul", 100,     2,   200),
    gen_rr_src0_eq_src1_test("mul",  -10,   100),     
    gen_rr_srcs_eq_dest_test("mul",  -10,   100),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [

        # --- zero cases ---
        gen_rr_value_test("mul",    0,     0,     0),        # 0 * 0
        gen_rr_value_test("mul",   42,     0,     0),        # pos * 0
        gen_rr_value_test("mul",    0,   -42,     0),        # 0 * neg

        # --- identity cases ---
        gen_rr_value_test("mul",    1,   123,   123),        # 1 * x
        gen_rr_value_test("mul",   -1,   123,  -123),        # -1 * x
        gen_rr_value_test("mul",   -1,    -1,     1),        # -1 * -1

        # --- overflow cases ---
        gen_rr_value_test("mul", 50000, 50000,   (50000*50000) & 0xffffffff),
        gen_rr_value_test("mul", -50000, 50000, (-50000*50000) & 0xffffffff),
        gen_rr_value_test("mul", 0x7fffffff, 2,  (0x7fffffff*2) & 0xffffffff),
        gen_rr_value_test("mul", 0x80000000, -1, (0x80000000*-1) & 0xffffffff), # INT_MIN * -1

        # --- pos-pos ---
        gen_rr_value_test("mul",   3,     4,    12),
        gen_rr_value_test("mul", 100,     2,   200),

        # --- pos-neg ---
        gen_rr_value_test("mul",   7,    -2,   -14),
        gen_rr_value_test("mul",  50,   -3,  -150),

        # --- neg-neg ---
        gen_rr_value_test("mul",  -5,    -6,    30),
        gen_rr_value_test("mul", -12,   -11,   132),
    ]

#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src0 = b32( random.randint(0,0xffffffff) )
    src1 = b32( random.randint(0,0xffffffff) )
    dest = src0 * src1
    asm_code.append( gen_rr_value_test( "mul", src0.uint(), src1.uint(), dest.uint() ) )
  return asm_code
