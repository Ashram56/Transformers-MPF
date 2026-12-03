// FUN_0104ef44 re-decompiled with Ghidra 11.3.2 headless after the fix (literal pool 0x104f0dc-0x104f0eb as data, 0x1d8 and 0x100d0 no-return); calls appear as func_0x<addr> because this one-function run has no function seeds: names are those of tf_decompiled.c

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0104ef44(void)

{
  dword dVar1;
  int iVar2;
  uint uVar3;
  undefined4 uVar4;
  
  iVar2 = func_0x00009888();
  dVar1 = DWORD_0104f0e0;
  uVar4 = *(undefined4 *)(DWORD_0104f0dc + iVar2 * 4);
  func_0x0000efd0();
  do {
    func_0x0001fb94();
    func_0x0002174c(0x18d,*(undefined4 *)dVar1,DWORD_0104f0e4,2,0x40,4,0,0);
    func_0x0001f9c0(*(undefined4 *)dVar1,0,6,0x80,3);
    uVar3 = func_0x0000e06c();
    if ((uVar3 & 0x80) == 0) {
      func_0x000215ac(0x1bc,*(undefined4 *)dVar1,uVar4,2,0x40,0x15,0);
      func_0x000215ac(0x1bd,*(undefined4 *)dVar1,uVar4,2,0x40,0x1b,0);
      func_0x00020220(2);
      if (*(int *)DWORD_0104f0e8 != 0) {
        func_0x0000ed2c();
        func_0x0001fb94();
        func_0x0002174c(0x18d,*(undefined4 *)dVar1,DWORD_0104f0e4,2,0x40,4,0,0);
        func_0x0001f9c0(*(undefined4 *)dVar1,0,6,0x80,3);
        func_0x000215ac(0x1be,*(undefined4 *)dVar1,8,2,0x40,0x16,0);
        func_0x00020220(6);
                    /* WARNING: Subroutine does not return */
        thunk_FUN_000100d0(0);
      }
    }
    else {
      func_0x000215ac(0x1bb,*(undefined4 *)dVar1,uVar4,2,0x40,0x15,0);
      func_0x00020220(2);
    }
  } while (*_UNK_0104f10c == 0);
  *_UNK_0104f10c = *_UNK_0104f10c + -1;
  func_0x0000ecfc();
  return;
}


// body [[0104ef44, 0104f0db] [0104f0ec, 0104f10b] [0104f110, 0104f117]]
