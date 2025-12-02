#=========================================================================
# srai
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
    srai x3, x1, 0x03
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

def gen_dest_dep_test():
  return [
    gen_rimm_dest_dep_test( 5, "srai", 4, 1, 2 ),
    gen_rimm_dest_dep_test( 4, "srai", 24, 2, 6 ),
    gen_rimm_dest_dep_test( 3, "srai", 200, 3, 25 ),
    gen_rimm_dest_dep_test( 2, "srai", -40, 2, -10 ),
    gen_rimm_dest_dep_test( 1, "srai", 8, 3, 1 ),
    gen_rimm_dest_dep_test( 0, "srai", 6, 1, 3 ),
  ]

#-------------------------------------------------------------------------
# gen_src_dep_test
#-------------------------------------------------------------------------

def gen_src_dep_test():
  return [
    gen_rimm_dest_dep_test( 5, "srai", 10, 1, 5 ),
    gen_rimm_dest_dep_test( 4, "srai", -12, 2, -3),
    gen_rimm_dest_dep_test( 3, "srai", 600, 3, 75 ),
    gen_rimm_dest_dep_test( 2, "srai", -32, 3, -4 ),
    gen_rimm_dest_dep_test( 1, "srai", 8, 3, 1 ),
    gen_rimm_dest_dep_test( 0, "srai", -92, 2, -23 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rimm_src_eq_dest_test( "srai", 15, 2, 3 ),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
  return [

    # shift 0
    gen_rimm_value_test("srai", 0x12345678, 0x0, 0x12345678),
    gen_rimm_value_test("srai", 0xffffffff, 0x0, 0xffffffff),

    # positive numbers
    gen_rimm_value_test("srai", 0x80000000, 0x1, 0xc0000000),
    gen_rimm_value_test("srai", 0x7fffffff, 0x4, 0x7fffffff >> 4),

    # negative numbers
    gen_rimm_value_test("srai", 0xffffffff, 0x1, 0xffffffff),
    gen_rimm_value_test("srai", 0xffff8000, 0x8, 0xffff_ff80),

    # shift all bits out
    gen_rimm_value_test("srai", 0x00000001, 0x1f, 0x00000000),
    gen_rimm_value_test("srai", 0x80000000, 0x1f, 0xffffffff),
  ]

#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src  = b32( random.randint(0,0xffffffff) )
    imm  = b12( random.randint(0,0x1f) )
    dest = b32(src.int() >> imm.uint())
    asm_code.append( gen_rimm_value_test( "srai", src.uint(), imm.uint(), dest.uint() ) )
  return asm_code
