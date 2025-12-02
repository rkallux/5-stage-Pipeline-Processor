#=========================================================================
# srl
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
    srl x3, x1, x2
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
    gen_rr_dest_dep_test( 5, "srl", 0, 0, 0 ),
    gen_rr_dest_dep_test( 4, "srl", -1, 1, 0x7fffffff),
    gen_rr_dest_dep_test( 3, "srl", 0x0000000f, 2, 3),
    gen_rr_dest_dep_test( 2, "srl", 0xffff0000, 16, 0x0000ffff),
    gen_rr_dest_dep_test( 1, "srl", -8, 2, 0x3ffffffe),
    gen_rr_dest_dep_test( 0, "srl", 0x00000003, 1, 1),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_test
#-------------------------------------------------------------------------

def gen_src0_dep_test():
  return [
    gen_rr_src0_dep_test( 5, "srl", 0, 0, 0 ),
    gen_rr_src0_dep_test( 4, "srl", -1, 1, 0x7fffffff),
    gen_rr_src0_dep_test( 3, "srl", 0x0000000f, 2, 3),
    gen_rr_src0_dep_test( 2, "srl", 0xffff0000, 16, 0x0000ffff),
    gen_rr_src0_dep_test( 1, "srl", -8, 2, 0x3ffffffe),
    gen_rr_src0_dep_test( 0, "srl", 0x00000003, 1, 1),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_test
#-------------------------------------------------------------------------

def gen_src1_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "srl", 0, 0, 0 ),
    gen_rr_src1_dep_test( 4, "srl", -1, 1, 0x7fffffff),
    gen_rr_src1_dep_test( 3, "srl", 0x0000000f, 2, 3),
    gen_rr_src1_dep_test( 2, "srl", 0xffff0000, 16, 0x0000ffff),
    gen_rr_src1_dep_test( 1, "srl", -8, 2, 0x3ffffffe),
    gen_rr_src1_dep_test( 0, "srl", 0x00000003, 1, 1),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_test
#-------------------------------------------------------------------------

def gen_srcs_dep_test():
  return [
    gen_rr_src1_dep_test( 5, "srl", 0, 0, 0 ),
    gen_rr_src1_dep_test( 4, "srl", -1, 1, 0x7fffffff),
    gen_rr_src1_dep_test( 3, "srl", 0x0000000f, 2, 3),
    gen_rr_src1_dep_test( 2, "srl", 0xffff0000, 16, 0x0000ffff),
    gen_rr_src1_dep_test( 1, "srl", -8, 2, 0x3ffffffe),
    gen_rr_src1_dep_test( 0, "srl", 0x00000003, 1, 1),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rr_src0_eq_dest_test("srl",   15,    2,    3),  
    gen_rr_src1_eq_dest_test("srl",   20,   1,   10),   
    gen_rr_src0_eq_src1_test("srl",  4,   0),          
    gen_rr_srcs_eq_dest_test("srl",  3,   0), 

  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [
        # --- zero cases ---
        gen_rr_value_test("srl", 0, 0, 0),                  # 0 shifted by 0
        gen_rr_value_test("srl", 0, 5, 0),                  # 0 shifted by 5

        # # --- clear all ---
        gen_rr_value_test("srl", 0xffffffff, 31, 1),       # all ones shifted right 31 -> only LSB remains

        gen_rr_value_test("srl", 0xffff0000, 16, 0x0000ffff), # upper half cleared

        # --- negative shift treated as large positive (depends on implementation) ---
        gen_rr_value_test("srl", -1, 1, 0x7fffffff),       # negative becomes positive after shift
        gen_rr_value_test("srl", -8, 2, 0x3ffffffe),       # negative -> positive after shift
        gen_rr_value_test("srl", -0x80000000, 1, 0x40000000), # min int -> shifted right

        # --- small positive shifts ---
        gen_rr_value_test("srl", 0x00000001, 1, 0),        # LSB shifted out
        gen_rr_value_test("srl", 0x00000003, 1, 1),        # 0b11 -> 0b1
        gen_rr_value_test("srl", 0x0000000f, 2, 3),        # 0b1111 -> 0b11
    ]



#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src0 = b32( random.randint(0,0xffffffff) )
    src1 = b32( random.randint(0,31) )
    dest = b32(src0 >> src1.uint())
    asm_code.append( gen_rr_value_test( "srl", src0.uint(), src1.uint(), dest.uint() ) )
  return asm_code

