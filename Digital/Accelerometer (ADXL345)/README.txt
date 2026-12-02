Directory Breakdown:
	1. Python Scripts - Contains python code to be ran on user's pc to receive and interpret UART signals transmitted from the ADXL345 accelerometer.
		Usage: python <script.py> COMx
		1a. plot_histogram.py - Used in conjuction with uart_reciever.py to log data points, store them in a date-marked CSV, and simultaneously display them live in a histogram format (1 for each variable).
		1b. plot_readout.py - Used in conjuction with uart_reciever.py to log data points, store them in a date-marked CSV, and simultaneously display them live in a plot over time. Each variable is given its own plot line and color.
		1c. terminal_readout.py - Used in conjuction with uart_reciever.py to log data points, store them in a date-marked CSV, and simultaneously display them live in the terminal. Ctrl+C to exit.
		1d. uart_reciever.py - Must be ran first to receive the UART signals from the COM port that the FPGA is plugged into. You can find the specific COM port using Device Manager on Windows. 
		Usage: python view_csv.py adxl345_MMDDYYYY_HHMM.csv
		1e. view_csv.py - Displays a dashboard of information using the graphs found in plot_histogram & plot_readout. Uses the data points found in the csv passed to it, and automatically adjusts its scales for any number of data points.

	2. VHDL Project Code
		2a. Accelerometer Project.xpr - The archived Vivado 2020.2 project used to read the ADXL345's outputted data, then pass it via UART to the users PC. Must be extracted, then opened with Vivado. 
	
	3. Documentation
		3a. Capturing data using the ADXL345 Accelerometer.pptx - Powerpoint explaining how to flash the FPGA board, transmit ADXL345 accelerometer data to a PC, and to display & interpret accelerometer data.
