
/*
 * Copyright (c) 2026 Avronil
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_basuavronil (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,

    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,

    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    wire empty;
    wire full;
    wire almost_empty;
    wire almost_full;

    // FIFO instance
    sync_fifo fifo_inst (
        .clk          (clk),
        .rst          (rst_n),
        .wr_en        (uio_in[0]),
        .rd_en        (uio_in[1]),
        .data_in      (ui_in),
        .data_out     (uo_out),
        .empty        (empty),
        .full         (full),
        .almost_empty (almost_empty),
        .almost_full  (almost_full)
    );

    // Status outputs on bidirectional pins
    assign uio_out = {
        2'b00,
        almost_full,
        almost_empty,
        full,
        empty,
        2'b00
    };

    // Bits 2-5 are outputs; remaining pins are inputs
    assign uio_oe = 8'b00111100;

    // Unused enable signal
    wire _unused = &{ena, 1'b0};

endmodule

`default_nettype wire
