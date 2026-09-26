from app import create_app
from app.models import db, User, Institution, Assignment
from datetime import datetime

app = create_app()
with app.app_context():
    inspector = User.query.filter_by(email="ram@drishti.in").first()
    if not inspector:
        inspector = User.query.filter_by(username="inspector_ram").first()
        
    ngo = Institution.query.filter_by(name="NGO 3").first()
    
    if not inspector:
        print("Error: Inspector Ram not found.")
    elif not ngo:
        print("Error: NGO 3 not found.")
    else:
        existing = Assignment.query.filter_by(inspector_id=inspector.id, institution_id=ngo.id, status="pending").first()
        if existing:
            print("Already assigned and pending.")
        else:
            assignment = Assignment(inspector_id=inspector.id, institution_id=ngo.id, scheduled_date=datetime.utcnow().date(), status="pending")
            db.session.add(assignment)
            db.session.commit()
            print("Successfully assigned NGO 3 to Inspector Ram.")
