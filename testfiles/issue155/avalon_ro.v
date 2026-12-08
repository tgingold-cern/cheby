
module avalon_ro
  (
    input   wire clk,
    input   wire reset,
    output  reg [31:0] readdata,
    input   wire [31:0] writedata,
    input   wire [3:0] byteenable,
    input   wire read,
    input   wire write,
    output  wire readdatavalid,
    output  wire waitrequest,

    // REG register
    input   wire [31:0] register_i
  );
  wire rst_n;
  reg rd_req;
  reg rd_ack;
  reg wr_req;
  reg wr_ack;
  reg wait_int;
  assign rst_n = ~reset;
  always @(posedge(clk))
  begin
    if (!rst_n)
      wait_int <= 1'b0;
    else
      wait_int <= (wait_int | (read | write)) & ~(rd_ack | wr_ack);
  end
  always @(posedge(clk))
  begin
    if (!rst_n)
      begin
        rd_req <= 1'b0;
        wr_req <= 1'b0;
      end
    else
      begin
        rd_req <= read & ~wait_int;
        wr_req <= write & ~wait_int;
      end
  end
  assign readdatavalid = rd_ack;
  assign waitrequest = wait_int;

  // Register register

  // Process for write requests.
  always @(wr_req)
  // Reg register
  wr_ack = wr_req;

  // Process for read requests.
  always @(rd_req, register_i)
  begin
    // By default ack read requests
    readdata = {32{1'bx}};
    // Reg register
    rd_ack = rd_req;
    readdata = register_i;
  end
endmodule
