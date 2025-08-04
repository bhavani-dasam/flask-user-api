# Refactoring and Restructure:
1: Converted project to Flask Application Factory pattern using create_app() in app/__init__.py.

2: Moved core app logic into an app/ package with the following structure:
   models/, routes/, services/, utils/


# Models:
3: Added User model in app/models/user_model.py with the following fields:
   id, name, email, password

2: Passwords are hashed using flask_bcrypt.   

# Routes
5: Created users_bp Blueprint in app/routes/users.py with endpoints:
   POST /users for user creation
   GET /users for retrieving all users

# Testing
6: Configured pytest for API testing in tests/test_users.py.

7: Implemented two test cases:
   test_create_user to verify user creation
   test_get_users to verify user list retrieval

8: Tests run using an isolated in-memory SQLite database for each test case.   