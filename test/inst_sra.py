#=========================================================================
# sra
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
    csrr x1, mngr2proc < 0x00008000
    csrr x2, mngr2proc < 0x00000003
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    sra x3, x1, x2
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw proc2mngr, x3 > 0x00001000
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
    gen_rr_dest_dep_test( 5, "sra", 4, 1, 2 ),
    gen_rr_dest_dep_test( 4, "sra", 24, 2, 6 ),
    gen_rr_dest_dep_test( 3, "sra", 200, 3, 25 ),
    gen_rr_dest_dep_test( 2, "sra", -40, 2, -10 ),
    gen_rr_dest_dep_test( 1, "sra", 8, 3, 1 ),
    gen_rr_dest_dep_test( 0, "sra", 6, 1, 3 ),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_test
#-------------------------------------------------------------------------

def gen_src0_dep_test():
  return [
    gen_rr_src0_dep_test( 5, "sra",  2, 1,  1 ),
    gen_rr_src0_dep_test( 4, "sra",  10, 1,  5 ),
    gen_rr_src0_dep_test( 3, "sra",  -12, 2, -3 ),
    gen_rr_src0_dep_test( 2, "sra", -2, 1, -1 ),
    gen_rr_src0_dep_test( 1, "sra", 600, 3, 75 ),
    gen_rr_src0_dep_test( 0, "sra", -32, 3, -4 ),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_test
#-------------------------------------------------------------------------

def gen_src1_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "sra", 4, 1, 2 ),
    gen_rr_src1_dep_test( 4, "sra",  10, 1,  5 ),
    gen_rr_src1_dep_test( 3, "sra", 200, 3, 25 ),
    gen_rr_src1_dep_test( 2, "sra", -2, 1, -1 ),
    gen_rr_src1_dep_test( 1, "sra", 8, 3, 1 ),
    gen_rr_src1_dep_test( 0, "sra", -32, 3, -4 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_test
#-------------------------------------------------------------------------

def gen_srcs_dep_test():
  return [
    gen_rr_srcs_dep_test( 5, "sra",  2, 1,  1 ),
    gen_rr_srcs_dep_test( 4, "sra",  10, 1,  5 ),
    gen_rr_srcs_dep_test( 3, "sra",  -12, 2, -3 ),
    gen_rr_srcs_dep_test( 2, "sra", -2, 1, -1 ),
    gen_rr_srcs_dep_test( 1, "sra", 600, 3, 75 ),
    gen_rr_srcs_dep_test( 0, "sra", -32, 3, -4 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rr_src0_eq_dest_test("sra",   14,     1,    7),
    gen_rr_src0_eq_dest_test("sra",   -92,    2,   -23),
    gen_rr_src1_eq_dest_test("sra", 15,     2,   3),
    gen_rr_src0_eq_src1_test("sra",  4,   0),     
    gen_rr_srcs_eq_dest_test("sra",  2,   0),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [

        # --- shift = 0 ---
        gen_rr_value_test("sra",     1,   0,     1),        # small pos
        gen_rr_value_test("sra",    -1,   0,    -1),        # -1 stays -1
        gen_rr_value_test("sra", 0x7fffffff, 0,  0x7fffffff), # INT_MAX
        gen_rr_value_test("sra", 0x80000000, 0, -2147483648), # INT_MIN

        # --- positive numbers, shift right ---
        gen_rr_value_test("sra",     8,   1,     4),        # 8 >> 1 = 4
        gen_rr_value_test("sra",    16,   2,     4),        # 16 >> 2 = 4
        gen_rr_value_test("sra",  1024,   5,    32),        # shift down by 5

        # --- negative numbers, shift right with sign extend ---
        gen_rr_value_test("sra",    -8,   1,    -4),        # -8 >> 1 = -4
        gen_rr_value_test("sra",   -16,   2,    -4),        # -16 >> 2 = -4
        gen_rr_value_test("sra", -1024,   5,   -32),        # -1024 >> 5 = -32

        # --- shift all bits out (>= word size) ---
        gen_rr_value_test("sra",     1,  31,     0),        # pos goes to 0
        gen_rr_value_test("sra",    -1,  31,    -1),        # -1 stays -1
        gen_rr_value_test("sra", -2147483648, 31,    -1),   # INT_MIN → -1
        gen_rr_value_test("sra",  2147483647, 31,     0),   # INT_MAX → 0
    ]


#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src0 = b32( random.randint(0,0xffffffff) )
    src1 = b32( random.randint(0,31) )
    dest = b32(src0.int() >> src1.uint())
    asm_code.append( gen_rr_value_test( "sra", src0.uint(), src1.uint(), dest.uint() ) )
  return asm_code

