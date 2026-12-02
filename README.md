# Iluikali — Biomedical Telemetry & Fatigue Monitoring Prototype

**NASA Space Apps Challenge 2026 (CDMX) — Team: Error en Capa 8**  
**Challenge:** Monitoring Software for Astronauts on Space Missions

## Overview
During long-duration space missions—where radio latency to Earth can reach up to 40 minutes—astronauts cannot wait for ground control to detect physiological deterioration. Current monitoring dashboards often cause cognitive overload by displaying excessive real-time graphs simultaneously.

**Iluikali** is a 48-hour hackathon prototype designed for 4-astronaut squads. It structures physiological telemetry into three low-cognitive-load views (**Health, Sleep, and Mind**) to translate biomedical data into preventive actions before burnout or physical degradation leads to critical human error.

## Key Components
* **Biomedical Processing Engine (`astra_bioprocessor.py`):** Python script modeling an **Autonomic Fatigue Index (AFI)** based on Heart Rate Variability (HRV) drops and Cortisol elevation, combined with bone-remodeling thresholds (Osteocalcin vs. NTx) to flag early-stage risk (`NOMINAL`, `WARNING_FATIGUE`, `CRITICAL_ALERT`).
* **Simulated Dataset (`ASTRA_Bioprocessed_Data.csv`):** Structured biomedical telemetry calibrated against baseline ranges from the NASA Open Science Data Repository (OSDR).
* **Squad Dashboard Prototype (`Website/`):** Front-end layout separating dynamic vital signs (heart rate, respiration, SpO2) from static or slow-trend indicators (temperature, sleep cycles, bone turnover) to minimize visual noise.
## Note: Ntx was a conceptual Design.
> **Scope Note:** Non-invasive biochemical sensing (sweat/urine spectroscopy for Cortisol and Osteocalcin/Ntx) and haptic shirt alerts are modeled conceptually as part of the target hardware architecture; the current repository implements the software interface and Python data-processing simulation.

## Repository Structure
* `astra_bioprocessor.py` — Core Python logic for physiological thresholding and fatigue scoring.
* `ASTRA_Bioprocessed_Data.csv` — Processed telemetry output dataset.
* `Website/` — Web dashboard interface prototype.
* `documentacion/` & `information-flux.md` — System architecture, requirements, and data-flow documentation.

## Team & Roles
* **Santiago Israel Hernández Morales (`@Santiax99K`):** Biomedical architecture, NASA OSDR baseline calibration, and Python bioprocessing logic (`astra_bioprocessor.py`).
* **Adrian Thibaud (`@Adrienius01`):** Software development, dashboard layout, and repository integration.
* **Matias L (`@Lamdevelopper`):** Project leadership, software architecture, and system integration.
* **Antonio M & Akira M:** Research, UX concepts, and documentation.

## NASA Data & Resources
* [NASA Space Apps 2026 — Health Monitoring Software Challenge](https://www.spaceappschallenge.org/2026/challenges/health-monitoring-software/?tab=resources)
* [NASA OSDR — OSD-571 (Plasma Dataset)](https://osdr.nasa.gov/bio/repo/data/studies/OSD-571)
* [NASA OSDR — OSD-575 (Serum Dataset)](https://osdr.nasa.gov/bio/repo/data/studies/OSD-575)
* [NASA Task Load Index (NASA-TLX)](https://www.nasa.gov/human-systems-integration-division/nasa-task-load-index-tlx/)

## License
Distributed under the MIT License. See `LICENSE` for more information.
