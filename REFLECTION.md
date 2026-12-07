# IS601 Final Project Reflection

**Student:** Md Navidul Islam
**Semester:** Fall 2026

## Project Summary

For my final project, I extended the Module 14 calculator
application by implementing exponentiation and modulus.
My objective was to introduce additional functionality
while preserving the existing BREAD operations,
authentication, and database integration.

## Implementation

I added arithmetic functions for both operations and
extended the calculation models and Pydantic schemas.
I also updated the dashboard, calculation details page,
and edit page to support the new calculation types.

The existing polymorphic model design allowed me to
introduce the new operations without modifying the
database table structure.

## Testing and Quality Assurance

I added 41 automated tests covering arithmetic functions,
model behavior, schema validation, and browser interactions.

I tested valid inputs and invalid scenarios, including
modulus by zero, incorrect operand counts, invalid
exponentiation, and numeric overflow.

The complete local test suite finished with 162 passing
tests. I also manually verified calculation creation,
viewing, editing, deletion, and error handling through
the browser.

## Challenges and Solutions

One challenge was maintaining consistency between frontend
and backend calculations, particularly for modulus with
negative operands. I addressed this by aligning the
frontend calculation preview with Python's modulo behavior.

Another challenge involved the Docker environment.
The web container initially failed because of a Uvicorn
import error. Rebuilding the Docker image without cached
layers resolved the issue.

I also configured a dedicated test database to isolate
automated testing from normal application data.

## Security and Deployment

The application retains JWT authentication, password
hashing, user-specific authorization, and input validation.

I configured GitHub Actions to automate testing, security
scanning, Docker image builds, and Docker Hub publication.
Docker Hub credentials are stored as GitHub Actions secrets.

## Lessons Learned

This project improved my understanding of extending an
existing application without breaking its functionality.
I gained practical experience with FastAPI, SQLAlchemy,
Pydantic validation, automated testing, Docker, and CI/CD.

I also learned the importance of testing both successful
operations and failure scenarios, maintaining consistent
frontend and backend behavior, and verifying application
functionality in a containerized environment.

## Future Improvements

Future improvements could include additional mathematical
operations, calculation history filtering, report exports,
and expanded automated test coverage.

## Conclusion

The final project successfully extends the original
calculator with two additional mathematical operations
while maintaining its existing BREAD functionality.
The implementation passed all 162 local automated tests
and was manually verified through the browser.
