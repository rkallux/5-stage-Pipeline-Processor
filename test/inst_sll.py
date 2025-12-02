#=========================================================================
# sll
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
    csrr x2, mngr2proc < 0x00000003
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    sll x3, x1, x2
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

#-------------------------------------------------------------------------
# gen_dest_dep_test
#-------------------------------------------------------------------------

def gen_dest_dep_test():
  return [
    gen_rr_dest_dep_test( 5, "sll", 10, 2, 40 ),
    gen_rr_dest_dep_test( 4, "sll", 3, 4, 48 ),
    gen_rr_dest_dep_test( 3, "sll", -1, 2, -4 ),
    gen_rr_dest_dep_test( 2, "sll", 5, 2, 20 ),
    gen_rr_dest_dep_test( 1, "sll", -3, 1, -6 ),
    gen_rr_dest_dep_test( 0, "sll", 20, 3, 160 ),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_test
#-------------------------------------------------------------------------

def gen_src0_dep_test():
  return [
    gen_rr_src0_dep_test( 5, "sll",  0x0000ffff, 16, 0xffff0000 ),
    gen_rr_src0_dep_test( 4, "sll",  0x00000001, 31, 0x80000000),
    gen_rr_src0_dep_test( 3, "sll",  -1, 1, 0xfffffffe ),
    gen_rr_src0_dep_test( 2, "sll", -0x40000000, 1, 0x80000000),
    gen_rr_src0_dep_test( 1, "sll", 0x0000000f, 2, 0x0000003c),
    gen_rr_src0_dep_test( 0, "sll", -8, 2, 0xffffffe0),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_test
#-------------------------------------------------------------------------

def gen_src1_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "sll", 10, 2, 40 ),
    gen_rr_src1_dep_test( 4, "sll", 3, 4, 48 ),
    gen_rr_src1_dep_test( 3, "sll", -1, 2, -4 ),
    gen_rr_src1_dep_test( 2, "sll", 5, 2, 20 ),
    gen_rr_src1_dep_test( 1, "sll", -3, 1, -6 ),
    gen_rr_src1_dep_test( 0, "sll", 20, 3, 160 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_test
#-------------------------------------------------------------------------

def gen_srcs_dep_test():
  return [
    gen_rr_srcs_dep_test( 5, "sll", 0x0000ffff, 16, 0xffff0000 ),
    gen_rr_srcs_dep_test( 4, "sll", 0x00000001, 31, 0x80000000),
    gen_rr_srcs_dep_test( 3, "sll", -1, 1, 0xfffffffe ),
    gen_rr_srcs_dep_test( 2, "sll", 5, 2, 20 ),
    gen_rr_srcs_dep_test( 1, "sll", -3, 1, -6  ),
    gen_rr_srcs_dep_test( 0, "sll", -8, 2, 0xffffffe0),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rr_src0_eq_dest_test("sll",   15,    2,   60),   # r0 = r0 << 2
    gen_rr_src1_eq_dest_test("sll",   20,    1,   40),   # r1 = r1 << r1
    gen_rr_src0_eq_src1_test("sll",   4,     64),        # r0 = r0 << r0
    gen_rr_srcs_eq_dest_test("sll",   3,     24),        # r0 = r0 << r0
  ]


#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [
        # --- zero cases ---
        gen_rr_value_test("sll", 0, 0, 0),                  # 0 << 0
        gen_rr_value_test("sll", 0, 5, 0),                  # 0 << N = 0

        # --- clear upper bits ---
        gen_rr_value_test("sll", 0x0000ffff, 16, 0xffff0000), # lower half moved up
        gen_rr_value_test("sll", 0x00000001, 31, 0x80000000), # single LSB shifted to MSB
        gen_rr_value_test("sll", 0xffffffff, 31, 0x80000000), # all ones -> only MSB survives

        # --- negatives (treated as unsigned during shift) ---
        gen_rr_value_test("sll", -1, 1, 0xfffffffe),       # -1 (all ones) << 1
        gen_rr_value_test("sll", -8, 2, 0xffffffe0),       # -8 << 2
        gen_rr_value_test("sll", -0x40000000, 1, 0x80000000), # sign bit moves left

        # --- small positives ---
        gen_rr_value_test("sll", 0x00000001, 1, 0x00000002), # 1 << 1 = 2
        gen_rr_value_test("sll", 0x00000003, 1, 0x00000006), # 3 << 1 = 6
        gen_rr_value_test("sll", 0x0000000f, 2, 0x0000003c), # 15 << 2 = 60
    ]

#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src0 = b32(random.randint(0, 0xffffffff))
    src1 = b32(random.randint(0, 31)) 
    dest = b32((src0.uint() << src1.uint()) & 0xffffffff)  
    asm_code.append(gen_rr_value_test("sll", src0.uint(), src1.uint(), dest.uint()))
  return asm_code
