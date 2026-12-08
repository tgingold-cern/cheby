library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity avalon_ro is
  port (
    clk                  : in    std_logic;
    reset                : in    std_logic;
    readdata             : out   std_logic_vector(31 downto 0);
    writedata            : in    std_logic_vector(31 downto 0);
    byteenable           : in    std_logic_vector(3 downto 0);
    read                 : in    std_logic;
    write                : in    std_logic;
    readdatavalid        : out   std_logic;
    waitrequest          : out   std_logic;

    -- REG register
    register_i           : in    std_logic_vector(31 downto 0)
  );
end avalon_ro;

architecture syn of avalon_ro is
  signal rst_n                          : std_logic;
  signal rd_req                         : std_logic;
  signal rd_ack                         : std_logic;
  signal wr_req                         : std_logic;
  signal wr_ack                         : std_logic;
  signal wait_int                       : std_logic;
begin
  rst_n <= not reset;
  process (clk) begin
    if rising_edge(clk) then
      if rst_n = '0' then
        wait_int <= '0';
      else
        wait_int <= (wait_int or (read or write)) and not (rd_ack or wr_ack);
      end if;
    end if;
  end process;
  process (clk) begin
    if rising_edge(clk) then
      if rst_n = '0' then
        rd_req <= '0';
        wr_req <= '0';
      else
        rd_req <= read and not wait_int;
        wr_req <= write and not wait_int;
      end if;
    end if;
  end process;
  readdatavalid <= rd_ack;
  waitrequest <= wait_int;

  -- Register register

  -- Process for write requests.
  process (wr_req) begin
    -- Reg register
    wr_ack <= wr_req;
  end process;

  -- Process for read requests.
  process (rd_req, register_i) begin
    -- By default ack read requests
    readdata <= (others => 'X');
    -- Reg register
    rd_ack <= rd_req;
    readdata <= register_i;
  end process;
end syn;
