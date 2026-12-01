// ==== 101421c

/* WARNING: Possible PIC construction at 0x01014294: Changing call to branch */
/* WARNING: Removing unreachable block (ram,0x01014298) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0101421c(void)

{
  char *pcVar1;
  char cVar2;
  uint uVar3;
  
  func_0x01006878(0x138);
  func_0x0000acfc(0x5d);
  pcVar1 = _UNK_010142ac;
  while( true ) {
    uVar3 = 0;
    do {
      cVar2 = func_0x0100683c();
      if (cVar2 != '\0') {
        uVar3 = 0;
      }
      func_0x0000acfc(6);
      func_0x00020a90(0x6d);
      uVar3 = uVar3 + 1;
    } while (uVar3 < 0xb);
    cVar2 = *pcVar1;
    if (cVar2 == '\0') break;
    *pcVar1 = cVar2 + -1;
  }
  func_0x0000b4b0(0xa3);
  *_UNK_00017660 = 1;
  return;
}


// ==== 101acfc

/* WARNING: Possible PIC construction at 0x0101ad74: Changing call to branch */
/* WARNING: Removing unreachable block (ram,0x0101ad78) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0101acfc(void)

{
  char *pcVar1;
  char cVar2;
  uint uVar3;
  
  func_0x01006878(0x138);
  func_0x0000acfc(0x5d);
  pcVar1 = _UNK_0101ad8c;
  while( true ) {
    uVar3 = 0;
    do {
      cVar2 = func_0x0100683c();
      if (cVar2 != '\0') {
        uVar3 = 0;
      }
      func_0x0000acfc(6);
      func_0x00020a90(0x71);
      uVar3 = uVar3 + 1;
    } while (uVar3 < 0xb);
    cVar2 = *pcVar1;
    if (cVar2 == '\0') break;
    *pcVar1 = cVar2 + -1;
  }
  func_0x0000b4b0(0xa7);
  *_UNK_00017660 = 1;
  return;
}


// ==== 101224c

/* WARNING: Possible PIC construction at 0x010122c4: Changing call to branch */
/* WARNING: Removing unreachable block (ram,0x010122c8) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0101224c(void)

{
  char *pcVar1;
  char cVar2;
  uint uVar3;
  
  func_0x01006878(0x138);
  func_0x0000acfc(0x5d);
  pcVar1 = _UNK_010122dc;
  while( true ) {
    uVar3 = 0;
    do {
      cVar2 = func_0x0100683c();
      if (cVar2 != '\0') {
        uVar3 = 0;
      }
      func_0x0000acfc(6);
      func_0x00020a90(0x79);
      uVar3 = uVar3 + 1;
    } while (uVar3 < 0xb);
    cVar2 = *pcVar1;
    if (cVar2 == '\0') break;
    *pcVar1 = cVar2 + -1;
  }
  func_0x0000b4b0(0xab);
  *_UNK_00017660 = 1;
  return;
}


// ==== 1019504

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_01019504(void)

{
  int *piVar1;
  int iVar2;
  
  func_0x0000acfc(0x9c);
  piVar1 = _UNK_010194fc;
  if ((*_UNK_010194f8 & 0x310) != 0) {
    return;
  }
  if (*_UNK_010194fc != 0) {
    iVar2 = func_0x0000aaf8(0x86,_UNK_01019500,&UNK_00002002);
    if (iVar2 != 0) {
      *(int *)(iVar2 + 0x30) = *piVar1;
    }
    return;
  }
  return;
}


