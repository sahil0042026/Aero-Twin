LS-94 TEST DATABASE READE-ME – Rev. 20260302
Data package content
This data package contains:
This READ_ME file
The database of all provided tests: tests_list.xlsx
Three folders:
“0- geometry”: it contains an Excel file providing the profile and cooling system geometry in staggered and “X-Y” configurations.
“1- aerodynamics”: all the test data for only aerodynamic tests with and without injection
“2- heat transfer”: all the test data for only heat transfer tests with and without injection
Cascade Geometry
Cooling system geometry
Measurement planes locations
Typical test file structure
Tests measurement files are provided in ASCII format and named according to the adopted test coding convention. An Excel file is provisioned to allow for a direct link between the test code and the main stream and cooling conditions tested (tests_list.xlsx). This is organized in different tabs according to the type of test:
Aero_no_inj: aerodynamic performance tests with no injection
Aero_SS: aerodynamic performance tests with SS injection
Aero_PS: aerodynamic performance tests with PS injection
Thermal_no_inj: heat transfer tests with no injection
Thermal_SS: heat transfer performance tests with SS injection
Thermal_PS: heat transfer performance tests with PS injection
A typical measurement file is shown in the following table. It consists of three parts, colored in grey (in the first column) for the sake of clarity.
Part 1 reports all the relevant macro test parameters such as:
Test identifier
Inlet total temperature (T01) and pressure (P01).
Inlet static pressure (P1).
Exit isentropic Mach (M2s) and Reynolds (Re2s) numbers, by mean of which the domain exit static quantities can be imposed.
The inlet free stream turbulence intensity (Tu%): the corresponding length scale can be retrieved by the plots provided in the Turbulence Characterization section.
Twav,in is the vane average wall temperature prior to the test start (shutter opening). This parameter can be employed as initial boundary conditions within a transient simulation, replicating exactly the experiment. The heat transfer coefficient distribution can then be retrieved following the procedure outlined in section “Convective heat transfer measurements”.
Part 2 reports all the cooling parameters for the three central vanes of the cascade (i.e. Blade 2, blade 3 and blade 4). The reader is referred to the following section for the definition of the different cooling parameters. 
Part 3 is devoted to space-resolved data. In the presented case, for both suction and pressure side, the curvilinear abscissa S of the sensor location is provided in the first column. Twin is the local initial wall temperature prior to test start while h coincides with the local forced convection heat transfer coefficient.
The curvilinear abscissa S is defined according to the following computational procedure
When aerodynamic measurements are considered, this part is replaced by the pitch-wise distribution  along the probe traversing path of the local static pressure (P2), total pressure (P02) and blade-to-blade flow angle (α2).
Definitions
Kinetic energy loss coefficient – no injection tests
Thermodynamic loss coefficient – injection tests
Computation of cooling parameters
The computation of the cooling parameters can be split into three main sections: the orifice side, the blade side and the holes exit conditions. With respect to the following figureError! Reference source not found., the list of measured quantities is the following:
T0c : cooling total temperature
P0,collector: total pressure upstream of sonic orifice
P0c,up: total pressure upstream of injection plenum
P0c,down: total pressure downstream of injection plenum 
Pinf: static pressure at the exit of the cooling holes. 
Pinf was measured by running a test without injection and by leaving the transducers connected. It corresponds to an average between the two rows of holes and all over the full span of the injection holes. Table 1 and Table 2 report the value of  for all the considered isentropic exit Mach numbers, for the suction side injection case and the pressure side injection case respectively.
Table 1: suction side cooling,  at variable isentropic exit mach number.
Table 2: Pressure side cooling,  at variable isentropic exit mach number.
On the orifice side, the overall coolant mass flow is computed. This is achieved by assuming (and verifying during tests) choked conditions in the throat. The throat test section was measured at the microscope. Hereafter the full set of equations employed. 
On the blade side, we aim at the computation of the cooling holes discharge coefficient. This is achieved through the following set of equations.
The total pressure in the feeding chamber results from the average between the total pressure measurements downstream of the sonic orifice. 
The isentropic exit Mach number for each hole is computed leveraging Pinf, the static pressure acting at the film cooling holes exit section.
Exploiting isentropic flow relations, the isentropic static temperature, isentropic density and velocity at the holes exit section are computed as follows:
The computation of the isentropic cooling mass flow exiting the holes, allows to derive the discharge coefficient for each tested condition.
Finally, leveraging the measured coolant mass flow  and the so computed isentropic coolant mass flow through the holes , the blowing ratio can be computed as follows:
The computation of the main stream holes exit conditions (subscript inf) reads as follows.

