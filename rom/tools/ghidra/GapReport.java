// Post-analysis coverage audit: instructions Ghidra decoded that belong to no function, and every function's body extent.
// Output: arg0 = gaps file (one line per run of instructions outside any function: start end count), arg1 = function extents (start end).
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import java.io.*;

public class GapReport extends GhidraScript {
  public void run() throws Exception {
    String gaps = getScriptArgs()[0], ext = getScriptArgs()[1], und = getScriptArgs()[2];
    Listing l = currentProgram.getListing();
    try (PrintWriter w = new PrintWriter(new FileWriter(ext))) {
      for (Function f : l.getFunctions(true)) {
        for (AddressRange r : f.getBody().getAddressRanges())
          w.println(String.format("%08x %08x %08x", f.getEntryPoint().getOffset(), r.getMinAddress().getOffset(), r.getMaxAddress().getOffset()));
      }
    }
    try (PrintWriter w = new PrintWriter(new FileWriter(gaps))) {
      InstructionIterator it = l.getInstructions(true);
      long s = -1, e = -1; int n = 0;
      while (it.hasNext()) {
        Instruction i = it.next();
        if (l.getFunctionContaining(i.getAddress()) != null) continue;
        long a = i.getAddress().getOffset();
        if (s >= 0 && a == e + 1) { e = a + i.getLength() - 1; n++; }
        else { if (s >= 0) w.println(String.format("%08x %08x %d", s, e, n)); s = a; e = a + i.getLength() - 1; n = 1; }
      }
      if (s >= 0) w.println(String.format("%08x %08x %d", s, e, n));
    }
    // runs of undefined bytes (neither instruction nor defined data) in the OS and game blocks: code Ghidra never reached
    try (PrintWriter w = new PrintWriter(new FileWriter(und))) {
      for (ghidra.program.model.mem.MemoryBlock b : currentProgram.getMemory().getBlocks()) {
        if (!b.isInitialized()) continue;
        long s = -1, e = -1;
        for (CodeUnit cu : l.getCodeUnits(new AddressSet(b.getStart(), b.getEnd()), true)) {
          boolean undef = (cu instanceof Data) && !((Data) cu).isDefined();
          long a = cu.getAddress().getOffset();
          if (undef) { if (s >= 0 && a == e + 1) e = a + cu.getLength() - 1; else { if (s >= 0) w.println(String.format("%s %08x %08x", b.getName(), s, e)); s = a; e = a + cu.getLength() - 1; } }
        }
        if (s >= 0) w.println(String.format("%s %08x %08x", b.getName(), s, e));
      }
    }
  }
}
