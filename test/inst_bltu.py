#=========================================================================
# bltu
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

    # Use x3 to track the control flow pattern
    addi  x3, x0, 0

    csrr  x1, mngr2proc < 2
    csrr  x2, mngr2proc < 1

    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop

    # This branch should be taken
    bltu   x2, x1, label_a
    addi  x3, x3, 0b01

    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop

  label_a:
    addi  x3, x3, 0b10

    # Only the second bit should be set if branch was taken
    csrw proc2mngr, x3 > 0b10

  """

#-------------------------------------------------------------------------
# gen_src0_dep_taken_test
#-------------------------------------------------------------------------

def gen_src0_dep_taken_test():
  return [
    gen_br2_src0_dep_test( 5, "bltu", 1, 7, True ),
    gen_br2_src0_dep_test( 4, "bltu", 2, 7, True ),
    gen_br2_src0_dep_test( 3, "bltu", 3, 7, True ),
    gen_br2_src0_dep_test( 2, "bltu", 4, 7, True ),
    gen_br2_src0_dep_test( 1, "bltu", 5, 7, True ),
    gen_br2_src0_dep_test( 0, "bltu", 4, 6, True ),
  ]

#-------------------------------------------------------------------------
# gen_src0_dep_nottaken_test
#-------------------------------------------------------------------------

def gen_src0_dep_nottaken_test():
  return [
    gen_br2_src0_dep_test( 5, "bltu", 1, 1, False ),
    gen_br2_src0_dep_test( 4, "bltu", 2, 2, False ),
    gen_br2_src0_dep_test( 3, "bltu", 3, 3, False ),
    gen_br2_src0_dep_test( 2, "bltu", 4, 4, False ),
    gen_br2_src0_dep_test( 1, "bltu", 5, 5, False ),
    gen_br2_src0_dep_test( 0, "bltu", 6, 6, False ),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_taken_test
#-------------------------------------------------------------------------

def gen_src1_dep_taken_test():
  return [
    gen_br2_src1_dep_test( 5, "bltu", 10, 11, True ),
    gen_br2_src1_dep_test( 4, "bltu", 10, 12, True ),
    gen_br2_src1_dep_test( 3, "bltu", 10, 13, True ),
    gen_br2_src1_dep_test( 2, "bltu", 10, 14, True ),
    gen_br2_src1_dep_test( 1, "bltu", 10, 15, True ),
    gen_br2_src1_dep_test( 0, "bltu", 10, 16, True ),
  ]

#-------------------------------------------------------------------------
# gen_src1_dep_nottaken_test
#-------------------------------------------------------------------------

def gen_src1_dep_nottaken_test():
  return [
    gen_br2_src1_dep_test( 5, "bltu", 1, 0, False ),
    gen_br2_src1_dep_test( 4, "bltu", 2, 1, False ),
    gen_br2_src1_dep_test( 3, "bltu", 3, 2, False ),
    gen_br2_src1_dep_test( 2, "bltu", 4, 3, False ),
    gen_br2_src1_dep_test( 1, "bltu", 5, 4, False ),
    gen_br2_src1_dep_test( 0, "bltu", 6, 5, False ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_taken_test
#-------------------------------------------------------------------------

def gen_srcs_dep_taken_test():
  return [
    gen_br2_srcs_dep_test( 5, "bltu", 1, 2, True ),
    gen_br2_srcs_dep_test( 4, "bltu", 2, 3, True ),
    gen_br2_srcs_dep_test( 3, "bltu", 3, 4, True ),
    gen_br2_srcs_dep_test( 2, "bltu", 4, 5, True ),
    gen_br2_srcs_dep_test( 1, "bltu", 5, 6, True ),
    gen_br2_srcs_dep_test( 0, "bltu", 6, 7, True ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dep_nottaken_test
#-------------------------------------------------------------------------

def gen_srcs_dep_nottaken_test():
  return [
    gen_br2_srcs_dep_test( 5, "bltu", 1, 1, False ),
    gen_br2_srcs_dep_test( 4, "bltu", 2, 2, False ),
    gen_br2_srcs_dep_test( 3, "bltu", 3, 3, False ),
    gen_br2_srcs_dep_test( 2, "bltu", 4, 4, False ),
    gen_br2_srcs_dep_test( 1, "bltu", 5, 5, False ),
    gen_br2_srcs_dep_test( 0, "bltu", 6, 6, False ),
  ]

#-------------------------------------------------------------------------
# gen_src0_eq_src1_nottaken_test
#-------------------------------------------------------------------------

def gen_src0_eq_src1_test():
  return [
    gen_br2_src0_eq_src1_test( "bltu", 1, False ),
  ]

def gen_value_test():
  return [

    gen_br2_value_test( "bltu", 1, 2, True ),
    gen_br2_value_test( "bltu", 2,  1, False  ),
    gen_br2_value_test( "bltu", 3,  19, True  ),

    gen_br2_value_test( "bltu",  17, 1, False  ),
    gen_br2_value_test( "bltu",  0,  0, False ),
    gen_br2_value_test( "bltu",  0,  1, True  ),

    gen_br2_value_test( "bltu",  200, 17, False  ),
    gen_br2_value_test( "bltu",  1,  1042, True  ),
    gen_br2_value_test( "bltu",  1,  1, False ),

    gen_br2_value_test( "bltu", 0xfffffff7, 0xffffffff, True ),
    gen_br2_value_test( "bltu", 0x7fffffff, 0x7fffffff, False ),
    gen_br2_value_test( "bltu", 0xfffffff8, 0xfffffff2, False  ),
  ]

#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(25):
    taken = random.choice([True, False])
    src0  = b32( random.randint(0,0xfffffffe) )
    if taken:
      src1 = b32( random.randint(src0 + 1, 0xffffffff))
    else:
      src1 = src0
    asm_code.append( gen_br2_value_test( "bltu", src0.uint(), src1.uint(), taken ) )
  return asm_code