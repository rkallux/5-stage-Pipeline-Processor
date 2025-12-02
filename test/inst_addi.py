#=========================================================================
# addi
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

    csrr x1, mngr2proc, < 5
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    addi x3, x1, 0x0004
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw proc2mngr, x3 > 9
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
    gen_rimm_dest_dep_test( 5, "addi", 1, 1, 2 ),
    gen_rimm_dest_dep_test( 4, "addi", 2, 1, 3 ),
    gen_rimm_dest_dep_test( 3, "addi", 3, 1, 4 ),
    gen_rimm_dest_dep_test( 2, "addi", 4, 1, 5 ),
    gen_rimm_dest_dep_test( 1, "addi", 5, 1, 6 ),
    gen_rimm_dest_dep_test( 0, "addi", 6, 1, 7 ),
  ]

#-------------------------------------------------------------------------
# gen_src_dep_test
#-------------------------------------------------------------------------

def gen_src_dep_test():
  return [
    gen_rimm_src_dep_test( 5, "addi", 1, 1, 2 ),
    gen_rimm_src_dep_test( 4, "addi", 2, 1, 3 ),
    gen_rimm_src_dep_test( 3, "addi", 3, 1, 4 ),
    gen_rimm_src_dep_test( 2, "addi", 4, 1, 5 ),
    gen_rimm_src_dep_test( 1, "addi", 5, 1, 6 ),
    gen_rimm_src_dep_test( 0, "addi", 6, 1, 7 ),
  ]

#-------------------------------------------------------------------------
# gen_srcs_dest_test
#-------------------------------------------------------------------------

def gen_srcs_dest_test():
  return [
    gen_rimm_src_eq_dest_test( "addi", 5, 10, 15 ),
  ]

#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
  return [

    # pos + pos
    gen_rimm_value_test("addi", 0x7ffff000, 0x005, 0x7ffff005),
    gen_rimm_value_test("addi", 0x00000001, 0x7ff, 0x00000800),

    # neg + neg
    gen_rimm_value_test("addi", 0x80000000, 0xfff, 0x7fffffff),
    gen_rimm_value_test("addi", 0xffffffff, 0x800, 0xfffff7ff),
    gen_rimm_value_test("addi", 0xfffff000, 0xfff, 0xffffefff),

    # neg + pos
    gen_rimm_value_test("addi", 0xfffffff0, 0x00a, 0xfffffffa),
    gen_rimm_value_test("addi", 0xffff8000, 0x7ff, 0xffff87ff),

    # pos + neg
    gen_rimm_value_test("addi", 0x00000020, 0xffb, 0x0000001b),
    gen_rimm_value_test("addi", 0x7fffffff, 0xfff, 0x7ffffffe),
    gen_rimm_value_test("addi", 0x00001000, 0x800, 0x00000800),

    # zero cases
    gen_rimm_value_test("addi", 0x00000000, 0x000, 0x00000000),
    gen_rimm_value_test("addi", 0xffffffff, 0x000, 0xffffffff),
  ]

#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    src  = b32( random.randint(0,0xffffffff) )
    imm  = b12( random.randint(0,0xfff) )
    dest = src + sext(imm,32)
    asm_code.append( gen_rimm_value_test( "addi", src.uint(), imm.uint(), dest.uint() ) )
  return asm_code


