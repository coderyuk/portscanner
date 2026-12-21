both the scripts are tested under the same lab setup (the guild to setting up the environment is listed in the /help/port_scanner_lab_setup_expected_results.md)

postscanner 1 ----- synchronous setup

![portscanner1.py](../assets/testresult1.png)

the speed was 17 seconds

portscanner 2 ------ in things was are using the concurrent.futures module to use threading

![portscanner2.py](../assets/testresult2.png)

the speed was 11 seconds

we also need to note that the we setup a port that was dropping the packets and had a time limit of 10 seconds which was unavoidable  
considering this fact we can conclude that the portscanner2 is significantly faster then the portscanner1
