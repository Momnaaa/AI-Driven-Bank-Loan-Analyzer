# Development Environment Setup

## Project Requirements

Install these tools before starting development:

- Python 3.11
- Node.js and npm
- PostgreSQL 19
- Git
- Visual Studio Code

## Backend Setup

Open the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
py -3.11 -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Frontend Setup

Open a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed in the terminal.

## Important Notes

- Never upload `.env` files or passwords to GitHub.
- Do not upload the `.venv` or `node_modules` folders.
- Each team member must install the required software on their own computer.
- Follow the project's agreed software versions.