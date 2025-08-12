# Parinama Access Provisioning API - Design Document

## Overview

Parinama’s business logic centers around managing access for students to learning modules, supervised by instructors.

### Core Entities

- **Student**
- **Instructor**
- **Module**
- **Access (Enrollment/Assignment)**

### Typical Flow

1. Admin creates modules (Math, Reading, etc.)
2. Students are added to the system
3. Instructors are assigned modules
4. Admin provisions access (student enrolled in module, assigned to instructor)
5. Instructors can view/manage their students and modules

## ERD

![ERD](erd.png)

## Sequence Diagram

![Sequence Diagram](sequence_diagram.png)

## Test Plan

- Unit tests: models, CRUD, auth
- Endpoint tests: happy path and edge cases
- CI pipeline: lint, test, build

## Iterations

- v1: CRUD and basic auth
- v2: Assignment logic, audit logging

## Technologies

- Python 3.10+
- FastAPI
- PyTest
- GitHub Actions
- AWS (deployment-ready)