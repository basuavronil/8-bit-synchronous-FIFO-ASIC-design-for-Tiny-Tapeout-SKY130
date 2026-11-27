
# 8-bit Synchronous FIFO

## How it works

This project implements a synchronous First-In, First-Out (FIFO) memory with a storage capacity of 16 entries, each 8 bits wide.

The FIFO uses independent 5-bit read and write pointers to manage memory access. The additional pointer bit distinguishes between full and empty conditions when the pointers wrap around.

The design supports the following operations:

- **Write:** When `wr_en` is asserted and the FIFO is not full, the 8-bit input data is stored at the current write pointer location.
- **Read:** When `rd_en` is asserted and the FIFO is not empty, the data at the current read pointer location is transferred to the output.
- **Reset:** An active-low asynchronous reset (`rst_n`) clears both pointers and resets the output data.

Four status flags indicate the FIFO's occupancy:

- `empty`: Asserted when the FIFO contains no data.
- `full`: Asserted when all 16 entries are occupied.
- `almost_empty`: Asserted when the occupancy is 2 entries or fewer.
- `almost_full`: Asserted when the occupancy is 14 entries or more.

The FIFO operates using the system clock. Read and write operations are synchronous to the rising edge of the clock.

## How to test

The design can be tested using the Tiny Tapeout simulation environment with Icarus Verilog and Cocotb.

From the repository's `test` directory, execute:

```bash
make
```

The Cocotb testbench performs the following checks:

1. Reset operation and initial empty status.
2. Filling the FIFO to its 16-entry capacity.
3. Full and almost-full flag behaviour.
4. Reading stored data and checking FIFO ordering.
5. Protection against read operations when the FIFO is empty.

The simulation checks the FIFO wrapper and RTL integration.

## External hardware

No external hardware is required for simulation.

The design uses the Tiny Tapeout standard interface:

- `ui_in[7:0]`: 8-bit input data.
- `uio_in[0]`: Write enable.
- `uio_in[1]`: Read enable.
- `uo_out[7:0]`: 8-bit output data.
- `uio_out[2]`: Empty flag.
- `uio_out[3]`: Full flag.
- `uio_out[4]`: Almost-empty flag.
- `uio_out[5]`: Almost-full flag.
- `clk`: System clock.
- `rst_n`: Active-low asynchronous reset.
