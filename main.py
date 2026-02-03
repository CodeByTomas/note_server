from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

db_path = os.path.join(os.path.dirname(__file__), 'notes.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(500), nullable=False)
    # New: This automatically adds the date/time
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        user_text = request.form.get("note_content")
        if user_text:
            new_note = Note(content=user_text)
            db.session.add(new_note)
            db.session.commit()
        return redirect("/")
    
    # Sort notes by date so newest appears at the top
    all_notes = Note.query.order_by(Note.date_created.desc()).all()
    return render_template("index.html", all_notes=all_notes)

@app.route("/delete/<int:id>")
def delete(id):
    note_to_delete = Note.query.get_or_404(id)
    db.session.delete(note_to_delete)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)