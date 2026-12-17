## README.pdf

Code and data for the plant-level decarbonization pathways and mitigation cost of global oil
refineries
1. Overview
This document contains the core code and data to support the analysis of the articles on The
plant-level decarbonization pathways and mitigation cost of global oil refineries. It mainly
consists of several parts: cost prediction, retirement and new refinery model, plant-level
decarbonization pathways, calculation of oil refining costs, mitigation costs and mitigation
potentials, as well as uncertainty analysis.
Cost prediction:
(1) Cost prediction from 2021 to 2070 through Moore’s Law with the Stochastic Exponent
Method, taking post-combustion CCS at furnaces and boilers as an example.
Retirement and new refinery model:
(1) Refinery retirements, new capacity additions, and throughput projections in the oil refining
sector, 2021~2070.
Plant-level decarbonization pathways:
(1) Plant-level decarbonization pathways and mitigation cost of global oil refineries under CCS
retrofitting, CCS and clean hydrogen, accelerated deployment, bio-refinery as well as accelerated
deployment with bio-refinery scenarios based on the announced pledges scenario.
(2) Plant-level decarbonization pathways and mitigation cost of global oil refineries under CCS
retrofitting, CCS and clean hydrogen, accelerated deployment, bio-refinery as well as accelerated
deployment with bio-refinery scenarios based on the stated policy scenario.
Calculation of oil refining costs, mitigation costs and mitigation potentials:
(1) Calculating the emission reduction potential and mitigation costs of the oil refining sector at
refinery, national, regional, and global scales under CCS retrofitting, CCS and clean hydrogen,
accelerated deployment, bio-refinery as well as accelerated deployment with bio-refinery
scenarios based on the announced pledges scenario or stated policy scenario.
(2) Calculating the increase on oil refining costs at refinery, national, regional, and global scales
under CCS retrofitting, CCS and clean hydrogen, accelerated deployment, bio-refinery as well as
accelerated deployment with bio-refinery scenarios based on the announced pledges scenario or
stated policy scenario.
Uncertainty and sensitivity analysis:
(1) Analyzing uncertainty in CO2 emissions reduction of oil refining industry using Monte Carlo
methods.
(2) Analysing how refinery emission factors, mitigation potential and economic costs of
decarbonization technologies, as well as retrofitting year and period affect the sensitivity of CO2
emission reductions in the refining sector using Monte Carlo methods.
(3) Analyzing the uncertainty in mitigation costs of oil refining industry using Monte Carlo
methods.
(4) Analysing how refinery emission factors, mitigation potential and economic costs of

decarbonization technologies, as well as retrofitting year and period affect the sensitivity of
mitigation costs in the refining sector using Monte Carlo methods.
2. File Structure
(1) Cost prediction:
Code:
 Moore’s Law with the Stochastic Exponent Method.m
Input and output data:
Input data:
 Cost data.xlsx
Final and intermediate output data:
 Post combustion at furnaces and boilers.csv
(2) Retirement and new refinery model:
Code:
 retirement and new refinery model.R
Input and output data:
Announced pledges scenario
Input data:
 Announced Pledges.csv
Final and intermediate output data:
 Capacity of Announced Pledges from 2021 to 2070.csv
 runs of Announced Pledges from 2020 to 2070.csv
Stated policy scenario
Input data:
 Stated Policy.csv
Final and intermediate output data:
 Capacity of Stated Policy from 2021 to 2070.csv
 runs of Stated Policy from 2020 to 2070.csv
(3) Plant-level decarbonization pathways:
Announced Pledges Scenario
1. CCS retrofitting scenario
Code:
 CCS retrofitting scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 CCS retrofitting scenario.csv
2. CCS and clean hydrogen scenario

Code:
 CCS and clean hydrogen scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 CCS and clean hydrogen scenario.csv
3. Accelerated deployment scenario
Code:
 Accelerated deployment scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 Accelerated deployment scenario.csv
4. Bio-refinery scenario
Code:
 Bio-refinery scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 bio-refinery scenario.csv
