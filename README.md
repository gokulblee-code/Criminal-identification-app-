# 🚨 Centralized Criminal Identification & Law Enforcement Management System (CCIS)

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Architecture](https://img.shields.io/badge/Architecture-MVT%20%7C%204--Tier%20RBAC-blueviolet?style=for-the-badge)](https://github.com/gokulblee-code/Criminal-identification-app-)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

A full-stack, enterprise-grade law enforcement record and criminal profiling platform built on Python and Django. CCIS digitizes the complete police workflow lifecycle—from citizen FIR filings and multi-tier investigative tracking to photographic criminal dossiers, biometric staff attendance, station operational management, and citizen-police communications.

---

## 📑 Table of Contents
- [System Architecture](#-system-architecture)
- [Key Features](#-key-features)
- [Role-Based Access Control (RBAC)](#-role-based-access-control-rbac)
- [Data Model & Database Schema](#-data-model--database-schema)
- [Tech Stack](#-tech-stack)
- [Getting Started & Installation](#-getting-started--installation)
- [Future AI Roadmap](#-future-ai-roadmap)
- [Developer & Community](#-developer--community)
- [License](#-license)

---

## 🏛️ System Architecture

CCIS is architected on Django's Model-View-Template (MVT) pattern with decoupled role-based security layers, strict session segregation, and dedicated media routing for high-resolution suspect dossiers.

```mermaid
flowchart TD
    subgraph Portal["🏛️ Multi-Tier Access Layer"]
        A["Headquarters / SuperAdmin"]
        B["Station Administration"]
        C["Investigation Officers / Staff"]
        D["Public Citizen Portal"]
    end

    subgraph Core["⚙️ Django 5.2 MVT Engine"]
        E["Role-Based Authentication & Session Router"]
        F["Statutory 28-Field FIR Processor"]
        G["Photographic Criminal Dossier Registry"]
        H["Investigation Lifecycle & Case Tracking"]
        I["Encrypted Citizen-Police Messaging"]
        J["Internal Station Operations"]
    end

    subgraph Storage["💾 Persistence & Media Store"]
        K[("SQLite3 / PostgreSQL DB")]
        L["Media Store: /criminal_photos/"]
    end

    A --> E
    B --> E
    C --> E
    D --> E

    E --> F
    E --> G
    E --> H
    E --> I
    E --> J

    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
    G --> L
```

---

## ✨ Key Features

### 1. 🔍 Photographic Criminal Identification & Dossier Registry
* **Digital Suspect Registry**: Upload and store high-resolution mugshots with aliases, identifying marks, and criminal history.
* **Instant Client-Side Search Engine**: Real-time fuzzy query filtering across criminal names and crime records on `keyup` without round-trip latency.
* **Alert States**: High-priority alert indicators for wanted suspects, dangerous offenders, and missing persons.

### 2. 📝 Statutory 28-Field FIR System
* **Comprehensive First Information Report Processing**: Digitizes formal legal filings covering incident coordinates, complaint narrative, suspect descriptions, witness accounts, and officer assignments.
* **Station Routing**: Automatically assigns incoming FIRs to the local jurisdiction's station ledger.

### 3. 📈 Real-Time Investigation Lifecycle Tracking
* **Milestone Updates**: Officers log timestamped investigation updates, evidentiary progress notes, and case status changes (`Pending`, `Under Investigation`, `Charge Sheet Filed`, `Closed`).
* **Citizen Tracking Portal**: Citizens can monitor their investigation status transparently with case tokens.

### 4. 💬 Encrypted Citizen-Police Direct Chat
* Two-way secure messaging module connecting reporting citizens directly with assigned station officers to request evidence, share updates, or schedule statements.

### 5. 🛡️ Police Station Internal Operations
* **Attendance Management**: Daily biometric and shift attendance logging for station personnel.
* **Personnel Promotions & Hierarchy**: Administrative tracking of officer ranks, station assignments, and duty rosters.
* **Payroll & Salary Tracking**: Integrated salary disbursement ledger.

---

## 👥 Role-Based Access Control (RBAC)

| User Role | Responsibilities & Permissions |
| :--- | :--- |
| **System Admin** | Approves/authorizes newly registered police stations, global oversight of all nationwide FIRs, system audits, and station administrative controls. |
| **Station Admin** | Manages local station officers, assigns investigators, reviews station FIRs, approves staff leave/promotions, and generates incident reports. |
| **Police Officer / Staff** | Enters suspect mugshots, updates investigation logs, marks daily duty attendance, and handles live inquiries from citizens. |
| **Public Citizen** | Files statutory FIRs, registers civil complaints, checks public wanted notices, tracks case progress, and chats with station officers. |

---

## 🗄️ Data Model & Database Schema

The core domain model comprises **11 interconnected entities**:

* **`Login`**: Central authentication table handling role delegation (`Admin`, `Station`, `Staff`, `User`).
* **`Stationregistration`**: Station credentials, geographic coordinates, jurisdiction boundaries, and verification status.
* **`Staff`**: Officer profiles, badge designations, rank, and station assignment.
* **`User`**: Citizen demographic and identity records.
* **`fir`**: 28-column statutory legal documentation object.
* **`Caseregistration`**: Citizen incident reports and dispute filings.
* **`Case_status`**: Incident tracking progress logs and judicial status entries.
* **`Criminallist`**: Mugshot images (`criminal_photos/`), biographical data, and offense history.
* **`Attendance`**: Station officer shift logs and timestamped roll calls.
* **`Salary`**: Officer compensation details and disbursement history.
* **`Chat`**: Threaded message ledger between citizens and police personnel.

---

## 🛠️ Tech Stack

* **Backend Framework**: [Django 5.2](https://www.djangoproject.com/) (Python 3.10+)
* **Database**: SQLite3 (Development) / Compatible with PostgreSQL & MySQL for production
* **Frontend**: Responsive HTML5, CSS3 Glassmorphism, Vanilla ES6+ JavaScript
* **Image Processing**: [Pillow](https://python-pillow.org/) (Secure multipart image handling)
* **Architecture**: Model-View-Template (MVT), Role-Based Session Routing

---

## 🚀 Getting Started & Installation

### Prerequisites
* **Python 3.10 or higher** installed on your system
* **Git** installed

### 1. Clone the Repository
```bash
git clone https://github.com/gokulblee-code/Criminal-identification-app-.git
cd Criminal-identification-app-
```

### 2. Set Up a Virtual Environment
```bash
# Windows (PowerShell)
python -m venv env
.\env\Scripts\activate

# Linux / macOS
python3 -m venv env
source env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations & Initialize Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (System Admin)
```bash
python manage.py createsuperuser
```

### 6. Launch the Development Server
```bash
python manage.py runserver
```

Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

---

## 🤖 Future AI Roadmap

- [ ] **OpenCV Deep Learning Face Matcher**: Integrate automated Haar Cascade / SSD face detector and FaceNet 128-d embeddings to match crime scene imagery against the `Criminallist` mugshot database.
- [ ] **Automated Biometric Alert Engine**: Push real-time CCTV notification hooks when suspect similarity score exceeds 85%.
- [ ] **Geo-Spatial Crime Heatmaps**: Leaflet.js / Mapbox integration mapping FIR coordinates across municipal boundaries.
- [ ] **Automated AI Evidence Redaction**: PII and civilian face blurring on evidence uploads using YOLOv8-face.

---

## 👨‍💻 Developer & Community

Developed with passion by **GokulBlee** — *Vibe Code Developer in Any Language with Core Logic*.

* **GitHub**: [@gokulblee-code](https://github.com/gokulblee-code)
* **Live Portfolio**: [gokulblee-code.github.io/portfolio](https://gokulblee-code.github.io/portfolio/)
* **Discord Community**: [The Vibe Code Hub](https://discord.gg/yem2HkTGN)

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
