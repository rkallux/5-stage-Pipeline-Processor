#=========================================================================
# sub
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
    sub x3, x1, x2
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw proc2mngr, x3 > 1
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
  """
# -------------------------------------------------------------------------
# gen_dest_dep_test
# -------------------------------------------------------------------------

def gen_dest_dep_test():
  return [
    gen_rr_dest_dep_test( 5, "sub", 1, 1, 0 ),
    gen_rr_dest_dep_test( 4, "sub", 2, 1, 1 ),
    gen_rr_dest_dep_test( 3, "sub", 3, 1, 2),
    gen_rr_dest_dep_test( 2, "sub", 4, 1, 3 ),
    gen_rr_dest_dep_test( 1, "sub", 5, 1, 4 ),
    gen_rr_dest_dep_test( 0, "sub", 6, 1, 5 ),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_test
#-------------------------------------------------------------------------

def gen_src0_dep_test():
  return [
    gen_rr_src0_dep_test( 5, "sub",  7, 1,  6 ),
    gen_rr_src0_dep_test( 4, "sub",  8, 1,  7 ),
    gen_rr_src0_dep_test( 3, "sub",  9, 1, 8 ),
    gen_rr_src0_dep_test( 2, "sub", 10, 1, 9 ),
    gen_rr_src0_dep_test( 1, "sub", 11, 1, 10 ),
    gen_rr_src0_dep_test( 0, "sub", 12, 1, 11 ),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_test
#-------------------------------------------------------------------------

def gen_src1_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "sub", 1, 13, -12 ),
    gen_rr_src1_dep_test( 4, "sub", 1, 14, -13 ),
    gen_rr_src1_dep_test( 3, "sub", 1, 15, -14 ),
    gen_rr_src1_dep_test( 2, "sub", 1, 16, -15 ),
    gen_rr_src1_dep_test( 1, "sub", 1, 17, -16 ),
    gen_rr_src1_dep_test( 0, "sub", 1, 18, -17 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_test
#-------------------------------------------------------------------------

def gen_srcs_dep_test():
  return [
    gen_rr_srcs_dep_test( 5, "sub", 12, 2, 10 ),
    gen_rr_srcs_dep_test( 4, "sub", 13, 3, 10 ),
    gen_rr_srcs_dep_test( 3, "sub", 14, 4, 10 ),
    gen_rr_srcs_dep_test( 2, "sub", 15, 5, 10 ),
    gen_rr_srcs_dep_test( 1, "sub", 16, 6, 10 ),
    gen_rr_srcs_dep_test( 0, "sub", 17, 7, 10 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rr_src0_eq_dest_test("sub",   15,    7,    8),    # pos - pos
    gen_rr_src1_eq_dest_test("sub",   20,   -5,   25),    # pos - neg
    gen_rr_src0_eq_src1_test("sub",  -10,   0),           # neg - neg
    gen_rr_srcs_eq_dest_test("sub",  -10,   0),    # neg - pos
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [
        # --- basic cases ---
        gen_rr_value_test("sub",   15,    7,    8),    # pos - pos
        gen_rr_value_test("sub",   20,   -5,   25),    # pos - neg
        gen_rr_value_test("sub",  -10,   -3,   -7),    # neg - neg
        gen_rr_value_test("sub",   -8,    6,  -14),    # neg - pos

        # --- zero cases ---
        gen_rr_value_test("sub",    0,    0,    0),    # 0 - 0
        gen_rr_value_test("sub",   42,    0,   42),    # x - 0
        gen_rr_value_test("sub",    0,   42,  -42),    # 0 - x

        # --- symmetry check ---
        gen_rr_value_test("sub",  1000,    1,   999),  # large - small
        gen_rr_value_test("sub",     1, 1000,  -999),  # small - large

        # --- negative with zero ---
        gen_rr_value_test("sub",   -5,    0,   -5),
        gen_rr_value_test("sub",    0,   -5,    5),

        # --- edge of 32-bit range ---
        gen_rr_value_test("sub",  0x7fffffff,  1,   0x7fffffff - 1),  # INT_MAX - 1
        gen_rr_value_test("sub",  0x80000000,  1,  -2147483649 & 0xffffffff),  # INT_MIN - 1 (wrap)
        gen_rr_value_test("sub",  0x80000000, -1,  -2147483647),       # INT_MIN - (-1)

        # --- tricky negatives ---
        gen_rr_value_test("sub",  -1000, -2000,  1000),
        gen_rr_value_test("sub",  -2000, -1000, -1000),
        gen_rr_value_test("sub",  -123456, 123456, -246912),
    ]


#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src0 = b32( random.randint(0,0xffffffff) )
    src1 = b32( random.randint(0,0xffffffff) )
    dest = src0 - src1
    asm_code.append( gen_rr_value_test( "sub", src0.uint(), src1.uint(), dest.uint() ) )
  return asm_code

