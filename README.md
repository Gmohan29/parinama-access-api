# Parinama Access Provisioning API

Welcome to Parinama's Access Provisioning API! Parinama is an edutech platform inspired by Kumon, helping students unlock their potential through progressive learning modules.

## What does this API do?

- Manage Students, Instructors, and Learning Modules
- Secure access provisioning to modules (enrollments, assignments)
- JWT-based authentication
- CRUD endpoints for all core entities
- Full PyTest suite (with fixtures/mocks)
- Automated CI via GitHub Actions
- Rich documentation: ERD, sequence diagrams, test plan

## Example Use Case

- Admin provisions access for a student to a Math module, assigns an instructor
- Instructor can manage a student’s enrollment and progress
- Students see their assigned modules and instructors

## Get Started

```sh
git clone https://github.com/Gmohan29/parinama-access-api.git
cd parinama-access-api
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Reference

- Interactive docs: `http://localhost:8000/docs`

## Documentation

- [Design Doc](docs/design.md)
- [ERD](docs/erd.png)
- [Sequence Diagram](docs/sequence_diagram.png)

## Contributing

PRs and issues welcome!