5. Accelerated deployment with bio-refinery scenario
Code:
 Accelerated deployment with bio-refinery scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 accelerated deployment with bio-refinery scenario.csv
Stated Policy Scenario
Code:
 decarbonization pathway model for stated policy scenario.R
Input and output data:
Input data:
 Stated Policy Scenario.csv
Final and intermediate output data:
 CCS retrofitting scenario for Stated Policy Scenario.csv
 CCS and clean hydrogen scenario for Stated Policy Scenario.csv

 Accelerated deployment scenario for Stated Policy Scenario.csv
 Bio-refinery scenario for Stated Policy Scenario.csv
 Accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv
(4) Calculation of oil refining costs, mitigation costs and mitigation potentials
Announced Pledges Scenario
1. Calculation of oil refining costs
Code:
 data processing for oil refining costs.R
Input and output data:
Input data:
 CCS retrofitting scenario.csv
 CCS and clean hydrogen scenario.csv
 Accelerated deployment scenario.csv
 bio-refinery scenario.csv
 accelerated deployment with bio-refinery scenario.csv
Final and intermediate output data:
 A series of files describing the increase in oil refining costs at the refinery, national, regional,
and global levels under CCS retrofitting, CCS with clean hydrogen, accelerated deployment,
bio-refinery, and accelerated deployment with bio-refinery scenarios, based on the
Announced Pledges Scenario
2. Calculation of the emission reduction potential and mitigation costs of the oil refining sector
Code:
 mitigation cost and mitigation potential of oil refineries.R
Input and output data:
Input data:
 CCS retrofitting scenario.csv
 CCS and clean hydrogen scenario.csv
 Accelerated deployment scenario.csv
 bio-refinery scenario.csv
 accelerated deployment with bio-refinery scenario.csv
Final and intermediate output data:
 A series of files describing the emission reduction potential and mitigation costs of the oil
refining sector at the refinery, national, regional, and global levels under CCS retrofitting,
CCS with clean hydrogen, accelerated deployment, bio-refinery, and accelerated deployment
with bio-refinery scenarios, based on the Announced Pledges Scenario
Stated Policy Scenario
1. Calculation of oil refining costs
Code:
 decarbonization pathway model for stated policy scenario.R
Input and output data:
Input data:

 CCS retrofitting scenario for Stated Policy Scenario.csv
 CCS and clean hydrogen scenario for Stated Policy Scenario.csv
 Accelerated deployment scenario for Stated Policy Scenario.csv
 Bio-refinery scenario for Stated Policy Scenario.csv
 Accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv
Final and intermediate output data:
 A series of files describing the increase in oil refining costs at the refinery, national, regional,
and global levels under CCS retrofitting, CCS with clean hydrogen, accelerated deployment,
bio-refinery, and accelerated deployment with bio-refinery scenarios, based on the Stated
Policy Scenario
2. Calculation of the emission reduction potential and mitigation costs of the oil refining sector
Code:
 decarbonization pathway model for stated policy scenario.R
Input and output data:
Input data:
 CCS retrofitting scenario for Stated Policy Scenario.csv
 CCS and clean hydrogen scenario for Stated Policy Scenario.csv
 Accelerated deployment scenario for Stated Policy Scenario.csv
 Bio-refinery scenario for Stated Policy Scenario.csv
 Accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv
Final and intermediate output data:
 A series of files describing the emission reduction potential and mitigation costs of the oil
refining sector at the refinery, national, regional, and global levels under CCS retrofitting,
CCS with clean hydrogen, accelerated deployment, bio-refinery, and accelerated deployment
with bio-refinery scenarios, based on the Announced Pledges Scenario
(5) Uncertainty and Sensitivity analysis:
1. CCS and clean hydrogen scenario
Code:
 Uncertainty and sensitivity of CCS and clean hydrogen scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 A series of files documenting the uncertainty in CO2 emissions reductions and mitigation
