Backend Project

This is a Maestro College, AAS in AI Software Engineering backend project.

SETUP (run these in Windows PowerShell from the project root)

1. Clone the repository and move into the project folder:
   git clone https://github.com/dickinsonjeffrey-commits/backend-project.git
   cd backend-project

2. Create and activate the virtual environment:
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

3. Install dependencies:
   pip install -r requirements.txt

4. Create your environment file from the example:
   Copy-Item .env.example .env

5. Start the Flask server:

   Set the FLASK_APP for this project and run the server:

   $env:FLASK_APP = "backend_api:create_app"
   flask run

The API will be available at http://127.0.0.1:5000.

ENVIRONMENT VARIABLES

This project uses a .env file for local configuration. An example file is provided:

- .env.example → template with example values
- .env → your real local settings (ignored by Git)

To set up your env vars:

1. Copy the example file:
   Copy-Item .env.example .env

2. Open .env and update the values, for example:
   DATABASE_URL=sqlite:///dev.db
   JWT_SECRET=your-local-secret-value

MIGRATIONS (FUTURE WORKFLOW)

Database migrations will be managed with Flask-Migrate. When models are added later, the typical workflow will be:

   flask db init      # only once, when migrations are first created
   flask db migrate   # generate a migration script from model changes
   flask db upgrade   # apply migrations to the database