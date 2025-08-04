# init_db.py

from app import db, create_app
from app.models.user_model import User

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    users = [
        User(name='John Doe', email='john@example.com', password='password123'),
        User(name='Jane Smith', email='jane@example.com', password='secret456'),
        User(name='Bob Johnson', email='bob@example.com', password='qwerty789')
    ]

    db.session.bulk_save_objects(users)
    db.session.commit()

    print("✅ Database initialized with sample data.")
