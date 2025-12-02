#=========================================================================
# slt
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
    csrr x1, mngr2proc < 4
    csrr x2, mngr2proc < 5
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    slt x3, x1, x2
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

#-------------------------------------------------------------------------
# gen_dest_dep_test
#-------------------------------------------------------------------------

def gen_dest_dep_test():
  return [
    gen_rr_dest_dep_test( 5, "slt", 1, 2, 1 ),
    gen_rr_dest_dep_test( 4, "slt", 2, 1, 0 ),
    gen_rr_dest_dep_test( 3, "slt", 3, 4, 1 ),
    gen_rr_dest_dep_test( 2, "slt", -5, -6, 0 ),
    gen_rr_dest_dep_test( 1, "slt", -6, 7, 1 ),
    gen_rr_dest_dep_test( 0, "slt", 9, 8, 0 ),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_test
#-------------------------------------------------------------------------

def gen_src0_dep_test():
  return [
    gen_rr_src0_dep_test( 5, "slt", 0, 0, 0 ),
    gen_rr_src0_dep_test( 4, "slt", 0, 1, 1 ),
    gen_rr_src0_dep_test( 3, "slt", -1, 1, 1 ),
    gen_rr_src0_dep_test( 2, "slt", 10, 1, 0 ),
    gen_rr_src0_dep_test( 1, "slt", -10, -9, 1 ),
    gen_rr_src0_dep_test( 0, "slt", -20, -21, 0 ),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_test
#-------------------------------------------------------------------------

def gen_src1_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "slt", 0, 0, 0 ),
    gen_rr_src1_dep_test( 4, "slt", 10, 20, 1),
    gen_rr_src1_dep_test( 3, "slt", 100, 1, 0),
    gen_rr_src1_dep_test( 2, "slt", -1, 100, 1 ),
    gen_rr_src1_dep_test( 1, "slt", -1, -1, 0),
    gen_rr_src1_dep_test( 0, "slt", 100, 1, 0 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_test
#-------------------------------------------------------------------------

def gen_srcs_dep_test():
  return [
    gen_rr_srcs_dep_test( 5, "slt", 0, 0, 0 ),
    gen_rr_srcs_dep_test( 4, "slt", 2, 3, 1),
    gen_rr_srcs_dep_test( 3, "slt", 3, -2, 0),
    gen_rr_srcs_dep_test( 2, "slt", 10, 10, 0),
    gen_rr_srcs_dep_test( 1, "slt", -10, 10, 1),
    gen_rr_srcs_dep_test( 0, "slt", -30, -30, 0),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rr_src0_eq_dest_test("slt", 0x00000002, 0x00000003, 1),
    gen_rr_src1_eq_dest_test("slt", 0x0000000a, 0x00000005, 0),
    gen_rr_srcs_eq_dest_test("slt", 0x7ffffffe, 0),
    gen_rr_src0_eq_src1_test("slt", 15, 0),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
  return [
    # equal
    gen_rr_value_test("slt", 0x00000000, 0x00000000, 0),
    gen_rr_value_test("slt", 0x00000005, 0x00000005, 0),
    gen_rr_value_test("slt", 0xffffffff, 0xffffffff, 0),
    gen_rr_value_test("slt", 0x7fffffff, 0x7fffffff, 0),
    gen_rr_value_test("slt", 0x80000000, 0x80000000, 0),

    # pos - neg
    gen_rr_value_test("slt", 0x00000001, 0xffffffff, 0),
    gen_rr_value_test("slt", 0x0000000a, 0xffff8000, 0),
    gen_rr_value_test("slt", 0x12345678, 0xfffffffe, 0),
    gen_rr_value_test("slt", 0x7fffffff, 0x80000000, 0),
    gen_rr_value_test("slt", 0x00000002, 0xffff0000, 0),

    # neg - pos
    gen_rr_value_test("slt", 0xffffffff, 0x00000001, 1),
    gen_rr_value_test("slt", 0xffff8000, 0x00000010, 1),
    gen_rr_value_test("slt", 0xfffffffe, 0x12345678, 1),
    gen_rr_value_test("slt", 0x80000000, 0x7fffffff, 1),
    gen_rr_value_test("slt", 0xffff0000, 0x0000ffff, 1),

    # neg - neg
    gen_rr_value_test("slt", 0xfffffffe, 0xffffffff, 1),
    gen_rr_value_test("slt", 0xffffffff, 0xfffffffe, 0),
    gen_rr_value_test("slt", 0xffff8000, 0xfffffffe, 1),
    gen_rr_value_test("slt", 0x80000000, 0xffff8000, 1),
    gen_rr_value_test("slt", 0xffff8000, 0x80000000, 0),

    # pos - pos
    gen_rr_value_test("slt", 0x00000002, 0x00000003, 1),
    gen_rr_value_test("slt", 0x0000000a, 0x00000005, 0),
    gen_rr_value_test("slt", 0x7ffffffe, 0x7fffffff, 1),
    gen_rr_value_test("slt", 0x7fffffff, 0x7ffffffe, 0),
    gen_rr_value_test("slt", 0x00001000, 0x0000ffff, 1),
  ]


#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src0 = b32( random.randint(0,0xffffffff) )
    src1 = b32( random.randint(0,0xffffffff) )
    dest = int(src0.int() < src1.int())
    asm_code.append( gen_rr_value_test( "slt", src0.uint(), src1.uint(), dest ) )
  return asm_code


