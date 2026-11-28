
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


def get_status(dut):
    status = int(dut.uio_out.value)
    return {
        "empty": (status >> 2) & 1,
        "full": (status >> 3) & 1,
        "almost_empty": (status >> 4) & 1,
        "almost_full": (status >> 5) & 1,
    }


async def tick(dut):
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")


@cocotb.test()
async def test_fifo(dut):

    dut._log.info("Starting FIFO verification")

    # Start 100 MHz clock: 10 ns period
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

    # Initialise inputs
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    # Apply active-low reset
    await Timer(20, unit="ns")
    dut.rst_n.value = 1
    await tick(dut)

    # Check reset state
    status = get_status(dut)
    assert status["empty"] == 1
    assert status["full"] == 0
    assert int(dut.uo_out.value) == 0

    dut._log.info("Reset test PASSED")

    # Write 16 different bytes
    for i in range(16):
        dut.ui_in.value = i + 1
        dut.uio_in.value = 1
        await tick(dut)

    dut.uio_in.value = 0

    # FIFO must now be full
    status = get_status(dut)
    assert status["full"] == 1
    assert status["empty"] == 0
    assert status["almost_full"] == 1

    dut._log.info("FIFO full test PASSED")

    # Attempt one extra write while full
    dut.ui_in.value = 0xAA
    dut.uio_in.value = 1
    await tick(dut)
    dut.uio_in.value = 0

    # Read all 16 entries and check data ordering
    for i in range(16):
        dut.uio_in.value = 2
        await tick(dut)

        received = int(dut.uo_out.value)
        expected = i + 1

        assert received == expected, (
            f"Data mismatch: expected {expected}, received {received}"
        )

    dut.uio_in.value = 0

    # FIFO must now be empty
    status = get_status(dut)
    assert status["empty"] == 1
    assert status["full"] == 0

    dut._log.info("FIFO read and ordering test PASSED")

    # Attempt read while empty
    previous_output = int(dut.uo_out.value)
    dut.uio_in.value = 2
    await tick(dut)
    dut.uio_in.value = 0

    assert int(dut.uo_out.value) == previous_output
    assert get_status(dut)["empty"] == 1

    dut._log.info("Empty-read protection test PASSED")
    dut._log.info("ALL FIFO TESTS PASSED")

