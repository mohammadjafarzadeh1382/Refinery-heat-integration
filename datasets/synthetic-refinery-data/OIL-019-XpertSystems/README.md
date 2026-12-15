# OIL-019 Synthetic Refinery Process Dataset (Sample) – source register

## Upstream source
- Publisher: XpertSystems.ai
- Hugging Face dataset: https://huggingface.co/datasets/xpertsystems/oil019-sample
- Dataset card: https://huggingface.co/datasets/xpertsystems/oil019-sample/blob/main/README.md
- Sample version: 1.0.0; schema oil019.v1; default seed 42; generated 22 May 2026.
- License stated by publisher: CC-BY-NC-4.0 (non-commercial).
- Reported total size: 14.8 MB; 210,820 rows across eight CSV files.
- Current upstream revision: `a57667616d96ded1ea754097b08ae5c0871013b8`.

## Reported tables
| File | Rows | Columns | Reported scope |
|---|---:|---:|---|
| refinery_units.csv | 360 | 5 | Unit master: refinery, unit type, throughput, status |
| distillation_columns.csv | 25,500 | 6 | CDU/VDU tray-level temperature, pressure, reflux and timestamp |
| cracking_operations.csv | 18,400 | 6 | FCC/hydrocracker reactor conditions and coke |
| process_control_loops.csv | 108,000 | 6 | PID process-variable / setpoint snapshots |
| heat_exchanger_network.csv | 43,200 | 5 | Exchanger inlet/outlet temperatures, fouling factor, heat duty |
| refinery_alarm_events.csv | 5,000 | 6 | Alarm events |
| blending_operations.csv | 10,000 | 5 | Product blending properties |
| refinery_labels.csv | 360 | 4 | Unit-level ML labels |

## What it can and cannot support
The publisher explicitly tags the dataset as **Synthetic**. Its sample claims 30 refinery IDs and 360 process units, but these should not be described as observations from 30 operating refineries. The dataset was generated with a deterministic seed and marginal Gaussian/uniform sampling.

Potential limited use:
- software pipeline and schema tests;
- development of exploratory plots and data joins;
- synthetic test cases for feature preprocessing;
- non-evidentiary prototyping of exchanger anomaly/fouling workflows.

Do **not** use it as measured plant data, independent refinery validation, real fouling-progression data or proof of physical model generalization.

## Publisher-disclosed limitations
The dataset card explicitly warns:
1. Coker, Reformer and Hydrotreater unit types lack detailed operating tables.
2. Blending rows are not linked to specific refinery/unit IDs.
3. Optimization/anomaly/shutdown labels are independently sampled and have no feature coupling.
4. Distillation tray temperatures do not have a realistic tray-to-tray temperature gradient.
5. The maintenance fraction is around 24%, higher than the stated real refinery utilization expectation.
6. Control-loop rows represent a single per-unit loop/time index rather than genuine multi-loop networks.
7. Heat-exchanger fouling factor is sampled uniformly and is not conditioned on operating time, temperature or service; it is not a time-evolving fouling series.
8. Alarm classes are sampled roughly uniformly rather than with operationally realistic class imbalance.

These limitations are reproduced from the dataset card and materially constrain scientific use.

## Archival status
The complete CSV binaries were **not** transferred into this GitHub repository during this acquisition. The 43,200-row heat-exchanger table was viewable through Hugging Face's web preview (file size about 2.23 MB), but the local binary transfer endpoint was inaccessible from this execution environment. This folder contains provenance and assessment only; it does not pretend the CSV files are present.

The publisher's license is CC-BY-NC-4.0. Non-commercial research use requires proper attribution and compliance with the license; commercial reuse is not covered.

## Citation
XpertSystems.ai (2026). *OIL-019: Synthetic Refinery Process Dataset (Sample)*, version 1.0.0. https://huggingface.co/datasets/xpertsystems/oil019-sample