costs for decarbonization pathways in the oil refining industry, as well as the sensitivity of
refinery emission factors, mitigation potential, and economic costs of decarbonization
technologies, and retrofitting year and duration, under the CCS and clean hydrogen scenario.
2. Accelerated deployment scenario
Code:
 Uncertainty and sensitivity of Accelerated deployment scenario.R
Input and output data:

Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 A series of files documenting the uncertainty in CO2 emissions reductions and mitigation
costs for decarbonization pathways in the oil refining industry, as well as the sensitivity of
refinery emission factors, mitigation potential, and economic costs of decarbonization
technologies, and retrofitting year and duration, under the accelerated deployment scenario.
3. Bio-refinery scenario
Code:
 Uncertainty and sensitivity of bio-refinery scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 A series of files documenting the uncertainty in CO2 emissions reductions and mitigation
costs for decarbonization pathways in the oil refining industry, as well as the sensitivity of
refinery emission factors, mitigation potential, and economic costs of decarbonization
technologies, and retrofitting year and duration, under the bio-refinery scenario.
4. Accelerated deployment with bio-refinery scenario
Code:
 Uncertainty and sensitivity of Accelerated deployment with bio-refinery scenario.R
Input and output data:
Input data:
 Announced Pledges Scenario.csv
Final and intermediate output data:
 A series of files documenting the uncertainty in CO2 emissions reductions and mitigation
costs for decarbonization pathways in the oil refining industry, as well as the sensitivity of
refinery emission factors, mitigation potential, and economic costs of decarbonization
technologies, and retrofitting year and duration, under the accelerated deployment with
bio-refinery scenario.
3. Environmental Requirements
R version: 4.3.1
RStudio Version: 2023.06.1
Matlab 2019
4. Instructions for use
In Matlab
 Step 1: Open and run Moore’s Law with the Stochastic Exponent Method.m. The script
employs Moore’s Law with the Stochastic Exponent Method to project the cost trajectories of
decarbonization technologies from 2021 to 2070 and to quantify the associated uncertainty.
In Rstudio

 Step 1: Open and run Retirement and new refinery model.R. This script projects refinery
retirements, new capacity additions, and throughput in the oil refining sector, 2021~2070
under the announced pledges scenario and stated policy scenario.
 Step 2: Open and run CCS retrofitting scenario.R, CCS and clean hydrogen scenario.R,
Accelerated deployment scenario.R, Bio-refinery scenario.R, Accelerated deployment with
bio-refinery scenario.R and decarbonization pathway model for stated policy scenario.R. This
script details plant-level decarbonization pathways and mitigation cost of global oil refineries
under CCS retrofitting, CCS and clean hydrogen, accelerated deployment, bio-refinery as
well as accelerated deployment with bio-refinery scenarios based on the announced pledges
scenario and stated policy scenario.
 Step 3: Open and run data processing for oil refining costs.R, mitigation cost and mitigation
potential of oil refineries.R and decarbonization pathway model for stated policy scenario.R.
This script conducts oil refining costs, mitigation costs and mitigation potentials of the oil
refining sector at refinery, national, regional, and global scales under CCS retrofitting, CCS
and clean hydrogen, accelerated deployment, bio-refinery as well as accelerated deployment
with bio-refinery scenarios based on the announced pledges scenario and stated policy
scenario.
 Step 4: Open and run Uncertainty and sensitivity of CCS and clean hydrogen scenario.R,
Uncertainty and sensitivity of Accelerated deployment scenario.R, Uncertainty and
sensitivity of bio-refinery scenario.R, and Uncertainty and sensitivity of Accelerated
deployment scenario.R. This script details the uncertainty in CO2 emissions reductions and
mitigation costs for decarbonization pathways in the oil refining industry, as well as the
sensitivity of refinery emission factors, mitigation potential, and economic costs of
decarbonization technologies, and retrofitting year and duration, under the CCS and clean
hydrogen scenario, accelerated deployment, bio-refinery as well as accelerated deployment
with bio-refinery scenarios.
5. Contact
Name: Shijun Ma
Email: shijun.ma.22@ucl.ac.uk