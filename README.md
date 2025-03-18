# ETL Workflows

## Introduction
ETL (Extract, Transform, Load) workflows are essential in data engineering, enabling efficient data movement from source systems to target data warehouses. This document provides an overview of ETL design patterns and workflow strategies, including variations in code location, transformation placement, and push vs. pull mechanisms.

![etl workflow perspectives](https://github.com/user-attachments/assets/2d8f2433-1633-4684-97ce-ebc6dcdc441d)

## ETL Design Patterns
![etl design patterns](https://github.com/user-attachments/assets/f0c5436e-5dc7-4b70-afdf-a62759077df9) from [Software Architecture Academy YouTube Channel](https://www.youtube.com/@SoftwareArchitectureAcademy/playlists)


### Patterns by Location of ETL Code
![pattern by etl code location](https://github.com/user-attachments/assets/3ca6403f-44fc-415e-9df3-4cb50ba2ac46)

1. **ETL Code at Source System** – ETL logic is implemented directly within the source database.
2. **ETL Code at Target Data Warehouse** – Transformation logic is executed at the target warehouse.
3. **ETL Code at Dedicated ETL Server** – ETL is performed in an intermediate server before loading.

### Patterns by Location of Transformation
![etl vs elt](https://github.com/user-attachments/assets/1b13a6dc-d37a-4f2a-a122-910b0d29dc84)

4. **ETL - Transformations on Stage** – Data transformations occur in a staging area before being loaded.
5. **ETL - Transformations in Memory** – Data is processed in memory before being loaded into the target.
6. **ELT (Extract, Load, Transform)** – Data is first loaded into the target and transformed afterward.

### Push vs. Pull Patterns
![push vs pull etl](https://github.com/user-attachments/assets/f939fb96-9716-490f-8c05-af4413dea73a)

7. **Trigger-Based Push** – Data is pushed to the target based on event triggers.
8. **Schedule-Based Push** – Data is pushed to the target on a scheduled basis.
9. **Schedule-Based Pull** – The ETL system pulls data at scheduled intervals.
10. **Logs-Based Pull** – Data is pulled based on log-based change capture.

## ETL vs. ELT
- **ETL** follows a process where data is transformed before being loaded into the target warehouse.
- **ELT** loads raw data first and then performs transformations within the warehouse, leveraging its computational power.

## Workflow Implementation
For Python-based ETL workflows, commonly used libraries include:
- **SQLAlchemy** for database connectivity
- **Pandas** for data transformation
- **Airflow** for workflow orchestration
- **Bash scripting** for automation tasks

## Monitoring & Logging
Effective ETL workflows should incorporate logging and monitoring mechanisms to track data movement, errors, and performance.

## Conclusion
Choosing the right ETL workflow depends on business needs, infrastructure, and performance considerations. Whether opting for ETL, ELT, or hybrid approaches, understanding transformation locations and data movement strategies is crucial.