--- TABLE 1 ---
 | 

--- TABLE 2 ---
 | 

--- TABLE 3 ---
 | 

--- TABLE 4 ---
1 | Test  |  T01 [K]  |  P1 [Pa]  |  P01 [Pa]  |  Tu [%]   |  M2s   |  Re2s  |  Twav,in [K]  |  Twav,in [K] 
1 | TF010213  | 407.4 | 258056 | 262635 | 5.3 | 0.828 | 1639345 | 293.2 | 293.2
 |    |  |  |  |  |  |  |  | 
 |    |  |  |  |  |  |  |  | 
2 | Blade |  Pinf [Pa]  |  T0c [K]  |  P0c [Pa]  |  mc [g/s]  |  rhoc [kg/m3]   |  BR  |  Cd 
2 | 2 | 261059 | 302.7 | 269492 | 1.2 | 3.097 | 1.155 | 0.431
2 | 3 | 261059 | 306.8 | 266788 | 1.2 | 3.024 | 1.152 | 0.524
2 | 4 | 261059 | 304.8 | 269750 | 1.9 | 3.079 | 1.799 | 0.655
 |    |  |  |  |  |  |  |  | 
3 | Suction Side  | Suction Side  | Suction Side  |   | Pressure Side  | Pressure Side  | Pressure Side  |  | 
3 | S [mm]  |  Twin [K]  |  h [W/m2K]  |   |  S [mm]  |  Twin [K]  |  h [W/m2K] |  | 
3 | 0 | 291.6 | 898.51 |   | 1.51 | 293.2 | 830.26 |  | 
3 | 1.52 | 293.2 | 787.64 |   | 3.5 | 292.6 | 568.91 |  | 
3 | 3.51 | 292.4 | 717.75 |   | 6 | 292 | 437.05 |  | 
3 | 6 | 292.3 | 675.73 |   | 13.64 | 292.9 | 427.09 |  | 
3 | 9.41 | 292.2 | 645.43 |   | 17.46 | 292.6 | 293.79 |  | 
3 | 19.63 | 292.2 | 587.25 |   | 21.28 | 292.6 | 328.86 |  | 
3 | 23.04 | 292.9 | 1137.18 |   | 25.1 | 292.7 | 357.29 |  | 
3 | 26.44 | 292.9 | 1066.61 |   | 28.92 | 292.8 | 399.88 |  | 
3 | 29.85 | 292.9 | 1029.36 |   | 32.74 | 293.4 | 443.31 |  | 
3 | 33.26 | 292.3 | 958.78 |   | 36.56 | 293.6 | 492.13 |  | 
3 | 36.66 | 293.1 | 982.78 |   | 40.38 | 293.8 | 535.76 |  | 
3 | 40.07 | 292.9 | 947.17 |   | 44.2 | 293.8 | 588.97 |  | 
3 | 43.48 | 293 | 916.53 |   | 48.02 | 294.1 | 617.65 |  | 
3 | 46.88 | 293.1 | 923.95 |   | 51.84 | 293.6 | 762.78 |  | 
3 | 50.29 | 293.2 | 923.72 |   | 55.66 | 294.4 | 869.77 |  | 
3 | 53.7 | 293.2 | 901.68 |   | 59.48 | 294 | 905.41 |  | 
3 | 57.1 | 294 | 908.84 |   | 63.3 | 294 | 802.12 |  | 
3 | 60.51 | 293.5 | 896.16 |  |  |  |  |  | 
3 | 63.92 | 293.6 | 899 |  |  |  |  |  | 
3 | 67.33 | 294 | 879.08 |  |  |  |  |  | 
3 | 70.73 | 293.9 | 874.49 |  |  |  |  |  | 
3 | 74.14 | 294.1 | 857.32 |  |  |  |  |  | 
3 | 77.55 | 294.1 | 857.98 |  |  |  |  |  | 
3 | 80.95 | 294.7 | 806.65 |  |  |  |  |  | 
3 | 84.36 | 294.2 | 791.23 |  |  |  |  |  | 

--- TABLE 5 ---
M2s |  | 
0.7 | 0.7312 | ±0.0039
0.9 | 0.6895 | ±0.0037
1 | 0.6861 | ±0.0036
1.1 | 0.6850 | ±0.0033

--- TABLE 6 ---
M2s |  | 
0.7 | 0.9897 | ±0.0037
0.9 | 0.9899 | ±0.0041
1.0 | 0.9913 | ±0.0044