#=========================================================================
# slti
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
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    slti x3, x1, 6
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


def gen_dest_dep_test():
  return [
    gen_rimm_dest_dep_test( 5, "slti", 1, 2, 1 ),
    gen_rimm_dest_dep_test( 4, "slti", 2, 1, 0 ),
    gen_rimm_dest_dep_test( 3, "slti", -1, 1, 1 ),
    gen_rimm_dest_dep_test( 2, "slti", -10, 10, 1),
    gen_rimm_dest_dep_test( 1, "slti", -20, -21, 0 ),
    gen_rimm_dest_dep_test( 0, "slti", 30, 31, 1),
  ]

#-------------------------------------------------------------------------
# gen_src_dep_test
#-------------------------------------------------------------------------

def gen_src_dep_test():
  return [
    gen_rimm_dest_dep_test( 5, "slti", -50, -1, 1 ),
    gen_rimm_dest_dep_test( 4, "slti", 20, 2, 0 ),
    gen_rimm_dest_dep_test( 3, "slti", 30, -1, 0 ),
    gen_rimm_dest_dep_test( 2, "slti", 4, 23, 1 ),
    gen_rimm_dest_dep_test( 1, "slti", -10, 9, 1 ),
    gen_rimm_dest_dep_test( 0, "slti", 9, 8, 0 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rimm_src_eq_dest_test( "slti", 15, 2, 0 ),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
  return [

    # --- pos-pos ---
    gen_rimm_value_test("slti",  5,   10,  1),   #  5 < 10 -> 1
    gen_rimm_value_test("slti", 15,   10,  0),   # 15 < 10 -> 0

    # --- neg-neg ---
    gen_rimm_value_test("slti", -5,  -2,  1),   # -5 < -2 -> 1
    gen_rimm_value_test("slti", -2,  -5,  0),   # -2 < -5 -> 0

    # --- pos-neg ---
    gen_rimm_value_test("slti",  5,  -3,  0),   #  5 < -3 -> 0
    gen_rimm_value_test("slti",  1,  -1,  0),   #  1 < -1 -> 0

    # --- neg-pos ---
    gen_rimm_value_test("slti", -5,   3,  1),   # -5 < 3 -> 1
    gen_rimm_value_test("slti", -1,   1,  1),   # -1 < 1 -> 1

    # --- zero cases ---
    gen_rimm_value_test("slti",  0,   0,  0),   # 0 < 0 -> 0
    gen_rimm_value_test("slti",  0,   5,  1),   # 0 < 5 -> 1
    gen_rimm_value_test("slti",  0,  -5,  0),   # 0 < -5 -> 0

    # --- equal case ---
    gen_rimm_value_test("slti", 42,  42,  0),   # 42 < 42 -> 0

  ]

#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src  = b32( random.randint(0,0xffffffff) )
    imm  = b12( random.randint(0,0xfff) )
    dest = int (src.int() < imm.int())
    asm_code.append( gen_rimm_value_test( "slti", src.uint(), imm.uint(), dest ) )
  return asm_code



