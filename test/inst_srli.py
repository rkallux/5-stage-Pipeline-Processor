#=========================================================================
# srli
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
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    srli x3, x1, 0x03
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
    gen_rimm_dest_dep_test( 5, "srli", 0, 0, 0 ),
    gen_rimm_dest_dep_test( 4, "srli", -1, 1, 0x7fffffff),
    gen_rimm_dest_dep_test( 3, "srli", 0x0000000f, 2, 3),
    gen_rimm_dest_dep_test( 2, "srli", 0xffff0000, 16, 0x0000ffff),
    gen_rimm_dest_dep_test( 1, "srli", -8, 2, 0x3ffffffe),
    gen_rimm_dest_dep_test( 0, "srli", 0x00000003, 1, 1),
  ]

#-------------------------------------------------------------------------
# gen_src_dep_test
#-------------------------------------------------------------------------

def gen_src_dep_test():
  return [
    gen_rimm_src_dep_test( 5, "srli", 0, 0, 0 ),
    gen_rimm_src_dep_test( 4, "srli", -1, 1, 0x7fffffff),
    gen_rimm_src_dep_test( 3, "srli", 0x0000000f, 2, 3),
    gen_rimm_src_dep_test( 2, "srli", 0xffff0000, 16, 0x0000ffff),
    gen_rimm_src_dep_test( 1, "srli", -8, 2, 0x3ffffffe),
    gen_rimm_src_dep_test( 0, "srli", 0x00000003, 1, 1),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rimm_src_eq_dest_test( "srli", 0x0000000f, 2, 3),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
    return [
        # --- zero cases ---
        gen_rimm_value_test("srli", 0, 0, 0),                  # 0 shifted by 0
        gen_rimm_value_test("srli", 0, 5, 0),                  # 0 shifted by 5

        # # --- clear all ---
        gen_rimm_value_test("srli", 0xffffffff, 31, 1),       # all ones shifted right 31 -> only LSB remains

        gen_rimm_value_test("srli", 0xffff0000, 16, 0x0000ffff), # upper half cleared

        # --- negative shift treated as large positive (depends on implementation) ---
        gen_rimm_value_test("srli", -1, 1, 0x7fffffff),       # negative becomes positive after shift
        gen_rimm_value_test("srli", -8, 2, 0x3ffffffe),       # negative -> positive after shift
        gen_rimm_value_test("srli", -0x80000000, 1, 0x40000000), # min int -> shifted right

        # --- small positive shifts ---
        gen_rimm_value_test("srli", 0x00000001, 1, 0),        # LSB shifted out
        gen_rimm_value_test("srli", 0x00000003, 1, 1),        # 0b11 -> 0b1
        gen_rimm_value_test("srli", 0x0000000f, 2, 3),        # 0b1111 -> 0b11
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
    asm_code.append( gen_rimm_value_test( "srli", src0.uint(), src1.uint(), dest.uint() ) )
  return asm_code
