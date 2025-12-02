#=========================================================================
# lui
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
    lui x1, 0x0001
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw proc2mngr, x1 > 0x00001000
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
    gen_imm_dest_dep_test( 5, "lui", 1, 1 << 12 ),
    gen_imm_dest_dep_test( 4, "lui", 2, 2 << 12 ),
    gen_imm_dest_dep_test( 3, "lui", 3, 3 << 12 ),
    gen_imm_dest_dep_test( 2, "lui", 4, 4 << 12 ),
    gen_imm_dest_dep_test( 1, "lui", 5, 5 << 12 ),
    gen_imm_dest_dep_test( 0, "lui", 6, 6 << 12 ),
  ]


#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
  return [

    # top 20 bits all 1's
    gen_imm_value_test( "lui", 0xfffff, 0xfffff000 ),
    gen_imm_value_test( "lui", 0xfffff, 0xfffff000 ),
    gen_imm_value_test( "lui", 0xfffff, 0xfffff000 ),

    # original reg has all 1's
    gen_imm_value_test( "lui", 0x00001, 0x00001000 ),
    gen_imm_value_test( "lui", 0x0000f, 0x0000f000 ),
    gen_imm_value_test( "lui", 0x000ff, 0x000ff000 ),

    # all 20 bits 0
    gen_imm_value_test( "lui", 0x00000, 0x00000000 ),
    gen_imm_value_test( "lui", 0x00000, 0x00000000 ),
    gen_imm_value_test( "lui", 0x00000, 0x00000000 ),

    # some 1's
    gen_imm_value_test( "lui", 0x000ab, 0x000ab000 ),
    gen_imm_value_test( "lui", 0x00abc, 0x00abc000 ),
    gen_imm_value_test( "lui", 0x0f0f0, 0x0f0f0000 ),

    # some 0's
    gen_imm_value_test( "lui", 0xfff00, 0xfff00000 ),
    gen_imm_value_test( "lui", 0xf0f0f, 0xf0f0f000 ),
    gen_imm_value_test( "lui", 0xaaaaa, 0xaaaaa000 ),
  ]


#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    imm  = b20( random.randint(0, 0xfffff) )
    dest = b32( imm.uint() << 12 )
    asm_code.append( gen_imm_value_test( "lui", imm.uint(), dest.uint() ) )
  return asm_code
