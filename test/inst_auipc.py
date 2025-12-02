#=========================================================================
# auipc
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
    auipc x1, 0x00010                       # PC=0x200
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    csrw  proc2mngr, x1 > 0x00010200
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
    gen_imm_dest_dep_test( 5, "auipc", 1, 0x200 + (1 << 12) ),
    gen_imm_dest_dep_test( 4, "auipc", 2, 0x21c + (2 << 12) ),
    gen_imm_dest_dep_test( 3, "auipc", 3, 0x234 + (3 << 12) ),
    gen_imm_dest_dep_test( 2, "auipc", 4, 0x248 + (4 << 12) ),
    gen_imm_dest_dep_test( 1, "auipc", 5, 0x258 + (5 << 12) ),
    gen_imm_dest_dep_test( 0, "auipc", 6, 0x264 + (6 << 12) ),
  ]


#-------------------------------------------------------------------------
# gen_value_test
#-------------------------------------------------------------------------

def gen_value_test():
  return [

    # top 20 bits all 1's
    gen_imm_value_test( "auipc", 0xfffff, 0xfffff200 ),
    gen_imm_value_test( "auipc", 0xfffff, 0xfffff208 ),
    gen_imm_value_test( "auipc", 0xfffff, 0xfffff210 ),

    # original reg has all 1's
    gen_imm_value_test( "auipc", 0x00001, 0x00001218 ),
    gen_imm_value_test( "auipc", 0x0000f, 0x0000f220 ),
    gen_imm_value_test( "auipc", 0x000ff, 0x000ff228 ),

    # all 20 bits 0
    gen_imm_value_test( "auipc", 0x00000, 0x00000230 ),
    gen_imm_value_test( "auipc", 0x00000, 0x00000238 ),
    gen_imm_value_test( "auipc", 0x00000, 0x00000240 ),

    # some 1's
    gen_imm_value_test( "auipc", 0x000ab, 0x000ab248 ),
    gen_imm_value_test( "auipc", 0x00abc, 0x00abc250 ),
    gen_imm_value_test( "auipc", 0x0f0f0, 0x0f0f0258 ),

    # some 0's
    gen_imm_value_test( "auipc", 0xfff00, 0xfff00260 ),
    gen_imm_value_test( "auipc", 0xf0f0f, 0xf0f0f268 ),
    gen_imm_value_test( "auipc", 0xaaaaa, 0xaaaaa270 ),
  ]


#-------------------------------------------------------------------------
# gen_random_test
#-------------------------------------------------------------------------

def gen_random_test():
  asm_code = []
  for i in range(100):
    imm  = b20( random.randint(0, 0xfffff) )
    dest = b32( 0x200 + (imm.uint() << 12) + i*8 )
    asm_code.append( gen_imm_value_test( "auipc", imm.uint(), dest.uint() ) )
  return asm_code

