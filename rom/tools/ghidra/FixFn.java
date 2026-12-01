import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.mem.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.app.cmd.disassemble.ArmDisassembleCommand;
import ghidra.app.cmd.function.CreateFunctionCmd;
import ghidra.app.decompiler.*;
import java.io.*;
import java.nio.file.*;

public class FixFn extends GhidraScript {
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
    Address lo = toAddr(0x0104f0dcL), hi = toAddr(0x0104f0ebL);
    // literal pool as data, thunk target 0x1d8 -> noreturn function at 0x100d0
    new ArmDisassembleCommand(toAddr(0x1d8), null, false).applyTo(currentProgram, monitor);
    new ArmDisassembleCommand(toAddr(0x100d0), null, false).applyTo(currentProgram, monitor);
    Function nr = lst.getFunctionAt(toAddr(0x100d0));
    if (nr == null) { new CreateFunctionCmd(toAddr(0x100d0)).applyTo(currentProgram, monitor); nr = lst.getFunctionAt(toAddr(0x100d0)); }
    if (nr != null) nr.setNoReturn(true);
    Function th = lst.getFunctionAt(toAddr(0x1d8));
    if (th == null) { new CreateFunctionCmd(toAddr(0x1d8)).applyTo(currentProgram, monitor); th = lst.getFunctionAt(toAddr(0x1d8)); }
    if (th != null) th.setNoReturn(true);
    lst.clearCodeUnits(lo, hi, false);
    for (long a = 0x104f0dcL; a < 0x104f0ecL; a += 4) lst.createData(toAddr(a), ghidra.program.model.data.DWordDataType.dataType);
    new ArmDisassembleCommand(toAddr(0x104ef44L), null, false).applyTo(currentProgram, monitor);
    Function f = lst.getFunctionAt(toAddr(0x104ef44L));
    if (f == null) { new CreateFunctionCmd(toAddr(0x104ef44L)).applyTo(currentProgram, monitor); f = lst.getFunctionAt(toAddr(0x104ef44L)); }
    DecompInterface di = new DecompInterface(); di.openProgram(currentProgram);
    DecompileResults r = di.decompileFunction(f, 120, monitor);
    PrintWriter w = new PrintWriter(getScriptArgs()[0]);
    w.println(r.getDecompiledFunction() == null ? "FAILED " + r.getErrorMessage() : r.getDecompiledFunction().getC());
    w.println("// body " + f.getBody());
    w.close();
  }
}
