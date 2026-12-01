import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.mem.*;
import ghidra.program.model.listing.*;
import ghidra.app.cmd.disassemble.ArmDisassembleCommand;
import ghidra.app.cmd.function.CreateFunctionCmd;
import ghidra.app.decompiler.*;
import java.io.*;
import java.nio.file.*;

public class DecTask extends GhidraScript {
  public void run() throws Exception {
    byte[] rom = Files.readAllBytes(Path.of(System.getenv("TF_ROM")));
    Memory mem = currentProgram.getMemory();
    for (MemoryBlock b : mem.getBlocks()) mem.removeBlock(b, monitor);
    MemoryBlock m = mem.createInitializedBlock("OS", toAddr(0), new ByteArrayInputStream(rom, 0, 0x30aa0), 0x30aa0, monitor, false);
    m.setExecute(true);
    byte[] g = new byte[0x100000]; System.arraycopy(rom, 0x40000, g, 0, 0x100000);
    m = mem.createInitializedBlock("GAME", toAddr(0x01000000L), new ByteArrayInputStream(g), 0x100000, monitor, false);
    m.setExecute(true);
    Listing lst = currentProgram.getListing();
    new ArmDisassembleCommand(toAddr(0x1d8), null, false).applyTo(currentProgram, monitor);
    new ArmDisassembleCommand(toAddr(0x100d0), null, false).applyTo(currentProgram, monitor);
    new CreateFunctionCmd(toAddr(0x100d0)).applyTo(currentProgram, monitor);
    Function nr = lst.getFunctionAt(toAddr(0x100d0)); if (nr != null) nr.setNoReturn(true);
    new CreateFunctionCmd(toAddr(0x1d8)).applyTo(currentProgram, monitor);
    Function th = lst.getFunctionAt(toAddr(0x1d8)); if (th != null) th.setNoReturn(true);
    PrintWriter w = new PrintWriter(getScriptArgs()[0]);
    DecompInterface di = new DecompInterface(); di.openProgram(currentProgram);
    for (int i = 1; i < getScriptArgs().length; i++) {
      long a = Long.decode(getScriptArgs()[i]);
      new ArmDisassembleCommand(toAddr(a), null, false).applyTo(currentProgram, monitor);
      Function f = lst.getFunctionAt(toAddr(a));
      if (f == null) { new CreateFunctionCmd(toAddr(a)).applyTo(currentProgram, monitor); f = lst.getFunctionAt(toAddr(a)); }
      w.println("// ==== " + Long.toHexString(a));
      if (f == null) { w.println("NO FUNCTION"); continue; }
      DecompileResults r = di.decompileFunction(f, 120, monitor);
      w.println(r.getDecompiledFunction() == null ? "FAILED " + r.getErrorMessage() : r.getDecompiledFunction().getC());
    }
    w.close();
  }
}
